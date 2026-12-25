# ใบงานวิจัยและค้นพบขุมทอง — สถาปัตยกรรมท่อ 6-Bit ไร้การแตะระบบ (Serendipitous Goldmine: Closed-Console Wall → Universal Pipe Architecture)
# R&D Discovery Work Order — Unintended Goldmines & Universal Zero-Touch 6-Bit Pipe | 研发发现工单 — 意外金矿与全平台零侵入 6-Bit 管线架构

- **Work Order ID:** `WO-CRAFTSMAN-GOLDMINE-PIPE-2026-12-24`
- **Author / Originator / 原创作者:** `jk / jksakkiw` (Team Craftsman / ทีมคราฟแมน / 工匠团队 — 🍊🍌🍊)
- **License / 协议:** MIT License — Copyright (c) 2026 `jk / jksakkiw` (`[SHIELD:JK-32/6-MIT-AS-IS]`)
- **Core Theme / หลักคิดหลัก:** *"ของที่ไม่ได้ต้องการเนี่ยแหละขุมทองดีๆ"* — การชนกำแพงจริงของเครื่องเกมระบบปิด (Nintendo Switch) ต่อเนื่องจากโจทย์โปรเจคเตอร์มาราธอน 8–12 ชม./วัน (`1-LCD Projector` Marathon 3–4 ม. / บิดมุม / เพดาน 1 ม.) กลับเปิด **5 ขุมทองทางสถาปัตยกรรม** ที่ต่อยอดเป็นโปรดักต์ระดับอุตสาหกรรมได้แบบ **100% ถูกกฎหมาย ไม่แตะ OS และไม่พังตามอัปเดตเฟิร์มแวร์**

---

## 🇹🇭 ส่วนที่ 1 — ใบงานภาษาไทย (5 ขุมทองที่ค้นพบจริงจากการชนกำแพงหน้างาน)

### ขุมทองที่ 1 — สถาปัตยกรรม **"กล่องท่อคร่อมสาย HDMI" (`Inline HDMI 6-Bit Pipe`)**
> *จุดเริ่มต้นที่ไม่ได้ตั้งใจ:* พยายามเอาสูตร 6-Bit + ลดคอขวด YouTube ไปใส่ใน **Nintendo Switch Stock OS** แบบ *"ไม่แตะระบบ + ไม่กดยืนยัน"* → ชนกำแพง Horizon OS (Signed Sandbox + ไม่มี BT OBEX + ท่อ YouTube เข้ารหัส TLS/QUIC + จอย Pro Controller เป็นแค่ HID 64 ไบต์เข้า GPU ไม่ได้)

- **ทำไมการชนกำแพงนี้ถึงกลายเป็น "ขุมทองระดับโปรดักต์":**
  - การพยายามแก้ข้างใน OS คอนโซลระบบปิดเป็น **ทางตันทางวิศวกรรมและกฎหมาย** (พังทุกครั้งที่อัปเดตเฟิร์มแวร์, เสี่ยงโดนแบนออนไลน์, ใช้ได้แค่เครื่องรุ่นเดียว, ติดกรอบข้อตกลงผู้ผลิต)
  - แต่เมื่อถอยออกมาแปะท่อที่ **พอร์ต HDMI ขาออกนอกเครื่อง** (แนวเดียวกับอุปกรณ์อุตสาหกรรมแท้เช่น `mClassic` / `RetroTINK`):
    ```text
    [Switch / PS5 / Xbox / TV Box / มือถือ]
                   │  HDMI Out (0% แตะ OS, 0 การกดยืนยัน)
                   ▼
    ┌─────────────────────────────────────────────────────┐
    │  Craftsman Inline 6-Bit Pipe (FP16 + 6-Byte Audio)  │
    │  • Cinema-Eye v2 / Elder-Clear 3–4m / Ceiling 1m    │
    │  • Skin-Protected Vibrance + Anti-Glare Knee        │
    │  • Low-Latency Game Mode + AXIS Thermal Guard       │
    └─────────────────────────────────────────────────────┘
                   │  HDMI Out (Enhanced Live Signal)
                   ▼
           [TV / Monitor / 1-LCD Projector]
    ```
  - **แตะ OS ต้นทาง = `0%`**, **กดยืนยันบนคอนโซล = `0` ครั้ง**, **ไม่พังเมื่อ Nintendo/Sony อัปเดตเครื่อง**, **ไม่โดนแบนออนไลน์**, และ **ทำครั้งเดียวใช้ได้กับทุกเครื่องที่มีพอร์ต HDMI บนโลก + ปล่อย MIT หรือทำเป็นกล่องฮาร์ดแวร์ขายจริงได้อย่างถูกกฎหมาย 100%**
