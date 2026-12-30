## v0.1.27

- **Real `WIPE` fade durations in VM (`src/vn_vm.cpp`, `tools/nss_compile.py`):** wired `case OP_UPDATE:` into `src/vn_vm.cpp` and parsed exact `WIPE("fade", ms)` durations in `nss_compile.py` so all **816 story wipes** respect their real PC timings (`100–2000 ms`).
- **Real Nitroplus FX (`tools/nss_compile.py`):** mapped `LAYER_COLOR` (crimson/blue/green flashes and blackouts), `FadeToBlack` -> `OP_BLACKOUT`, `FLASH_N` real hex color & frame duration (20 calls), and `Move("@img_layer_0", ...)` -> `OP_CAMERA`.
- **Authentic em-dash rendering (`tools/nss_compile.py`, `src/vn_engine.cpp`):** stopped replacing `—` with `--` in `nss_compile.py` and preserved `U+2014`/`U+2015` (`—`) as UTF-8 em-dashes in `to_ascii_safe()`.
- **Converter sprite width cap (`tools/build_saya_data.py`):** `resize_char()` now scales by `min(272/h, 480/w)` for PSP GU safety.
- **Upgrade tip:** Update **`EBOOT.PBP`** and run **Rebuild Scripts** in Luminous Hub (`v0.2.5+`) for authentic wipe timings, colored flashes, and em-dashes!

---

## v0.1.26

- **Deferred FX clocks & responsive transitions (`src/vn_engine.cpp`, `src/vn_vm.cpp`, `src/vn_render.cpp`):** defers `bg_fade`, `flash`, `camera`, `zoom`, `shake`, `char_fade`, `move_char`, and `trans_start` until the first rendered frame (`-1.f`/`-2.f`) so Memory Stick I/O never eats animations; pauses typewriter/Auto Mode during active transitions and lets Confirm (`X`) finish transitions immediately without skipping unread dialogue.
- **`SoftText` VRAM halving & `wrap_px` LRU cache (`src/soft_ui.hpp`, `src/soft_ui.cpp`):** renders pure-white glyph textures once and tints via hardware `SDL_SetTextureColorMod`/`AlphaMod` (cuts outlined/shadowed dialogue VRAM in half and stops fading alpha from thrashing cache), lowers PSP glyph cap to `48`, and caches the last 16 `wrap_px()` layouts to eliminate per-frame `TTF_SizeUTF8()` storms on 333 MHz MIPS.
- **Reduced Memory Stick FAT32 wear (`src/vn_vm.cpp`, `src/vn_render.cpp`):** raised periodic autosave interval from every `10` to every `25` lines (scenario transitions, choices, and pause/exit still save immediately).
- No script rebuild required — just update **`EBOOT.PBP`** (via Luminous Hub or GitHub Releases).
- Synced `kVersion` and `APP_VERSION` to **`0.1.26`**.

---

## v0.1.25

- **Instant memory-only Save/Load replay (`src/vn_engine.hpp`, `src/vn_engine.cpp`):** rewritten `load_state_file()` replays `0..saved.pc` in RAM with zero intermediate disk I/O, saves/restores `C <last_select>` (backward-compatible) for `OP_IF`/`OP_JUMP`, clears sprites on `OP_BLACKOUT`, and restores camera/tone state.
- **PSP GU & Z-order safety (`src/vn_engine.cpp`):** added `clamp_char_surface()` (`<= 480 px` width guard) and switched sprite sorting to `std::stable_sort`.
- No script rebuild required — just update **`EBOOT.PBP`** (via Luminous Hub or GitHub Releases).
- Synced `kVersion` and `APP_VERSION` to **`0.1.25`**.

---

## v0.1.24

- **Setup Launcher reliability & Windows/Linux polish (`tools/setup_gui.py`, `tools/setup_base.py`):**
  - Fixed Python 3 `NameError` closure bug in conversion error dialogs.
  - Fixed **Play on PC** inside Linux AppImages (auto-injects bundled `usr/lib/player` into `LD_LIBRARY_PATH`) and Windows `pc_bin` DLL lookup, plus checks for `data/scripts` before launch.
  - Enabled **Windows HiDPI awareness** (`SetProcessDpiAwareness`), safe Windows PSP drive detection (`GetLogicalDrives` + `GetDriveTypeW` + `SetErrorMode`, zero "No Disk" popups), silent `CREATE_NO_WINDOW` `ffmpeg` calls, window icon (`iconphoto`), cross-platform fonts (`Segoe UI` / `Noto Sans`), remembered source/output folders, and `--version` CLI flag.
- Synced `kVersion` and `APP_VERSION` to **`0.1.24`**.

> **Note:** No copyrighted game files are included. Supply your own PC copy of the game.

---

## v0.1.23

