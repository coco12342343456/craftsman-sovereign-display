# 完整交接单 — Craftsman 1-LCD Projector 6-bit 与 Cinema-Eye v2 套件（MIT）

- **文档编号：** `HANDOFF-1-LCD Projector-CINEMA-v2-2026-12-24-ZH`
- **配套研发工单：** [WORK_ORDER_CINEMA_EYE_v2_TH_EN_ZH.md](WORK_ORDER_CINEMA_EYE_v2_TH_EN_ZH.md)
- **原创作者：** `jk / jksakkiw`（工匠团队 / Team Craftsman — 🍊🍌🍊）
- **开源协议：** MIT License（`[SHIELD:JK-32/6-MIT-AS-IS]`）
- **安全与边界：** 零 Root、零绕过 ADB、零遥测、纯安全 Rust（`#![forbid(unsafe_code)]`），与已冻结的 `Craftsman v3.4` 发布版完全隔离。

---

## 1. 已验证交付成果总览（v2.0 Cinema-Eye）

| 模块 | 包内路径 | 实测验证结果 | 核心作用 |
| :--- | :--- | :--- | :--- |
| **1. 1-LCD Projector 全模式主程序 v2（Cinema-Eye 2°）** | `projector_cinema_eye/craftsman_projector_cinema_eye.html` | `node --check` 通过 \| `0 innerHTML` \| `GLSL ES 1.00` 严格通过（`19/19` uniforms，`49/49` DOM IDs） \| 节拍 `2.50:2.50 (1.00×)` @ **`32.7 MPix/s`** | 静默后台 v2 播放器：**因果 `2.5:2.5` 电影桥接**（零顿挫、零肥皂剧效应）+ **`TRUE 24p` 180° 快门** + **全座位 `2°` 中心凹光学焦平面引擎** + **胶片高光滚降与动态 35mm IGN 颗粒** + **AXIS-H713（`≤ 65 MPix/s`）** + 物理重排求解器 + 5 张校色卡 + RAM/Wi-Fi 诊断 |
| **2. Cinema-Eye v2 `mpv` 着色器与配置** | `projector_cinema_eye/craftsman_6bit_4k.txt` + `projector_cinema_eye/mpv.conf` | 5 门控 `W_focus` 与胶片高光单调曲线（`k=63 → 0.9753`）全部通过 | `mpv-android` GLSL 挂钩，将 `2°` 焦平面与动态 IGN 搭配 `tscale=oversample` 与 `32MiB` 内存护栏 |
| **3. 纯安全 Rust 6-bit 引擎** | `tools/craftsman_6bit.rs` + `tools/craftsman_6bit.exe` | Debug + Release `-O -D warnings` 零警告 \| 自测**通过**（严格 `64/64` 级 6-bit、纯黑/纯白 0 噪点、`8/16` 无偏 Bayer、720p CPU `117.5 ms`） | 1280×720 Catmull-Rom + 5-Tap 亮度 CAS + D65 暖色校正 + 6-bit 4×4 Bayer + `--push-file` 蓝牙直推 |
| **4. 零依赖蓝牙 OBEX 推送器** | `tools/bt_obex_push.py` | 实测直推 `1-LCD Projector` 全部成功（`OK=0xA0`，`max_pkt=8192`） | 基于 Windows WinSock `AF_BTH`（`UUID 0x1105` OBEX OPP）直推，无需 USB 双公头线、无需 ADB、不受公用防火墙拦截 |
| **5. Sovereign Cinema 轻量影院外壳（Windows）** | `windows_cinema_shell/craftsman-cinema-shell.exe`（`v2.2`） | Release LTO `1.05 MiB`（`#![forbid(unsafe_code)]`，零警告，`JS` 通过，`0 innerHTML`） | 轻量 YouTube / Netflix / YouTube Music 应用：**DirectComposition 零拷贝** + 自动锁定 YouTube 高清 + `jk` 原创 **6 字节 3D 音频 DSP** |
| **6. Manifest V3 影院扩展** | `windows_cinema_shell/craftsman-cinema-ext/` | `node --check` 通过（零 `innerHTML`，兼容 YouTube Trusted Types CSP） | 适用于 Edge / Chrome / Kiwi 浏览器 |
| **7. 校色卡与 Wi-Fi 预检脚本** | `projector_cinema_eye/projector_test_card_native720p.png`、`projector_ab_demo_720p.png`、`tools/wifi_order_check.ps1` | 1280×720 图像逐像素确认 + Wi-Fi 预检只读模式通过 | 检测 `Keystone=0`、`1px` 对焦、`0/63..14/63` 黑位与网络抖动 |

