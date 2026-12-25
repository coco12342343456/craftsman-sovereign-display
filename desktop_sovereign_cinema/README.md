# Craftsman Sovereign Cinema (YouTube + Netflix Auto-On 6-bit + 6-Byte Audio)

**ตราสัญลักษณ์:** 🍊 🍌 🍊  
**ต้นตำรับและผู้จัดทำ:** jk (jksakkiw) & Team Craftsman  
**สัญญาอนุญาต:** MIT License (`[SHIELD:JK-32/6-MIT-AS-IS]`)

100% ยำรวมร่างจากผลงานต้นตำรับของ **jk** เอง (ไม่พึ่งแอปคนอื่น):
- **ภาพ 6-bit GPU Compositor** (จาก `bitty-codebook-64b` + `projector-1lcd-6bit`): 5-Tap Unsharp + D65 แก้แสงฟ้า LED + 64-Step Perceptual Codebook LUT รันบน GPU Compositor โดยตรง (**ใช้ได้ทั้ง YouTube และ Netflix DRM ไม่จอดำ!**)
- **เสียง 6-Byte DSP** (จาก `craftsman-player/src/dsp.rs` + `zero-gc-audio-engine/craftsman-ext`): `VELVET` / `CRYSTAL` / `3D WIDE` / `BASS+` (3-Band EQ 110Hz/2.6kHz/8.5kHz + Mid/Side 3D Width + Soft Limiter)
- **โหมด Night EyeDimmer** (จาก `CraftsmanEyeDimmer`)
- **ตัวเปิดเบาหวิว Rust + WebView2** (จาก `lean-browser-shell`, ไม่มี Chrome กินแรม 2 GB!)
- **ตัวตรวจและเรียงไวฟายรับ** (ตามวินัย `--dry-run` จาก `openwrt-gaming-sqm-preset`)

## วิธีใช้งาน (เปิดเครื่องมาใช้ได้เลย ไม่ต้องกดอะไรซ้ำ)
1. **เรียงไวฟายรับก่อน:** รัน `wifi_order_check.ps1` (อ่านอย่างเดียว) หรือรันด้วย `-ApplyDns` (ตั้ง DNS `1.1.1.1 / 8.8.8.8`)
2. **เปิดดู YouTube / Netflix / ฟังเพลงเบาๆ ทันที (Auto-On 100%):**
   - ดับเบิลคลิก `Open_Craftsman_Cinema.bat` (หรือ `Open_YouTube_6bit.bat` / `Open_Netflix_6bit.bat` / `Open_Music_6Byte.bat`)
   - ล็อกอินครั้งเดียวจำถาวร (`WebView2Profile`)
   - กด `Alt+Shift+C` เปิดแผงปรับภาพ/เสียง | กด `Alt+Shift+V` สลับโหมดภาพ | กด `F11` เต็มจอ | กด `Win+K` แคสต์ขึ้น **1-LCD Android Projector**
3. **หรือใช้เป็น Extension บน Chrome / Edge / Kiwi Browser (บนโปรเจกเตอร์ 1-LCD Projector):**
   - โหลดโฟลเดอร์ `craftsman-cinema-ext/` ในโหมด Developer Mode -> เข้า `youtube.com` หรือ `netflix.com` ทำงานออโต้ทันที!
