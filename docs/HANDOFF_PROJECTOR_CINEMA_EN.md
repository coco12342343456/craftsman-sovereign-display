# Complete Handoff Sheet — Craftsman 1-LCD Projector 6-bit & Cinema-Eye v2 Suite (MIT)

- **Document ID:** `HANDOFF-1-LCD Projector-CINEMA-v2-2026-12-24-EN`
- **Companion Work Order:** [WORK_ORDER_CINEMA_EYE_v2_TH_EN_ZH.md](WORK_ORDER_CINEMA_EYE_v2_TH_EN_ZH.md)
- **Author / Originator:** `jk / jksakkiw` (Team Craftsman — 🍊🍌🍊)
- **License:** MIT License (`[SHIELD:JK-32/6-MIT-AS-IS]`)
- **Safety & Scope:** Zero Root, Zero ADB Bypass, Zero Telemetry, Pure Safe Rust (`#![forbid(unsafe_code)]`), completely isolated from the frozen `Craftsman v3.4` release.

---

## 1. Verified Deliverables Summary (v2.0 Cinema-Eye)

| Module | Package Path | Empirical Verification | Role |
| :--- | :--- | :--- | :--- |
| **1. 1-LCD Projector Master Auto v2 (Cinema-Eye 2°)** | `projector_cinema_eye/craftsman_projector_cinema_eye.html` | `node --check PASS` \| `0 innerHTML` \| `GLSL ES 1.00 PASS` (`19/19` uniforms, `49/49` DOM IDs) \| Cadence `2.50:2.50 (1.00×)` @ **`32.7 MPix/s`** | Silent-background v2 player: **Causal `2.5:2.5` Smooth Cadence** (`0%` Soap Opera) + **`TRUE 24p` 180° Shutter** + **Multi-Seat `2° Fovea` Optical Focus-Plane** + **Filmic Roll-Off & Living Temporal 35mm IGN** + **AXIS-H713 (`≤ 65 MPix/s`)** + Auto Solver + 5 Wall Cards + RAM/Wi-Fi Bench |
| **2. Cinema-Eye v2 `mpv` Shader + Config** | `projector_cinema_eye/craftsman_6bit_4k.txt` + `projector_cinema_eye/mpv.conf` | 5-Gate `W_focus` verified + Monotonic Filmic Shoulder (`k=63 → 0.9753`) PASS | `mpv-android` GLSL hook pairing `2° Fovea + Filmic Roll-Off + Temporal IGN` with `tscale=oversample` + `demuxer-max-bytes=32MiB` |
| **3. Pure Safe Rust 6-bit Engine** | `tools/craftsman_6bit.rs` + `tools/craftsman_6bit.exe` | Dual Debug + Release `-O -D warnings` (`0` warnings) \| Selftest **PASS** (`64/64` strict 6-bit, `0` black/white noise, `8/16` unbiased Bayer, `117.5 ms` @ 720p CPU) | Native 1280×720 Catmull-Rom + 5-Tap Luma CAS + D65 Warm + 6-bit 4×4 Bayer + integrated `--push-file` Bluetooth launcher |
| **4. Zero-Dep Bluetooth OBEX Pusher** | `tools/bt_obex_push.py` | Verified live on `1-LCD Projector` (`OK=0xA0`, `max_pkt=8192`) | Direct Windows WinSock `AF_BTH` (`UUID 0x1105` OBEX OPP) file pusher — no USB-to-USB cable, no ADB, immune to Windows Public Firewall |
| **5. Sovereign Cinema Shell (Windows)** | `windows_cinema_shell/craftsman-cinema-shell.exe` (`v2.2`) | Release LTO `1.05 MiB` (`#![forbid(unsafe_code)]`, `0` warnings, `JS PASS`, `0 innerHTML`) | Ultra-light YouTube / Netflix / YouTube Music app: **True Zero-Copy DirectComposition** + YouTube HD Auto-Lock + `jk`'s **6-Byte Audio DSP** (`VELVET / CRYSTAL / 3D WIDE / BASS+`) |
| **6. Manifest V3 Cinema Extension** | `windows_cinema_shell/craftsman-cinema-ext/` | `node --check PASS` (`0 innerHTML` — YouTube Trusted Types CSP safe) | Drop-in extension for Edge / Chrome / Kiwi Browser |
| **7. Test Cards & Wi-Fi Preflight** | `projector_cinema_eye/projector_test_card_native720p.png`, `projector_ab_demo_720p.png`, `tools/wifi_order_check.ps1` | Visually verified 1280×720 PNGs + dry-run Wi-Fi preflight PASS | Verifies `Keystone=0`, `1px` focus, `0/63..14/63` black floor, and LAN/WAN jitter |

