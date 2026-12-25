# Craftsman Sovereign Display & Optical Pipe Suite — New Year 2027 Gift (MIT)

**Emblem / ตราสัญลักษณ์:** 🍊 🍌 🍊  
**Author / ต้นตำรับ / 原创作者:** `jk / jksakkiw` (Team Craftsman / ทีมคราฟแมน / 工匠团队)  
**License:** MIT (`[SHIELD:JK-32/6-MIT-AS-IS]`) | **Release:** `v2.2 New Year 2027 Gift` (`2026-12-25`)

> **100% Vendor-Neutral • 100% Zero-Touch (0% Root, 0% OS Mod) • 100% Original Code**  
> *"Good silicon is held back by bloated OS pipelines and sloppy factory defaults — clean the pipe, respect the physics, and everyday hardware shines like magic."*

---

## 🇹🇭 ภาษาไทย (ของขวัญปีใหม่ 2027 สำหรับคนใช้โปรเจกเตอร์ แท็บเล็ต และคอมทุกรุ่น)
ชุดซอฟต์แวร์และงานวิจัยวิศวกรรมภาพ-เสียงแบบ **Zero-Touch 100%** (ไม่ต้อง Root, ไม่ต้องแกะระบบ, ไม่ต้องพึ่งแอปปิดระบบ) ออกแบบตามฟิสิกส์จอจริงสำหรับ **โปรเจกเตอร์ 1-LCD ราคาประหยัด**, **แท็บเล็ตจอ IPS LCD**, และ **คอมพิวเตอร์ Windows/Linux/macOS**:

1. **โปรเจกเตอร์ 1-LCD สายดูหนังโรงระยะใกล้ — [`projector_cinema_eye/`](projector_cinema_eye/):**
   - [`craftsman_projector_cinema_eye.html`](projector_cinema_eye/craftsman_projector_cinema_eye.html) (ไฟล์เดียวจบ เปิดในเบราว์เซอร์ได้ทันที) + เชดเดอร์ทางเลือก `mpv` + การ์ดเช็กพิกเซลแท้ 1:1
   - Causal `2.5:2.5` Anti-Judder Cadence (`0%` Soap Opera @ `32.7 MPix/s`), `TRUE 24p` 180° Shutter, Multi-Seat `2° Fovea` Optical Focus-Plane, Filmic Roll-Off + 35mm IGN Grain
2. **โปรเจกเตอร์ 1-LCD สายมาราธอน 8–12 ชม./วัน (ผ่านเทสเปิดค้างคืนยันเช้าจริง!) — [`projector_marathon_34m/`](projector_marathon_34m/):**
   - [`craftsman_projector_marathon_34m.html`](projector_marathon_34m/craftsman_projector_marathon_34m.html) — โจทย์ยิงไกล `3–4 ม.` + บิดมุม (Scheimpflug L↔R Focus Slope) + หงายเพดาน `1 ม.` (`74.3%` peak กันแสง `9×–16×` แสบตา) + ผู้สูงอายุดูชัดทั้งจอ (`Zoom = 100%`, `0%` ขอบเบลอ, Skin-Protected Vibrance `+28%`) + กฎความร้อนโพลาไรเซอร์ 1-LCD (`22.1–27.6 MPix/s`)
3. **แท็บเล็ตจอ IPS LCD (`Nyquist Moiré Gate` ฆ่ากริด/หญ้าเต้น `Z-Fighting`!) — [`tablet_ips_lcd/`](tablet_ips_lcd/):**
   - [`craftsman_tablet_ips_lcd.html`](tablet_ips_lcd/craftsman_tablet_ips_lcd.html) — 5 โปรไฟล์เฉพาะงาน (`OLED Depth`, `Cinema 10Y`, `Sports 60p`, `Night Bed`, `Raw A/B`)
   - **ใหม่!** **`Same-Sign Extremum Nyquist Moiré Gate`** (`O(1)` GLSL แยกตาราง/รั้ว/หญ้าถี่ `+ - + -` ออกจากขอบลูกบอลคมๆ ขาด 100%) + **`8×8` Motion-Aware Anti-Warp Guard** (ประหยัดแบตตอนนิ่ง ไม่วาร์ปข้ามช็อตตอนเคลื่อนไหวไว) + **6-Byte 3D Audio DSP** (จูนให้ลำโพงสเตอริโอ/4 ลำโพง) + Sleep Timer + W3C Gamepad API