---

## 2. 现场实测锁定的 8 条工程铁律（v1 + v2 全集）

1. **`全志 H713 + Mali-G31 MP2` 物理上限：** 硬件 `CedarX` VPU 最高支持 **`1080p @ 60fps`** 与 **`4K @ 30fps`**（VP9 / HEVC / H.264；无 `4K @ 60fps`、无 `AV1` 硬解）。`Mali-G31 MP2` 低温甜点区为 **`≤ 65 MPix/s`**，须使用 **`mediump` FP16** + **3-Tap 硬件双线性** + 严格 `GLSL ES 1.00` 语法（构造函数前禁止写精度修饰符）。
2. **`2.4 GHz` Wi-Fi 与蓝牙共存损耗（`-40%` 至 `-60%` 吞吐）：** 蓝牙仅用于推文件，观看 2.4 GHz 流媒体时**关闭蓝牙**（或切换 **5 GHz**）。
3. **零拷贝硬件直通层（`Keystone = 0° / Zoom = 100%`）与塑料镜头 10 分钟预热：** 电子梯形/缩放会破坏硬件层导致清晰度损失 `30%–50%` 并升温；开机预热 10 分钟再锁 `1px` 对焦，投屏 **`60–85 英寸`**（`1/r²` 规律）。
4. **零重复帧同步 + 因果 `2.5:2.5` 电影节拍（v2 新增）：** 双纹理乒乓零拷贝在 `24p/25p` 短停留（`≤ 2.35` VSync）帧插入单次 `0.50` 桥接，使帧时长从 `1.50×` 顿挫变为严格 **`1.00×`（`2.50:2.50`）**，**零肥皂剧效应**且仅耗 **`32.7 MPix/s`**；`50p/60p` 支持 `180°` 快门柔化及 **`TRUE 24p`** 去除演播室数码感。
5. **全座位 `2°` 中心凹光学焦平面门控（v2 新增）：** 严禁全屏同等锐化，也不可用固定中心圆虚化；5 重内容门控（`wDof × wRet × wMot × wSkin × wLens 82% 安全区`）确保左右三分位主体在任意座位均获对称 `W=1.000` 清晰度，同时让虚化背景、暗部噪点、高光与快速摇镜柔和自然，配合胶片高光滚降与动态 35mm IGN 颗粒。
6. **严禁对 `<video>` 使用 SVG `<feConvolveMatrix>` 或无抖动 6-bit LUT：** 6-bit 量化必须在带抖动的 WebGL/GLSL 着色器中完成；Windows WebView2 须维持 **DirectComposition 零拷贝**。
7. **YouTube Trusted Types CSP（零 `innerHTML`）、脏键缓存与 `1 GB` RAM 治理：** 纯 DOM 构建，禁止定时器重建滤镜节点；H713 安装 **SmartTube 32 位（`armeabi-v7a`）** 释放 `~150 MB` 内存并禁用 `AV1`。
8. **v2 投影仪主板配套参数：** 将 1-LCD Projector 主板菜单 **`Sharpness` 降至 `10–15`**（防止主板强行锐化虚化背景）+ **`Warm`** + **`Keystone=0° / Zoom=100%`**。

---

## 3. 上手玩转步骤
- **蓝牙 OBEX 直推 v2 两个核心文件（无需解压 `.zip`）：**
  - `tools\craftsman_6bit.exe --push-file projector_cinema_eye\craftsman_projector_cinema_eye.html <XX:XX:XX:XX:XX:XX>`
  - `tools\craftsman_6bit.exe --push-file projector_cinema_eye\craftsman_6bit_4k.txt <XX:XX:XX:XX:XX:XX>`
- **投影端运行：** 打开 `craftsman_projector_cinema_eye.html`（默认静默开启 `🎬 FILM สมูท` + `👁 Cinema-Eye 2°`；点击右下角 `⚙` 可切换 `SPLIT A/B`、`🎞️ TRUE 24p` 或调节 `👁 2°โฟกัส`）。
- **Windows 端（或 `Win+K` 投屏）：** 运行 `windows_cinema_shell\Open_Craftsman_Cinema.bat`（`1.05 MiB` 零拷贝 + 6 字节音频 DSP）。
