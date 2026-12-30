#!/usr/bin/env python3
"""Build a complete PSP/PC-ready data/ pack for Saya no Uta (Nitroplus NPA v1).

100% pure Python + Pillow + pack_pak.py (ZERO Mono, ZERO external image/audio decoders!):
  1. nss.npa   -> scripts/*.lrvn + scripts/order.txt (via nss_compile.py)
  2. cg.npa    -> bg/*.png (480x272 cover-crop) & char/*.png (height-272 RGBA flush-bottom)
  3. sound.npa -> bgm/*.ogg & se/*.ogg (copied directly — already standard Ogg Vorbis!)
  4. voice.npa -> voice.pak (LRPK v1 mono/raw .ogg archive — copied directly!)

Usage:
    python3 tools/build_saya_data.py \
        --game-dir "/mnt/BIG_GAMES/YosugaNoSoraPSP-work/SayanoUta/Saya no Uta" \
        --work "/mnt/BIG_GAMES/YosugaNoSoraPSP-work/saya"
"""

from __future__ import annotations

import argparse
import io
import shutil
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Dict, List

from PIL import Image

TOOLS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS_DIR))
import npa_extract
import nss_compile
import pack_pak

PSP_W, PSP_H = 480, 272


def resize_bg(img: Image.Image) -> Image.Image:
    rgb = img.convert("RGB")
    sw, sh = rgb.size
    scale = max(PSP_W / sw, PSP_H / sh)
    nw, nh = max(PSP_W, round(sw * scale)), max(PSP_H, round(sh * scale))
    resized = rgb.resize((nw, nh), Image.Resampling.LANCZOS)
    left = (nw - PSP_W) // 2
    top = (nh - PSP_H) // 2
    return resized.crop((left, top, left + PSP_W, top + PSP_H))


def measure_bottom_pad(img: Image.Image) -> int:
    alpha = img.getchannel("A")
    bbox = alpha.getbbox()
    if bbox is None:
        return 0
    return img.height - bbox[3]


def resize_char(img: Image.Image) -> Image.Image:
    rgba = img.convert("RGBA")
    sw, sh = rgba.size
    pad = measure_bottom_pad(rgba)
    if pad > 0:
        rgba = rgba.crop((0, 0, sw, sh - pad))
        sw, sh = rgba.size
    scale = min(PSP_H / sh, PSP_W / sw)
    nw = max(1, round(sw * scale))
    nh = max(1, round(sh * scale))
    return rgba.resize((nw, nh), Image.Resampling.LANCZOS)


def build_scripts(nss_npa: Path, out_scripts: Path) -> Dict[str, int]:
    out_scripts.mkdir(parents=True, exist_ok=True)
    files = npa_extract.read_all(nss_npa)
    story_names = sorted(n for n in files if n.lower().startswith("sy") and not n.lower().startswith("sys_"))
    known = {nss_compile.norm_scene_id(n) for n in story_names}

    order: List[str] = []
    totals = {"scenarios": 0, "lines": 0, "voices": 0, "bgs": 0, "chars": 0, "bgm": 0, "se": 0}
    for name in story_names:
        txt = files[name].decode("cp932", errors="replace")
        sid = nss_compile.norm_scene_id(name)
        ops, st, stats = nss_compile.compile_nss_scenario(name, txt, known)
        (out_scripts / f"{sid}.lrvn").write_bytes(nss_compile.encode_lrvn(ops, st))
        order.append(sid)
        totals["scenarios"] += 1
        for k in ("lines", "voices", "bgs", "chars", "bgm", "se"):
            totals[k] += stats[k]

    (out_scripts / "order.txt").write_text("\n".join(order) + "\n", encoding="utf-8")
    return totals