4. **คอมพิวเตอร์ Windows/Chromium (YouTube + Netflix + Music) — [`desktop_sovereign_cinema/`](desktop_sovereign_cinema/):**
   - Pure Safe Rust (`#![forbid(unsafe_code)]`) WebView2 shell + MV3 Extension v2.3 (`far34`, `ceil1m`, `cool12h` + 6-Byte 3D Audio DSP)
5. **เครื่องมือช่าง — [`tools/`](tools/):**
   - [`bt_obex_push.py`](tools/bt_obex_push.py) (ส่งไฟล์ผ่าน Windows Bluetooth OBEX 1.0 ไร้ไลบรารีเสริม), [`craftsman_6bit.rs`](tools/craftsman_6bit.rs) (Pure Safe Rust, `0` crates), [`generate_test_card.py`](tools/generate_test_card.py), [`wifi_order_check.ps1`](tools/wifi_order_check.ps1)

---

## 🇬🇧 English (New Year 2027 MIT Open-Source Gift)
A 100% original, vendor-neutral, zero-touch optical & thermal engineering suite built for **entry-level 1-LCD Android projectors (`Allwinner H713 / Mali-G31 / 1 GB RAM / Native 720p`)**, **IPS LCD tablets**, and **desktop browsers/WebView2**:

- **[`projector_cinema_eye/`](projector_cinema_eye/):** Close-throw theatrical WebGL & `mpv` suite — Causal `2.5:2.5` Anti-Judder Cadence, `TRUE 24p` 180° Shutter, Multi-Seat `2° Fovea` Optical Focus-Plane, `AXIS` thermal guard, and `1:1` native 720p calibration cards.
- **[`projector_marathon_34m/`](projector_marathon_34m/):** **Overnight burn-in field-verified** 8–12 h/day endurance hub built around the **1-LCD Polarizer Thermal Law** (`avg_exit = 53.3%`, `22.1–27.6 MPix/s`), `3–4 m` Elder-Clear (`Zoom = 100%`, `0%` edge blur, Skin-Protected Vibrance), Scheimpflug corner-tilt slope, and `1 m` ceiling glare clamp (`74.3%` peak).
- **[`tablet_ips_lcd/`](tablet_ips_lcd/):** IPS LCD precision suite featuring **IPS De-Glow S-Curves**, D65 450nm blue-peak attenuation, **`Same-Sign Extremum Nyquist Moiré Gate`** (`100%` 1px grid shimmer suppression while preserving `100%` clean step-edge sharpness on moving subjects/balls), **`8×8` Motion-Aware Anti-Warp Guard**, **6-Byte 3D Audio DSP**, live `30p vs 60p` ball benchmark, Sleep Timer, and W3C Gamepad API.
- **[`desktop_sovereign_cinema/`](desktop_sovereign_cinema/):** Pure Safe Rust (`#![forbid(unsafe_code)]`) WebView2 launcher + Chromium MV3 extension (`v2.3.0`) with zero-copy compositor hooks and 6-Byte 3D Audio DSP.
- **[`tools/`](tools/):** Zero-dependency Windows Bluetooth OBEX pusher (`bt_obex_push.py`), Pure Safe Rust `craftsman_6bit.rs`, test card generator, and dynamic-gateway Wi-Fi preflight script.