- **แผนพัฒนา 2 ขั้น:**
  1. **Phase 1 (ต้นแบบทันทีบน PC):** `Switch Dock → USB HDMI Capture (UVC) → Craftsman Sovereign HDMI 6-Bit Live Engine (WebGL / Pure Safe Rust)`
  2. **Phase 2 (กล่องฮาร์ดแวร์เดี่ยว Standalone):** พอร์ตโค้ด Rust + Vulkan/GLSL ลงบอร์ด Linux SBC ขนาดฝ่ามือที่มี `HDMI-IN + HDMI-OUT` เสียบปลั๊กทำงานออโต้ไร้คอม

---

### ขุมทองที่ 2 — กฎความจริง **"ซิลิคอนโหดพ่ายให้ท่ออ้วน" (`Silicon vs. Software Bloat Paradox`)**
> *หลักฐานวัดจริงข้ามสถาปัตยกรรม 3 แพลตฟอร์ม (Switch vs. 1-LCD Projector vs. PC)*

| เครื่อง / ชิป | กำลังซิลิคอนจริง | จุดที่ลื่นโหด (Clean Pipe) | จุดที่ติดคอขวด (Bloat Pipe) |
| :--- | :--- | :--- | :--- |
| **Nintendo Switch** (`Tegra X1`, `256-core Maxwell`, `4 GB LPDDR4`, `~10–15 W`) | แรงกว่า `H713` หลายเท่า | เกมที่ใช้ `NVN API` ตรงๆ รีดภาพพอร์ตยุค PS4 (`Witcher 3`, `DOOM Eternal`, `NieR:Automata`) ได้คมบนฝ่ามือ | แอป YouTube ครอบด้วยเบราว์เซอร์ **`Cobalt` (HTML5/JS)** + ล็อก CPU `1.02 GHz` + พกพาล็อก GPU `307–384 MHz` / แรม `1331 MHz` + ไม่มีฮาร์ดแวร์ถอด `AV1` + ค่าโรงงาน `MTU=1400` → เกิดกระตุกจน ABR หั่นบิตเรตภาพเป็นวุ้น |
| **1-LCD Android Projector** (`Allwinner H713`, `Mali-G31 MP2`, `1 GB RAM`, `Native 720p`) | ชิปเล็ก แรมจำกัด | ล็อก `720p ≤ 30 FPS` (`22.1–27.6 MPix/s` = `34%–42.5%` ของลิมิตเย็น `65 MPix/s`) + Zero-Copy W3C Compositor + `Zoom=100%` → คม นิ่ง อึด 8–12 ชม./วัน | รัน 4K60 / แอป OS จองแรม / ซูมดิจิทัล → ร้อนจัด เฟรมดรอป จอเบลอ |
| **PC / Open Hardware** (`NVIDIA GPU` + Pure Safe Rust `#![forbid(unsafe_code)]`) | ชิปแรง + ท่อเปิด 100% | รันเต็มสูตร 6-Bit + 6-Byte Audio + `AXIS < 65°C` ไร้ข้อจำกัด | — |