---

## 2. Eight Empirical Engineering Laws Locked (v1 + v2)

1. **`Allwinner H713 + Mali-G31 MP2` Hard Silicon Envelope:** Hardware `CedarX` VPU maxes at **`1080p @ 60fps`** and **`4K @ 30fps`** (VP9 / HEVC / H.264; no `4K @ 60fps`, no hardware `AV1`). `Mali-G31 MP2` cool sweet spot is **`≤ 65 MPix/s`** using **`mediump` FP16** + **3-Tap Hardware-Bilinear** + strict `GLSL ES 1.00` (no precision qualifiers on constructors).
2. **`2.4 GHz` Wi-Fi / Bluetooth Coexistence Tax (`-40% to -60%` Throughput):** Use BT OBEX for pushing files, then **turn Bluetooth OFF** while streaming on 2.4 GHz Wi-Fi (or move to **5 GHz**).
3. **Zero-Copy Display Overlay (`Keystone = 0° / Zoom = 100%`) + 10-Min Plastic Lens Warmup:** Any electronic keystone/zoom breaks the `~0.5W` hardware overlay (`-30% to -50%` sharpness + board heat). Warm up 10 min before locking `1px` focus; keep throw size **`60–85"`** (`1/r²` lux).
4. **Zero-Duplicate Frame Sync + Causal `2.5:2.5` Cinema Cadence (NEW in v2):** Zero-copy 2-texture Ping-Pong ring injects a single `0.50` bridge strictly on short-hold (`≤ 2.35` VSync) arrivals -> eliminates `3:2` `1.50×` impact to **`1.00×` (`2.50:2.50`)** with **0% Soap Opera Effect** at **`32.7 MPix/s`**. `50p/60p` footage uses `180°` shutter overlap (`0.68`) or **`TRUE 24p`** mode to eliminate sterile TV-studio motion.
5. **Multi-Seat `2° Fovea` Optical Focus-Plane Gate (NEW in v2):** Never sharpen 100% of the screen equally, and never use a fixed radial center mask (which breaks Rule-of-Thirds faces and off-axis seats). The 5-Gate Focus Plane (`wDof × wRet × wMot × wSkin × wLens 82% Safe`) sharpens strictly the camera's in-focus subject (`W=1.000` identically on Left-Third & Right-Third for every seat) while keeping bokeh, rod-zone dark shadows, specular highlights, and fast pans organic and halo-free + Filmic Shoulder Roll-Off + Living Temporal 35mm IGN Grain.
6. **Never Put SVG `<feConvolveMatrix>` or Undithered 6-bit `<feComponentTransfer>` on `<video>`:** 6-bit quantization belongs strictly inside dithered WebGL/GLSL shaders; preserve **DirectComposition Zero-Copy** on Windows WebView2 YouTube/Netflix.
7. **YouTube Trusted Types CSP (`0 innerHTML`) + Dirty-Key Cache + `1 GB` RAM Hygiene:** Pure DOM creation only, zero periodic filter DOM rebuilds, and **SmartTube 32-bit (`armeabi-v7a`)** on H713 (`~150 MB` RAM reclaimed, bans `AV1`).
8. **1-LCD Projector Hardware Board Pairing for v2:** Dial projector board **`Sharpness` down to `10–15`** (so the board never over-sharpens out-of-focus backgrounds) + **`Warm`** + **`Keystone=0° / Zoom=100%`**.

---

## 3. Ready-to-Play Usage
- **Push v2 Directly to 1-LCD Projector via Bluetooth OBEX (No `.zip` extraction):**
  - `tools\craftsman_6bit.exe --push-file projector_cinema_eye\craftsman_projector_cinema_eye.html <XX:XX:XX:XX:XX:XX>`
  - `tools\craftsman_6bit.exe --push-file projector_cinema_eye\craftsman_6bit_4k.txt <XX:XX:XX:XX:XX:XX>`
- **On Projector:** Open `craftsman_projector_cinema_eye.html` (`🎬 FILM สมูท` + `👁 Cinema-Eye 2°` active silently; tap `⚙` for `SPLIT A/B`, `🎞️ TRUE 24p`, and `👁 2°โฟกัส` slider).
- **On Windows (or Miracast `Win+K`):** Launch `windows_cinema_shell\Open_Craftsman_Cinema.bat` (`1.05 MiB` Zero-Copy DirectComposition + 6-Byte Audio DSP).
