# Luminous Song Release Notes

## v0.1.0

First public release of **Luminous Song** — bring your legal PC copy of *Saya no Uta* (*The Song of Saya*, Nitroplus / JAST USA 2013) to **PSP**, **PPSSPP**, **Windows**, and **Linux** with zero copyrighted assets included.

### Added

- **100% pure-Python Nitroplus NPA v1 pipeline (no Mono, no `ffmpeg`!):**
  - `npa_extract.py` reads unencrypted `NPA\x01` archives directly in pure Python.
  - `nss_compile.py` compiles all **57 `.nss` story scenes** (`3,109` lines), inline `{StC/StL/StR}` sprite & SFX cues, both story choices (`sy10_00`, `sy17_00`), `$badend` branching, and **all 3 endings** (*White End*, *Bad End (Ryoko)*, *Bloom End (Koji)*).
  - `build_saya_data.py` converts the full game into a compact **`~191 MB`** pack in **under 10 seconds** (`251` BGs/CGs, `90` flush-bottom RGBA sprites, `16` BGM + `236` SFX `.ogg`, and `1,468` voices in `voice.pak`).
  - All **`1,384 / 1,384`** voiced dialogue lines accurately tagged with English speaker names (`Fuminori`, `Saya`, `Koji`, `Ryoko`, `Yoh`, `Yosuke`, `Omi`, `Wife`, `Hiromi`).
- **Crimson Song aesthetic & branding:**
  - Deep dried-wine / blood-burgundy **Crimson Song** default theme with pale rose borders, soft crimson halo, drifting rose spores, and matching **crimson velvet text box & choice cards**.
  - Custom reddish bunny crest, `ICON0.PNG`, and `PIC1.PNG` tailored for *Saya no Uta*.
  - 3-column *Saya no Uta* Flowchart (*Main Story*, *Endings*, *Key Scenes*).
- **GUI installers for Windows & Linux:**
  - **`LuminousSong-Windows-and-PSP.zip`**: `LuminousSongSetup.exe`, `LuminousSong.exe` PC player, and PSP `EBOOT.PBP`.
  - **`LuminousSongSetup-x86_64.AppImage`**: self-contained Linux GUI installer + bundled `LuminousSong` PC player (zero extra runtime dependencies).
  - Both installers feature **PSP auto-detection** (`PSP/GAME/LuminousSong`), **Check Install** troubleshooter, **Play on PC**, and **Check Updates**.