- **สูตรปลดคอขวด 5 จุดบน Switch Stock OS (`0` บาท, `0%` แตะระบบ):**
  1. เสียบ **Dock** เมื่อต่อจอนอก (ปลด GPU `307–384 → 768 MHz`, แรม `1331 → 1600 MHz`)
  2. ล็อก `TV Resolution = 720p` เมื่อต่อ **`1-LCD Projector` (`1280×720` แท้)** → พิกเซล **1:1** ตัดเบลอจากการย่อซ้อน (`1080p → 720p`) และลดโหลดท่อภาพลง **`2.25×`** (`2.07 MP` → `0.92 MP`)
  3. ล็อก `RGB Range` ให้ตรงกับจอ (`Limited` หรือ `Full` ห้ามปล่อย `Automatic` เพี้ยนดำลอย)
  4. ปรับ **`MTU = 1500`** (แทนค่าโรงงาน `1400`) + ใช้ Wi-Fi **`5 GHz`**
  5. ปิด **`Previews`** (เล่นตัวอย่างคลิปอัตโนมัติ) ในแอป YouTube + ใช้มือถือ/คอมกดส่งคิวแทนการไถ UI `Cobalt`

---

### ขุมทองที่ 3 — กฎฟิสิกส์ **"โพลารอยด์ 1-LCD + ระยะยิง `1/r²` มาราธอน 8–12 ชม./วัน"**
> *ค้นพบระหว่างออกแบบชุด `1-LCD Projector` เครื่อง 2 (`craftsman_projector_marathon_34m.html` v2.0 + `Craftsman Sovereign Cinema v2.3`)*

1. **กฎความร้อนฟิล์มโพลารอยด์ 1-LCD (สวนความเชื่อเดิม!):**
   - บนโปรเจคเตอร์ TFT-LCD แผงเดี่ยว **พิกเซลสีดำสนิทไม่ได้ช่วยลดความร้อนจอ** — แต่มันทำให้ฟิล์มโพลารอยด์หน้าจอ **ดูดกลืนแสง LED สีขาวกลายเป็นความร้อนสะสม** (ต้นเหตุจอเหลือง/ไหม้กลางแผ่น!)
   - การยกโทนกลางแบบ Monotonic (`FAR_3_4M`: `in 30% → 35.9%`, `in 50% → 56.2%`, `avg_exit = 53.3%`) จึงได้ประโยชน์ 2 เด้ง: **ภาพไกล 3–4 ม. ชัดสว่างขึ้น และปล่อยโฟตอนหลุดออกนอกเลนส์มากขึ้นแทนที่จะเผาฟิล์มโพลารอยด์** ควบคู่กับการล็อก Mali-G31 ไว้ที่ `22.1–27.6 MPix/s` (`0.0 MPix/s` ตอน Idle)
2. **กฎกำลังสองผกผัน `1/r²` ระหว่างผนัง 3–4 ม. กับเพดาน 1 ม.:**
   - หงายเครื่องยิงเพดาน `1 ม.` แสงจะเข้มข้นกว่ายิงผนัง `3–4 ม.` ถึง **`9×–16×`** ต่อพื้นที่! → แก้ด้วยปุ่มเดียว `CEILING_1M` กดพีคลงเหลือ **`74.3%`** + กรองแสงสีฟ้าอุ่น 450nm สบายตาผู้สูงอายุ พร้อมกฎเหล็กห้ามวางช่องลมบนหมอน/ผ้าห่ม
3. **สูตร Elder-Clear Full-Frame + Scheimpflug Corner-Tilt:**
   - ล็อก `Zoom = 100%` (`0%` ขอบเบลอ), **Skin-Protected Perceptual Vibrance (`+28%`)** (ใบไม้ `+23.0%`, ท้องฟ้า `+19.0%`, สีผิวคนเอเชีย `+7.1%` ธรรมชาติไม่ส้ม, สีสดเดิม `+3.6%`, แสงจ้า `+0.3%`), และตัวชดเชยความคมเอียงระนาบโฟกัส Scheimpflug (`◀ ซ้ายไกล / ● ตรง 0° / ขวาไกล ▶`, `HALO_CLAMP = ±0.048`)

---