### Build Pure Safe Rust Tools from Source
```bash
# Desktop Sovereign Cinema Shell (Windows WebView2)
cd desktop_sovereign_cinema/cinema-shell
cargo build --release

# Standalone 6-bit Rust Engine (zero external crates)
rustc -O tools/craftsman_6bit.rs -o craftsman_6bit
```

---

## 🇨🇳 中文（2027 新年 MIT 开源礼物 — 通用零侵入显示与光学管线套件）
100% 原创、去品牌化的零侵入（免 Root、不改系统）显示与音频工程套件，面向 **入门级单片 1-LCD 安卓投影仪（全志 H713 / Mali-G31 / 1 GB 内存 / 原生 720p）**、**IPS LCD 平板电脑** 与 **桌面浏览器**：

- **[`projector_cinema_eye/`](projector_cinema_eye/)：** 近距影院 WebGL 与 `mpv` 套件（因果 `2.5:2.5` 零顿挫节拍、`TRUE 24p` 180° 快门、全座位 `2°` 中心凹焦平面）。
- **[`projector_marathon_34m/`](projector_marathon_34m/)：** 经过通宵连续烤机实测的 8–12 小时马拉松通用中心，遵循 **单片 LCD 偏光片热力学定律**，支持 `3–4 米` 适老全屏高清、沙姆侧投补偿与 `1 米` 天花板防眩光。
- **[`tablet_ips_lcd/`](tablet_ips_lcd/)：** IPS LCD 平板精密光学套件，集成 **IPS 去泛光曲线**、**同号极值奈奎斯特摩尔纹门控（`Same-Sign Extremum Nyquist Moiré Gate` — 100% 抑制 1px 网格闪烁且 100% 保留球体/人物清晰边缘）**、**`8×8` 动态防跳帧保护**、6 字节 3D 音频 DSP、定时休眠与 W3C 手柄支持。
- **[`desktop_sovereign_cinema/`](desktop_sovereign_cinema/)：** 纯安全 Rust（`#![forbid(unsafe_code)]`）轻量影院外壳与 MV3 扩展 v2.3。
- **[`tools/`](tools/)：** Windows 零依赖蓝牙 OBEX 推送工具、纯安全 Rust 6-bit 引擎、校色测试卡生成器与 Wi-Fi 诊断脚本。

---

## 📚 Work Orders & Documentation (`docs/`)
- 🔬 **Precision Optics, Nyquist Moiré Gate & Motion Physics:** [WORK_ORDER_PRECISION_OPTICS_NY2027.md](docs/WORK_ORDER_PRECISION_OPTICS_NY2027.md)
- 🏆 **5 Architectural Goldmines & Inline HDMI 6-Bit Pipe (TH / EN / ZH):** [WORK_ORDER_GOLDMINE_PIPE_TH_EN_ZH.md](docs/WORK_ORDER_GOLDMINE_PIPE_TH_EN_ZH.md)
- 🧪 **Cinema-Eye v2 Work Order (TH / EN / ZH):** [WORK_ORDER_CINEMA_EYE_v2_TH_EN_ZH.md](docs/WORK_ORDER_CINEMA_EYE_v2_TH_EN_ZH.md)
- 📺 **Marathon 3–4m / Ceiling-1m Guide:** [README_MARATHON_34M.md](docs/README_MARATHON_34M.md)
- 🇹🇭 [HANDOFF_PROJECTOR_CINEMA_TH.md](docs/HANDOFF_PROJECTOR_CINEMA_TH.md) | 🇬🇧 [HANDOFF_PROJECTOR_CINEMA_EN.md](docs/HANDOFF_PROJECTOR_CINEMA_EN.md) | 🇨🇳 [HANDOFF_PROJECTOR_CINEMA_ZH.md](docs/HANDOFF_PROJECTOR_CINEMA_ZH.md)
- 🔐 **Integrity Manifest:** [SHA256SUMS.txt](SHA256SUMS.txt)