def build_images(cg_npa: Path, bg_dir: Path, char_dir: Path, workers: int) -> tuple[int, int]:
    bg_dir.mkdir(parents=True, exist_ok=True)
    char_dir.mkdir(parents=True, exist_ok=True)
    files = npa_extract.read_all(cg_npa)

    tasks: List[tuple[str, Path, bytes, bool]] = []
    for name, raw in files.items():
        low = name.lower().replace("\\", "/")
        parts = low.split("/")
        if len(parts) < 2:
            continue
        folder = parts[0]
        stem = Path(low).stem.lower()
        if folder in ("bg", "ev"):
            tasks.append((name, bg_dir / f"{stem}.png", raw, False))
        elif folder == "st":
            tasks.append((name, char_dir / f"{stem}.png", raw, True))

    def do_one(item: tuple[str, Path, bytes, bool]) -> bool:
        _name, dst, raw, is_char = item
        if dst.exists() and dst.stat().st_size > 0:
            return is_char
        im = Image.open(io.BytesIO(raw))
        out_im = resize_char(im) if is_char else resize_bg(im)
        out_im.save(dst, optimize=False)
        return is_char

    n_bg = n_ch = 0
    with ThreadPoolExecutor(max_workers=workers) as ex:
        for f in as_completed([ex.submit(do_one, t) for t in tasks]):
            if f.result():
                n_ch += 1
            else:
                n_bg += 1
    return n_bg, n_ch


def build_sounds(sound_npa: Path, bgm_dir: Path, se_dir: Path) -> tuple[int, int]:
    bgm_dir.mkdir(parents=True, exist_ok=True)
    se_dir.mkdir(parents=True, exist_ok=True)
    files = npa_extract.read_all(sound_npa)
    n_bgm = n_se = 0
    for name, raw in files.items():
        low = name.lower().replace("\\", "/")
        stem = Path(low).stem.lower()
        if low.startswith("bgm/"):
            (bgm_dir / f"{stem}.ogg").write_bytes(raw)
            n_bgm += 1
        elif low.startswith("se/"):
            (se_dir / f"{stem}.ogg").write_bytes(raw)
            n_se += 1
    return n_bgm, n_se


def build_voices(voice_npa: Path, out_pak: Path, tmp_dir: Path) -> int:
    v_dir = tmp_dir / "voice_ogg"
    if v_dir.exists():
        shutil.rmtree(v_dir)
    v_dir.mkdir(parents=True, exist_ok=True)
    files = npa_extract.read_all(voice_npa)
    n = 0
    for name, raw in files.items():
        low = name.lower().replace("\\", "/")
        if not low.endswith(".ogg"):
            continue
        flat = low[:-4]
        if flat.startswith("voice/"):
            flat = flat[6:]
        flat = flat.replace("/", "_")
        (v_dir / f"{flat}.ogg").write_bytes(raw)
        n += 1
    pack_pak.pack_dir_to_pak(v_dir, out_pak)
    shutil.rmtree(v_dir, ignore_errors=True)
    return n


def main() -> int:
    ap = argparse.ArgumentParser(description="Build Saya no Uta PSP/PC data pack.")
    ap.add_argument("--game-dir", type=Path, required=True)
    ap.add_argument("--work", type=Path, required=True)
    ap.add_argument("--skip-voices", action="store_true")
    ap.add_argument("--workers", type=int, default=8)
    args = ap.parse_args()

    t0 = time.time()
    g = args.game_dir
    out = args.work / "psp_data"
    tmp = args.work / "_tmp_npa"
    out.mkdir(parents=True, exist_ok=True)
    tmp.mkdir(parents=True, exist_ok=True)

    print("[1/4] Compiling nss.npa -> scripts/...")
    st = build_scripts(g / "nss.npa", out / "scripts")
    print(f"      {st}")

    print("[2/4] Converting cg.npa -> bg/ (480x272) & char/ (h=272 RGBA)...")
    n_bg, n_ch = build_images(g / "cg.npa", out / "bg", out / "char", args.workers)
    print(f"      {n_bg} backgrounds/CGs, {n_ch} character sprites ready.")

    print("[3/4] Extracting sound.npa -> bgm/ & se/ (.ogg)...")
    n_bgm, n_se = build_sounds(g / "sound.npa", out / "bgm", out / "se")
    print(f"      {n_bgm} BGM tracks, {n_se} SFX ready.")

    if not args.skip_voices and (g / "voice.npa").is_file():
        print("[4/4] Packing voice.npa -> voice.pak (LRPK v1)...")
        n_v = build_voices(g / "voice.npa", out / "voice.pak", tmp)
        print(f"      {n_v} voice lines packed ({(out / 'voice.pak').stat().st_size / 1048576:.1f} MB).")
    else:
        print("[4/4] Skipping voices.")

    shutil.rmtree(tmp, ignore_errors=True)
    print(f"DONE in {time.time() - t0:.1f}s -> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