### ขุมทองที่ 4 — **"รีโมตโซฟา `Pro Controller` ผ่าน W3C Gamepad API" (โบนัสจากสแกน Bluetooth)**
> *จุดเริ่มต้นที่ไม่ได้ตั้งใจ:* ยิงสแกน Win32 Bluetooth (`BluetoothAPIs.dll`) เพื่อพิสูจน์ว่าตัวเครื่อง Switch ไม่ประกาศตัวใน Inquiry (`0` เครื่อง) แต่กลับเจอจอย **`Nintendo Switch Pro Controller` (`VID 057E / PID 2009`, `COD 0x002508`)** ที่จับคู่ไว้ใน Windows อยู่แล้ว

- **ขุมทองที่ได้จริง (ถูกกติกา 100% ไม่ปลอมตัวตน HID):**
  - แทนที่จะพยายามปลอมตัวคอมเป็นจอยเข้า Switch → **เอาตัวจอย `Pro Controller` ของแท้มาควบคุม `Craftsman Sovereign Cinema v2.3` และ `Marathon Universal TV Hub` ผ่านมาตรฐาน W3C Gamepad API!**
  - กด `D-pad / A-B-X-Y / L-R` จากโซฟาเพื่อสลับโหมด `ไกล 3–4 ม. / บิดมุม / เพดาน 1 ม. / Cinema-Eye`, เลือกช่องโปรดผู้สูงอายุ, และสลับโปรไฟล์ **6-Byte Audio DSP** ได้ทันทีแบบ 0 บาท 0 แตะระบบ!

---

### ขุมทองที่ 5 — โมเดล **"2 ปลายท่ออิสระ" (`Dual-Boundary Sovereign Insertion`)** สำหรับทุกแพลตฟอร์มระบบปิด
สรุปหลักการมาตรฐานของ `Team Craftsman` เมื่อเจอฮาร์ดแวร์/OS ระบบปิดใดๆ ในอนาคต:
1. **ปลายท่อต้นน้ำ (Upstream Pre-Bake):** ฝัง 6-Bit LUT / Tone Curve ลงไฟล์วิดีโอหรือสตรีมก่อนส่งขึ้น YouTube/Live → **ทุกเครื่องปิดบนโลก (Switch / PS5 / Smart TV) ได้ภาพสูตรเราที่ `0%` GPU โหลดเพิ่ม**
2. **ปลายท่อปลายน้ำ (Downstream Inline Pipe):** รับสัญญาณสดหลังพอร์ต `HDMI Out` เข้ากล่อง/คอมรัน **6-Bit Live Engine** → **ครอบคลุม YouTube ทุกช่อง + เกมทุกเกมที่ `0%` การแตะ OS**
3. **Zero-Spoofing / Zero-Bypass Charter:** ไม่เจาะ Sandbox, ไม่ทำ MITM ปลอม Certificate, ไม่ปลอม MAC/HID — เพราะสถาปัตยกรรม 2 ปลายท่อสะอาดกว่า ทนทานกว่า และต่อยอดเชิงพาณิชย์/MIT ได้อย่างเสรี 100%

---

## 🇬🇧 Section 2 — English Executive Summary (The 5 Serendipitous Goldmines)

Attempting a strictly zero-touch, zero-confirmation YouTube enhancement on a locked retail **Nintendo Switch** — immediately after shipping the **8–12 h/day Marathon `3–4 m / Corner-Tilt / Ceiling-1 m` Elder-Clear** projector suite — turned an "unwanted hard wall" into **5 high-value architectural discoveries**:

1. **Inline HDMI 6-Bit Pipe (Universal Product Architecture):** Locked consoles (`Horizon OS` signed sandbox, no BT OBEX, TLS-encrypted YouTube, HID-only 64-byte controller reports) prove internal OS mods are brittle dead ends. Placing our **6-Bit FP16 + 6-Byte Audio DSP** inline on standard `HDMI Out` (`mClassic / RetroTINK` class) achieves **0% OS touch, 0 confirmation prompts, 0 ban risk, immunity to firmware updates**, and universal compatibility across Switch, Switch 2, PS5, Xbox, TV boxes, and projectors. (Stage 1: PC + USB UVC Capture; Stage 2: standalone Pure Safe Rust SBC/FPGA appliance.)
2. **Silicon vs. Software Bloat Paradox:** `Tegra X1` (`256-core Maxwell`, `4 GB RAM`, `10–15 W`) achieves PS4-class native ports via bare-metal `NVN`, yet stutters on YouTube due to the `Cobalt` HTML5/JS container, `1.02 GHz` CPU lock, handheld downclocks (`307–384 MHz` GPU / `1331 MHz` EMC), lack of hardware `AV1`, `1080p → 720p` double scaling (`2.25×` wasted pixels on native 720p projectors), and default `MTU = 1400`. Zero-touch unclogging (Dock + native `720p` 1:1 + matched `RGB Range` + `MTU 1500` on 5 GHz + disabling `Previews`) recovers substantial smoothness at zero cost.
3. **1-LCD Polarizer Thermal Law & `1/r²` Optics:** On single-panel TFT-LCD projectors, black pixels convert LED power into **polarizer heat** (burn spots); monotonic perceptual midtone lift (`avg_exit = 53.3%`) + `720p ≤ 30 FPS` (`22.1–27.6 MPix/s`, `34–42.5%` of `65 MPix/s` cool cap) protects panel longevity across 8–12 h/day runs, while one-tap `CEILING_1M` (`74.3%` peak) counters `9×–16×` close-throw `1/r²` glare and Scheimpflug `L↔R` focus slope balances corner-tilt clarity for elderly viewers (`Zoom = 100%`, Skin-Protected Vibrance).
4. **W3C Gamepad API Bonus:** Live Bluetooth diagnostics (`BluetoothAPIs.dll`) verified zero discoverable Switch consoles while surfacing paired `Nintendo Pro Controllers` (`VID 057E / PID 2009`), unlocking a 100% standard, zero-spoofing couch remote for `Craftsman Sovereign Cinema v2.3` and `Marathon Universal TV Hub`.
5. **Dual-Boundary Sovereign Insertion Model:** Every sealed consumer platform retains two lawful, zero-touch insertion points — **Upstream Pre-Bake** (zero receiver GPU load) and **Downstream Inline HDMI** (works on all streams and games).

---

## 🇨🇳 第三部分 — 中文摘要（五大意外金矿与全平台零侵入架构）

在完成 **8–12 小时/天马拉松长距 3–4 米 / 侧投 / 1 米天花板适老高清方案** 后，尝试在不触碰系统、免确认的前提下优化封闭式 **Nintendo Switch** 的 YouTube 管线，虽然遇到原生系统沙盒墙，却意外挖掘出 **5 大可产品化的架构金矿**：

1. **外置 HDMI 串接 6-Bit 管线 (`Inline HDMI 6-Bit Pipe`)：** 与其脆弱地修改封闭主机系统，不如采用工业界合法成熟的 **HDMI 外置串接盒** 架构（`主机 HDMI → Craftsman 6-Bit + 6-Byte 音频管线 → 电视/投影仪`）：**0% 触碰系统、0 确认、不怕固件升级、无封号风险**，通吃 Switch / PS5 / Xbox / 电视盒与投影仪（第一阶段：PC + USB UVC 采集卡原型；第二阶段：Pure Safe Rust 独立迷你盒子）。
2. **芯片算力与软件臃肿悖论：** Switch 的 `Tegra X1`（4 GB 内存）在纯净 `NVN` 管线下能流畅跑出 PS4 级大作，但在 YouTube 中却因 `Cobalt` HTML5/JS 容器、`1.02 GHz` 锁频、掌机降频、无硬件 `AV1`、`1080p→720p` 双重缩放（浪费 `2.25×` 像素）与默认 `MTU=1400` 出现卡顿。纯原生 5 步无侵入调优（底座解锁频率 + 720p 1:1 点对点 + RGB 范围对齐 + 5GHz/MTU 1500 + 关闭自动预览）即可显著疏通瓶颈。
3. **单片 LCD 偏光片热力学定律与 `1/r²` 光距倒置：** 单片 TFT-LCD 投影仪显示纯黑像素会让前偏光片吸收白光 LED 能量发热烧屏；单调提升中灰透光率（`avg_exit = 53.3%`）配合 `720p ≤ 30 FPS`（`22.1–27.6 MPix/s`）可实现 8–12 小时低温长跑；一键 `CEILING_1M`（`74.3%` 峰值）抑制 `1 米` 天花板 `9×–16×` 刺眼眩光，并配合沙姆定律侧投清晰度斜率与护肤自然饱和度，确保长辈全屏 `Zoom = 100%` 清晰护眼。
4. **标准 W3C Gamepad API 意外收获：** 实测蓝牙扫描在验证 Switch 主机不广播发现模式的同时，发现了已配对的 `Pro Controller`（`VID 057E / PID 2009`），可直接通过浏览器标准 W3C Gamepad API 变身 `Craftsman Sovereign Cinema v2.3` 与 `Marathon TV Hub` 的无线沙发遥控器。
5. **双边界零侵入插入模型：** 面对任何封闭硬件，均存在两大完全合法、零侵入的插入点——**上游预烘焙（Upstream Pre-Bake）** 与 **下游 HDMI 串接（Downstream Inline Pipe）**。

