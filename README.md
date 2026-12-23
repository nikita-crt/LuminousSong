<div align="center">
  <img src="docs/assets/luminous-song.png" width="160" alt="Luminous Song logo — crimson bunny">

  # Luminous Song

  **Bring your legal PC copy of *Saya no Uta* (*The Song of Saya*) to PlayStation Portable (PSP), PPSSPP, Windows, and Linux.**

  Built on the **Luminous Rabbit** C++/SDL2 visual novel runtime — **100% pure Python converter**, zero Mono, zero `ffmpeg`, zero copyrighted game assets included.
</div>

---

## Screenshots

| Home Menu | Route Flowchart |
| :---: | :---: |
| ![Home Menu](docs/screenshots/home-menu.png) | ![Route Flowchart](docs/screenshots/flowchart.png) |
| **Gameplay — Saya** | **History & Port Notes** |
| ![Saya Gameplay](docs/screenshots/gameplay-saya.png) | ![History Room](docs/screenshots/room-history.png) |
| **Scripts & NPA Tech** | **Stats Summary** |
| ![Scripts Room](docs/screenshots/room-scripts.png) | ![Stats Room](docs/screenshots/room-stats.png) |

---

## What is this?

The classic PC release of *Saya no Uta* (Nitroplus / JAST USA, 2013) runs on **N2System** with unencrypted `.npa` (`NPA\x01`) archives containing standard `.png`, `.jpg`, `.ogg`, and plain-text `.nss` scripts. **Luminous Song** converts your local PC copy into a compact **`~191 MB`** PSP-ready pack in **under 10 seconds**:

- **57 story scenes** compiled directly from `nss.npa` → `scripts/*.lrvn` (`3,109` lines, **all 3 endings**: *White End*, *Bad End (Ryoko)*, and *Bloom End (Koji)* + both story choices)
- **251 backgrounds & Event CGs** from `cg.npa` (resized cleanly to `480×272`)
- **90 character sprites** from `cg.npa` (transparent RGBA, bottom-aligned to `272 px`, with mid-dialogue `{StC/StL/StR}` expression updates)
- **16 BGM & 236 SFX tracks** from `sound.npa` (copied directly as standard `.ogg`)
- **1,468 voice lines** from `voice.npa` → single fast `voice.pak` (`LRPK v1`, `76.9 MB`) — **`1,384 / 1,384` voiced dialogue lines** properly tagged with speaker names
- **Crimson Song** default dark wine-crimson UI aesthetic tuned for *Saya no Uta* (with optional light theme in Settings)
- Full engine features: **35 save slots**, backlog with voice replay, auto-mode, skip mode, CG gallery & wallpaper export, soundtrack player & WAV export, control remapping, and crash logging.

## Quick Setup (GUI Installer)

Download the latest release from [GitHub Releases](https://github.com/nikita-crt/LuminousSong/releases):

- **Windows:** extract `LuminousSong-Windows-and-PSP.zip` and run **`LuminousSongSetup.exe`** (`LuminousSong.exe` and `EBOOT.PBP` included!).
- **Linux:** download **`LuminousSongSetup-x86_64.AppImage`**, mark it executable (`chmod +x LuminousSongSetup-x86_64.AppImage`), and launch it. *(Zero extra runtimes required!)*
- **PSP / PPSSPP:** select your **Saya no Uta** PC folder (`nss.npa`, `cg.npa`, `sound.npa`, plus optional `voice.npa`), click **Detect PSP** (auto-targets `PSP/GAME/LuminousSong`), and click **Convert & Prepare**.

## Building from Source

### Native Linux (for testing)

```bash
mkdir -p build
g++ -std=c++17 -O2 -Wall -Wextra -Isrc \
  src/main.cpp src/museum.cpp src/music_player.cpp src/pak_archive.cpp \
  src/soft_ui.cpp src/theme.cpp src/vn_engine.cpp \
  $(pkg-config --cflags --libs sdl2 SDL2_ttf SDL2_image SDL2_mixer vorbisfile vorbis ogg) \
  -lz -pthread -lm -o build/LuminousSong
```

### Converting Your Legal Copy (CLI)

```bash
python3 tools/build_saya_data.py \
  --game-dir "/path/to/Saya no Uta" \
  --work "/path/to/work_dir"
```

Copy `build/LuminousSong` (or `EBOOT.PBP` on PSP) alongside `psp_data/` renamed to `data/`. On PSP, place both in `ms0:/PSP/GAME/LuminousSong/`.

## Credits & Licenses

- **Luminous Song** runtime, `npa_extract.py`, `nss_compile.py`, and tools: **MIT License** (`LICENSE`).
- `NPA\x01` archive header layout referenced from `morkt/GARbro` (`ArcNPA.cs`, **MIT License**).
- No game assets, scripts, audio, or patches are stored in this repository.