- **Performance optimization (`src/vn_engine.cpp`):** added early-return in `VnEngine::set_char()` when the same sprite is already active at the slot (eliminating redundant `IMG_Load()`, RGBA conversion, CPU pixel scans, and VRAM uploads) plus in-memory `s_bottom_pad_cache` per sprite stem.
- Synced `kVersion` and `APP_VERSION` to **`0.1.23`**.

> **Note:** No copyrighted game files are included. Supply your own PC copy of the game.

---

## v0.1.22

- **Fixed unbroken long-token overflow (`SoftText::wrap_px`):** added UTF-8-safe character-level line breaking when a single word/garbled string has no spaces and exceeds the textbox width (fixing *Saya*'s opening garbled dialogue overflowing off the right edge of the PSP screen).
- **Fixed 4-line paragraph clipping in `Original` style (`src/vn_render.cpp`):** wrapped text *before* sizing the box, widened `Original 4:3` box width (`350` → `360`), allowed up to `6` lines, and auto-expanded box height cleanly to fit all wrapped lines with safe bottom padding.
- **Improved text readability over busy backgrounds:** raised the `Original` translucent panel opacity floor (`115–210` → `155–228`) so white outlined text stays crisp over detailed flesh/horror scenes.
- Synced `kVersion` and `APP_VERSION` to **`0.1.22`**.

> **Note:** No copyrighted game files are included. Supply your own PC copy of the game.

---

## v0.1.21

- Synced `kVersion` and installer `APP_VERSION` to **`0.1.21`**.

> **Note:** No copyrighted game files are included. Supply your own PC copy of the game.

---

## v0.1.20

- Applied all 3 prioritized PC-accuracy upgrades from the **`Saya no Uta` PC vs PSP report**:
  1. **Opening Gore Filter selector** now triggers right at the start of `sy00_00` with the exact 3 PC labels (`Do not modify grotesque images` / `Obscure focus of grotesque images` / `Obscure focus and lower brightness of grotesque images`).
  2. **Hidden speaker names** on `sy00_00` and meat-world (`*me0..2`) backgrounds to preserve *Saya no Uta*'s opening horror atmosphere (matching PC).
  3. **Authentic dark translucent rounded `Original` panel** (removed the harsh red top rule) with a **green sprout/leaf advance indicator** matching real PC captures.
- Updated `kVersion` to `0.1.20`.

> **Note:** No copyrighted game files are included. Supply your own PC copy of the game.

---

## v0.1.19

- Added **`Screen Mode`** in **Settings → Text Box** (saved in `settings.ini`):
  - **`Original 4:3` (default):** centered `362×272` pillarbox matching *Saya no Uta*'s native `800×600` aspect ratio.
  - **`Cropped (Fill)`:** full `480×272` cover-crop preserving aspect ratio.
  - **`Stretched`:** full `480×272` widescreen stretch.
- Adjusted the **`Original` dialogue textbox** to `362px` when in `Original 4:3` mode so text never overflows past the stage borders.
- Automatically hides the **dialogue textbox and quick bar** during active BG crossfades (`bg_fade_active_`).
- Fixed **`kBoxRows`** (`22 → 24`) so both **Gore Filter** and **Screen Mode** are selectable in Settings.
- Synced in-game **`kVersion`** (`0.1.9 → 0.1.19`).

> **Note:** No copyrighted game files are included. Supply your own PC copy of the game.

---

## v0.1.18

- Fixed a **fatal crash-on-start (`SIGABRT`)** introduced in `v0.1.17` on `sy00_00`: `pending_choices_.push_back({..., 0})` passed literal `0` (`nullptr`) to `std::string`, throwing `basic_string: construction from null is not valid` the moment a player started a new game. Replaced with `""`.
- Caught by running the new **`PC_VS_PSP_TEST_PROTOCOL.md`** (`taskset -c 0`, `480×272` + `gdb`).

> **Note:** No copyrighted game files are included. Supply your own PC copy of the game.

---

## v0.1.17

- Implemented **Saya no Uta's native Gore / Graphic Display Filter** (`Original` / `Dimmed` / `Hidden`):
  - Now displays the real 3-option selector right on the opening `sy00_00` warning screen (no script rebuild required).
  - Also configurable anytime under **Settings → VN & Text Box Options → Gore Filter**.
  - Filters meat-world (`*me0..2`), blood (`*re0..2`), and `evh*` graphic backgrounds/CGs while keeping normal scenes untouched.

> **Note:** No copyrighted game files are included. Supply your own PC copy of the game.

---

## v0.1.16

- Fixed Windows self-updater asset lookup to download and extract `<Game>-Windows-and-PSP.zip` (replacing `<Game>Setup.exe` + `EBOOT.PBP` in place and relaunching automatically).
- Synced launcher `APP_VERSION` to `0.1.16`.

> **Note:** No copyrighted game files are included. Supply your own PC copy of the game.

---

## v0.1.15

- Added Windows in-place self-updater to Setup launcher (downloads `.exe.new`, swaps via `.bat`, and relaunches automatically instead of only showing the GitHub URL).
- Synced launcher `APP_VERSION` to `0.1.15`.

> **Note:** No copyrighted game files are included. Supply your own PC copy of the game.

---

## v0.1.14

- Fixed the 1-frame Auto Mode text flicker when advancing to the next line.
- Added **`Auto: Wait for Voice`** option in Settings (`Display, Fonts & Audio`).

> **Note:** No copyrighted game files are included. Supply your own PC copy of the game.

---

## v0.1.13

- Fixed `Display Font` override so dialogue fonts work independently of `GUI Font`.
- Dynamic `line_h` scaling and auto-sized choice hint pill for `480×272` PSP fit.

> **Note:** No copyrighted game files are included. Supply your own PC copy of the game.

---

# Luminous Song Release Notes

## v0.1.6

### Improved
- **Custom Music & SFX player:** replaced the inherited summer landscape with a bespoke themed deck, horizon, orb glow, status pill, and footer for this port.
- **Right-aligned XMB `PIC1.PNG`:** moved all title text, divider, and bunny art to the right so the PSP XMB game icon never covers them.
- **Authentic `PC Original` text box:** replaced *Yosuga no Sora*'s sky-blue strip with a game-accurate **NVL dark crimson-charcoal** dialogue box (selectable under **Display & Fonts → Style → PC Original**).
- **Custom theme pair:** replaced *Sora Summer* with **Crimson Song / Saya Mist** themes and matching live backgrounds.

---

## v0.1.5

### Improved
- **Dynamic word-wrapping choice cards**: synced Milk's auto-wrapping `render_choices()` layout (preserving each game's signature dark palette).
- **Exact choice save/load**: saving right on a decision (`OP_START_SELECT`) now restores the exact choice menu and flags on reload.
- **UTF-8 / Latin-1 polish**: synced `utf8_snap_len()` typewriter clipping and printable Latin-1 support across all 6 Luminous engines.
- **Theme-matched backlog & comment cleanup**: matched backlog cards to each game's palette and cleaned up legacy template comments.