---

## 🛠️ สถานะคลังงานและก้าวต่อไป (Actionable Next Tracks)
- [x] **Track A — LIVE FIELD VERIFIED PASS (`2026-12-24 18:24 +07:00`) + OVERNIGHT MARATHON BURN-IN PASS (`2026-12-24 → 2026-12-25 13:07 +07:00`):** ทดสอบจริงหน้างานและเปิดยาวข้ามคืนบน `1-LCD Projector` เครื่อง 2 (`craftsman_projector_marathon_34m.html` v2.0) ผลยืนยันด้วยตาจริงจาก `jk`:
  - **ความร้อน & ความอึดข้ามคืน (Overnight Burn-In):** **ไม่ร้อน — นั่งดูเพลินจนเผลอหลับยันเช้า ตื่นมาเครื่องยังนิ่ง สว่างคาตา ไม่น็อก ไม่ตัดดับ** (ยืนยันกฎ 1-LCD Polarizer Thermal Law + `720p ≤ 30 FPS` `≤ 27.6 MPix/s` ผ่านการใช้งานต่อเนื่องระดับมาราธอน 8–12+ ชม. จริง!)
  - **ความคม/ความชัด & ความสบายตา:** **ภาพคม ชัดพอๆ กับทีวี และสบายตาจนเผลอหลับได้เองแบบไม่ล้าตา** (ยืนยันสูตร Full-Frame Elder Clarity `Zoom = 100%` + Skin-Protected Vibrance + Anti-Glare Highlight Knee)
  - **ความลื่น:** **ลื่นหารเฟรมมาแล้ว** (เฟรมนิ่งไม่กระแทก)
  - **มิติสีดำ/เงามืด:** **สีดำได้ ไม่ดำสนิทตามข้อจำกัดจอ 1-LCD แต่แก้จุดบอดในเงามืดได้ดีมาก** (รายละเอียดเงาไม่จม + ฟิล์มโพลารอยด์ไม่ดูดความร้อนสะสม)
- [x] **Track D (MIT Master Release Pack `v2.1` — `2026-12-25`):** รวม Machine #1 (Cinema-Eye v2) + Machine #2 (Marathon Universal v2.0 — Overnight Burn-In Verified) + Sovereign Cinema v2.3 + ใบงานชุดนี้ ตรวจ `0` privacy leaks + SHA-256 manifest แล้วแพ็คเป็นชุดมาสเตอร์ (`craftsman-sovereign-display.zip`)
- [ ] **Track B (Zero-Cost Quick Win):** เพิ่ม **W3C Gamepad API (`Pro Controller`)** และ **Sleep Timer** กันหลับเพลินยันเช้า ลงใน `craftsman_projector_marathon_34m.html` (v2.1) และ `Craftsman Sovereign Cinema`
- [ ] **Track C (Flagship Prototype):** สร้าง **`Craftsman Sovereign HDMI 6-Bit Live Engine`** (รับภาพ UVC Capture จาก Switch Dock / คอนโซลอื่น รันสูตร 6-Bit FP16 + 6-Byte Audio สดๆ บนคอม)