---

## v0.1.4

### Fixed
- **Exact save/load restoration**: `load_state_file()` now restores the exact saved dialogue line and flags without advancing past it.
- **Setup GUI**: lazy `tkinter` import (CLI works without `libtk8.6.so`) and hardened `resolve_install_target()` for SD cards labeled `PSP`.
- **Docs**: corrected save slot count from 35 to 36 to match `kSaveSlotCount = 36`.

---

## v0.1.3

### Added

- **Unified *Luminous Series* PSP XMB art:** upgraded `PIC1.PNG` (`480×272`) and `ICON0.PNG` (`144×80`) with the matching **Luminous Series** layout, **Crimson Song** wine/rose palette, title, radial halos, and crimson bunny mascot.

---

## v0.1.2

### Added

- **Bundled `EBOOT.PBP` inside Linux AppImage:** `LuminousSongSetup-x86_64.AppImage` now bundles the matching PSP `EBOOT.PBP` inside `usr/bin/EBOOT.PBP`, so selecting your PSP auto-installs **both `data/` and `EBOOT.PBP`** into `PSP/GAME/LuminousSong/` just like the Windows installer.

---

## v0.1.1

### Fixed

- **Critical voice-thread crash fix (`SDL_mutex`):** replaced legacy `SDL_LockAudio()`/`SDL_UnlockAudio()` (which only locks device #1 and did not protect `SDL_mixer`'s post-mix thread on SDL2/SDL3) with a real `SDL_mutex` guarding `g_voice_stream` in `postmix_spectrum_cb`, `is_voice_playing`, `stop_voice`, and `play_voice`. Eliminates the use-after-free / heap corruption crash (`vorbis_book_init_decode`) during rapid dialogue advance or skip mode.
- **Accurate Stats read percentage:** updated `kTotalScriptLines` from `39,292` (leftover *Yosuga no Sora* count) to **`3,112`** (*Saya no Uta*), so reading all scenes reaches **`100.0%`**.

### Verified (Full End-to-End QA)

- **All 57 scenarios played through end-to-end** in headless engine test (`6,229` advances, `1,600` rendered frames, `0` crashes, `0` hangs, `0` failed loads).
- **Both choices & all 3 endings verified:** `sy10_00` (`1 -> sy10_01_whiteend`, `2 -> sy10_01chapterthree`) and `sy17_00` (`1 -> sy17_01fuminori`, `2 -> sy17_01ryoko`), reaching *White End*, *Bad End (Ryoko)*, and *Bloom End (Koji)*.
- **Media integrity:** `0` corrupt PNGs (`251` BG/CG + `90` sprites), `0` corrupt OGGs (`16` BGM + `236` SFX + `1,468` `voice.pak` entries), `0` missing disk refs, `0` leftover script tags, `0` empty voiced speakers.

---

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
