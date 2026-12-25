#![forbid(unsafe_code)]
//! Craftsman 6-bit Display Engine — Pure Safe Rust (Zero External Crates)
//! Target Hardware: 1-LCD Android Projector (Native 1280x720 TFT-LCD, 6-bit Panel)
//! Pipeline: Catmull-Rom 1280x720 Native Lock -> 5-Tap Luma CAS ->
//!           Single-LCD Perceptual Tone Curve -> 6-bit (64-level) + 4x4 Bayer Dither
//! MIT License — Copyright (c) 2026 jk / jksakkiw (Team Craftsman)

use std::env;
use std::fs;
use std::path::Path;
use std::process::{self, Command};
use std::time::Instant;

const NATIVE_W: usize = 1280;
const NATIVE_H: usize = 720;
const DEFAULT_BT_MAC: &str = "XX:XX:XX:XX:XX:XX";

const BAYER_4X4: [[f32; 4]; 4] = [
    [ 0.0,  8.0,  2.0, 10.0],
    [12.0,  4.0, 14.0,  6.0],
    [ 3.0, 11.0,  1.0,  9.0],
    [15.0,  7.0, 13.0,  5.0],
];

struct Config {
    sharpen: f32,
    overshoot: f32,
    shadow_lift: f32,
    mid_contrast: f32,
    warm_d65: f32,
    split_ab: bool,
}

impl Default for Config {
    fn default() -> Self {
        Self::cinema()
    }
}

impl Config {
    fn cinema() -> Self {
        Self { sharpen: 0.55, overshoot: 0.04, shadow_lift: 0.040, mid_contrast: 0.12, warm_d65: 0.03, split_ab: false }
    }
    fn razor() -> Self {
        Self { sharpen: 0.85, overshoot: 0.04, shadow_lift: 0.025, mid_contrast: 0.14, warm_d65: 0.01, split_ab: false }
    }
    fn night() -> Self {
        Self { sharpen: 0.50, overshoot: 0.04, shadow_lift: 0.055, mid_contrast: 0.08, warm_d65: 0.06, split_ab: false }
    }
}

#[inline]
fn clamp01(v: f32) -> f32 {
    if v < 0.0 { 0.0 } else if v > 1.0 { 1.0 } else { v }
}

#[inline]
fn luma709(r: f32, g: f32, b: f32) -> f32 {
    0.2126 * r + 0.7152 * g + 0.0722 * b
}

#[inline]
fn perceptual_lcd_curve(x: f32, lift: f32, contrast: f32) -> f32 {
    let inv = 1.0 - x;
    let lifted = clamp01(x + (lift * 6.75) * x * inv * inv * inv);
    let sc = lifted * lifted * (3.0 - 2.0 * lifted);
    clamp01(lifted + (sc - lifted) * contrast)
}

#[inline]
fn quantize_6bit_bayer(v: f32, x: usize, y: usize) -> u8 {
    let d = (BAYER_4X4[y & 3][x & 3] + 0.5) / 16.0 - 0.5;
    let q = (v * 63.0 + d + 0.5).clamp(0.0, 63.0).floor();
    (q * (255.0 / 63.0)).round().clamp(0.0, 255.0) as u8
}

/// Catmull-Rom 1D cubic weight (sharp native downscale/upscale without ringing)
#[inline]
fn catmull_rom(t: f32) -> f32 {
    let a = t.abs();
    if a <= 1.0 {
        1.5 * a * a * a - 2.5 * a * a + 1.0
    } else if a < 2.0 {
        -0.5 * a * a * a + 2.5 * a * a - 4.0 * a + 2.0
    } else {
        0.0
    }
}

fn resample_to_native_720p(src: &[u8], sw: usize, sh: usize) -> Vec<f32> {
    let mut out = vec![0.0f32; NATIVE_W * NATIVE_H * 3];
    if sw == NATIVE_W && sh == NATIVE_H {
        for (dst, &b) in out.iter_mut().zip(src.iter()) {
            *dst = b as f32 / 255.0;
        }
        return out;
    }
    let sx_scale = sw as f32 / NATIVE_W as f32;
    let sy_scale = sh as f32 / NATIVE_H as f32;

    for dy in 0..NATIVE_H {
        let sy = (dy as f32 + 0.5) * sy_scale - 0.5;
        let iy = sy.floor() as isize;
        let fy = sy - iy as f32;
        let wy = [
            catmull_rom(fy + 1.0),
            catmull_rom(fy),
            catmull_rom(fy - 1.0),
            catmull_rom(fy - 2.0),
        ];

        for dx in 0..NATIVE_W {
            let sx = (dx as f32 + 0.5) * sx_scale - 0.5;
            let ix = sx.floor() as isize;
            let fx = sx - ix as f32;
            let wx = [
                catmull_rom(fx + 1.0),
                catmull_rom(fx),
                catmull_rom(fx - 1.0),
                catmull_rom(fx - 2.0),
            ];

            let mut acc = [0.0f32; 3];
            let mut wsum = 0.0f32;
            for (ky, &wy_k) in wy.iter().enumerate() {
                let py = (iy + ky as isize - 1).clamp(0, sh as isize - 1) as usize;
                for (kx, &wx_k) in wx.iter().enumerate() {
                    let px = (ix + kx as isize - 1).clamp(0, sw as isize - 1) as usize;
                    let w = wy_k * wx_k;
                    let idx = (py * sw + px) * 3;
                    acc[0] += src[idx] as f32 * w;
                    acc[1] += src[idx + 1] as f32 * w;
                    acc[2] += src[idx + 2] as f32 * w;
                    wsum += w;
                }
            }
            let inv = if wsum.abs() > 1e-6 { 1.0 / (255.0 * wsum) } else { 1.0 / 255.0 };
            let oidx = (dy * NATIVE_W + dx) * 3;
            out[oidx] = clamp01(acc[0] * inv);
            out[oidx + 1] = clamp01(acc[1] * inv);
            out[oidx + 2] = clamp01(acc[2] * inv);
        }
    }
    out
}

fn process_6bit_720p(img_f32: &[f32], cfg: &Config) -> Vec<u8> {
    let mut out = vec![0u8; NATIVE_W * NATIVE_H * 3];
    let peak = -1.0 / (8.0 + (5.0 - 8.0) * cfg.sharpen.clamp(0.0, 1.0));
    let mid_x = NATIVE_W / 2;

    for y in 0..NATIVE_H {
        let ym = y.saturating_sub(1);
        let yp = (y + 1).min(NATIVE_H - 1);
        for x in 0..NATIVE_W {
            let i = (y * NATIVE_W + x) * 3;
            let (cr, cg, cb) = (img_f32[i], img_f32[i + 1], img_f32[i + 2]);

            if cfg.split_ab && x == mid_x {
                out[i] = 0;
                out[i + 1] = 220;
                out[i + 2] = 255;
                continue;
            }
            if cfg.split_ab && x < mid_x {
                out[i] = (cr * 255.0).round() as u8;
                out[i + 1] = (cg * 255.0).round() as u8;
                out[i + 2] = (cb * 255.0).round() as u8;
                continue;
            }

            let xm = x.saturating_sub(1);
            let xp = (x + 1).min(NATIVE_W - 1);
            let in_idx = (ym * NATIVE_W + x) * 3;
            let is_idx = (yp * NATIVE_W + x) * 3;
            let iw_idx = (y * NATIVE_W + xm) * 3;
            let ie_idx = (y * NATIVE_W + xp) * 3;

            let yc = luma709(cr, cg, cb);
            let yn = luma709(img_f32[in_idx], img_f32[in_idx + 1], img_f32[in_idx + 2]);
            let ys = luma709(img_f32[is_idx], img_f32[is_idx + 1], img_f32[is_idx + 2]);
            let yw = luma709(img_f32[iw_idx], img_f32[iw_idx + 1], img_f32[iw_idx + 2]);
            let ye = luma709(img_f32[ie_idx], img_f32[ie_idx + 1], img_f32[ie_idx + 2]);

            let mn = yc.min(yn.min(ys).min(yw.min(ye)));
            let mx = yc.max(yn.max(ys).max(yw.max(ye)));
            let amp = (mn.min(1.0 - mx) / mx.max(1e-4)).clamp(0.0, 1.0).sqrt();
            let wt = amp * peak;
            let y_sharp = ((yc + wt * (yn + ys + yw + ye)) / (1.0 + 4.0 * wt))
                .clamp(mn - cfg.overshoot, mx + cfg.overshoot);
            let dy = y_sharp - yc;

            let r = perceptual_lcd_curve(clamp01((cr + dy) * (1.0 + cfg.warm_d65 * 0.45)), cfg.shadow_lift, cfg.mid_contrast);
            let g = perceptual_lcd_curve(clamp01(cg + dy), cfg.shadow_lift, cfg.mid_contrast);
            let b = perceptual_lcd_curve(clamp01((cb + dy) * (1.0 - cfg.warm_d65 * 0.85)), cfg.shadow_lift, cfg.mid_contrast);

            out[i] = quantize_6bit_bayer(r, x, y);
            out[i + 1] = quantize_6bit_bayer(g, x, y);
            out[i + 2] = quantize_6bit_bayer(b, x, y);
        }
    }
    out
}

/// Minimal lossless 24-bit BMP writer (zero external crates)
fn write_bmp24(path: &Path, w: usize, h: usize, rgb: &[u8]) -> std::io::Result<()> {
    let row_bytes = w * 3;
    let pad = (4 - (row_bytes % 4)) % 4;
    let img_size = (row_bytes + pad) * h;
    let file_size = 54 + img_size;
    let mut out = Vec::with_capacity(file_size);

    out.extend_from_slice(b"BM");
    out.extend_from_slice(&(file_size as u32).to_le_bytes());
    out.extend_from_slice(&0u32.to_le_bytes());
    out.extend_from_slice(&54u32.to_le_bytes());
    out.extend_from_slice(&40u32.to_le_bytes());
    out.extend_from_slice(&(w as i32).to_le_bytes());
    out.extend_from_slice(&(h as i32).to_le_bytes());
    out.extend_from_slice(&1u16.to_le_bytes());
    out.extend_from_slice(&24u16.to_le_bytes());
    out.extend_from_slice(&0u32.to_le_bytes());
    out.extend_from_slice(&(img_size as u32).to_le_bytes());
    out.extend_from_slice(&2835u32.to_le_bytes());
    out.extend_from_slice(&2835u32.to_le_bytes());
    out.extend_from_slice(&0u32.to_le_bytes());
    out.extend_from_slice(&0u32.to_le_bytes());

    for y in (0..h).rev() {
        let base = y * w * 3;
        for x in 0..w {
            let i = base + x * 3;
            out.push(rgb[i + 2]); // B
            out.push(rgb[i + 1]); // G
            out.push(rgb[i]);     // R
        }
        for _ in 0..pad {
            out.push(0);
        }
    }
    fs::write(path, out)
}

/// Minimal 24-bit uncompressed BMP reader
fn read_bmp24(path: &Path) -> Result<(usize, usize, Vec<u8>), String> {
    let data = fs::read(path).map_err(|e| format!("read failed: {e}"))?;
    if data.len() < 54 || &data[0..2] != b"BM" {
        return Err("Not a valid BMP file".into());
    }
    let offset = u32::from_le_bytes([data[10], data[11], data[12], data[13]]) as usize;
    let w = i32::from_le_bytes([data[18], data[19], data[20], data[21]]);
    let h = i32::from_le_bytes([data[22], data[23], data[24], data[25]]);
    let bpp = u16::from_le_bytes([data[28], data[29]]);
    if w <= 0 || h == 0 || bpp != 24 {
        return Err(format!("Unsupported BMP ({w}x{h}, {bpp}bpp; expected 24bpp)"));
    }
    let width = w as usize;
    let height = h.unsigned_abs() as usize;
    let top_down = h < 0;
    let row_bytes = width * 3;
    let stride = (row_bytes + 3) & !3;
    if offset + stride * height > data.len() {
        return Err("Truncated BMP data".into());
    }
    let mut rgb = vec![0u8; width * height * 3];
    for row in 0..height {
        let src_row = offset + row * stride;
        let dst_y = if top_down { row } else { height - 1 - row };
        let dst_row = dst_y * width * 3;
        for x in 0..width {
            rgb[dst_row + x * 3] = data[src_row + x * 3 + 2];
            rgb[dst_row + x * 3 + 1] = data[src_row + x * 3 + 1];
            rgb[dst_row + x * 3 + 2] = data[src_row + x * 3];
        }
    }
    Ok((width, height, rgb))
}

fn count_unique_levels(rgb: &[u8]) -> usize {
    let mut seen = [false; 256];
    for &v in rgb {
        seen[v as usize] = true;
    }
    seen.iter().filter(|&&b| b).count()
}

fn run_selftest() -> Result<(), String> {
    let t0 = Instant::now();
    // 1) Pure black (0) stays 0 and pure white (255) stays 255 across all 16 Bayer cells
    for y in 0..4 {
        for x in 0..4 {
            if quantize_6bit_bayer(0.0, x, y) != 0 {
                return Err(format!("Black speckle at ({x},{y})"));
            }
            if quantize_6bit_bayer(1.0, x, y) != 255 {
                return Err(format!("White drop at ({x},{y})"));
            }
        }
    }
    // 2) Full 1280x720 synthetic frame must yield <= 64 unique levels per channel (strict 6-bit)
    let mut frame = vec![0.0f32; NATIVE_W * NATIVE_H * 3];
    for y in 0..NATIVE_H {
        for x in 0..NATIVE_W {
            let i = (y * NATIVE_W + x) * 3;
            let v = (x as f32) / ((NATIVE_W - 1) as f32);
            frame[i] = v;
            frame[i + 1] = (y as f32) / ((NATIVE_H - 1) as f32);
            frame[i + 2] = 0.5 * v;
        }
    }
    let cfg = Config::default();
    let out = process_6bit_720p(&frame, &cfg);
    let levels = count_unique_levels(&out);
    if levels > 64 {
        return Err(format!("Expected <= 64 levels (6-bit), got {levels}"));
    }
    // 3) Midpoint unbiased dither check: 0.5/63.0 across 4x4 block must produce exactly 8 zeros & 8 ones
    let mut ones = 0usize;
    for y in 0..4 {
        for x in 0..4 {
            if quantize_6bit_bayer(0.5 / 63.0, x, y) > 0 {
                ones += 1;
            }
        }
    }
    if ones != 8 {
        return Err(format!("Unbiased Bayer midpoint failed: {ones}/16"));
    }
    let ms = t0.elapsed().as_secs_f64() * 1000.0;
    println!("SELFTEST PASS: strict 6-bit ({levels}/64 levels), 0 black/white noise, 8/16 unbiased Bayer, 720p processed in {ms:.2} ms");
    Ok(())
}

fn push_bluetooth(file_path: &str, mac: &str) -> Result<(), String> {
    let exe_dir = env::current_exe()
        .ok()
        .and_then(|p| p.parent().map(|d| d.to_path_buf()))
        .unwrap_or_else(|| Path::new(".").to_path_buf());
    let script = exe_dir.join("bt_obex_push.py");
    let status = Command::new("python")
        .arg(&script)
        .arg(mac)
        .arg(file_path)
        .status()
        .map_err(|e| format!("Failed launching bt_obex_push.py: {e}"))?;
    if !status.success() {
        return Err(format!("Bluetooth push exited with {status}"));
    }
    Ok(())
}

fn main() {
    let args: Vec<String> = env::args().collect();
    if args.len() < 2 || args[1] == "--help" {
        println!("Craftsman 6-bit Display Engine (1-LCD Android Projector 1280x720, Pure Safe Rust)");
        println!("Usage:");
        println!("  craftsman_6bit --selftest");
        println!("  craftsman_6bit --process <in.bmp> <out.bmp> [--split] [--push [BT_MAC]]");
        println!("  craftsman_6bit --push-file <any_file> [BT_MAC]");
        return;
    }

    match args[1].as_str() {
        "--selftest" => {
            if let Err(e) = run_selftest() {
                eprintln!("SELFTEST FAIL: {e}");
                process::exit(1);
            }
        }
        "--push-file" => {
            if args.len() < 3 {
                eprintln!("Missing file path");
                process::exit(2);
            }
            let mac = args.get(3).map(String::as_str).unwrap_or(DEFAULT_BT_MAC);
            if let Err(e) = push_bluetooth(&args[2], mac) {
                eprintln!("PUSH FAIL: {e}");
                process::exit(1);
            }
        }
        "--process" => {
            if args.len() < 4 {
                eprintln!("Usage: craftsman_6bit --process <in.bmp> <out.bmp> [--split] [--push [MAC]]");
                process::exit(2);
            }
            let mut cfg = Config::default();
            let mut do_push = false;
            let mut mac = DEFAULT_BT_MAC;
            let mut i = 4;
            while i < args.len() {
                match args[i].as_str() {
                    "--split" => cfg.split_ab = true,
                    "--preset" => {
                        if i + 1 < args.len() {
                            let split = cfg.split_ab;
                            cfg = match args[i + 1].as_str() {
                                "razor" => Config::razor(),
                                "night" => Config::night(),
                                _ => Config::cinema(),
                            };
                            cfg.split_ab = split;
                            i += 1;
                        }
                    }
                    "--push" => {
                        do_push = true;
                        if i + 1 < args.len() && !args[i + 1].starts_with("--") {
                            mac = args[i + 1].as_str();
                            i += 1;
                        }
                    }
                    _ => {}
                }
                i += 1;
            }
            let t0 = Instant::now();
            let (sw, sh, src) = match read_bmp24(Path::new(&args[2])) {
                Ok(v) => v,
                Err(e) => { eprintln!("READ FAIL: {e}"); process::exit(1); }
            };
            let native = resample_to_native_720p(&src, sw, sh);
            let out = process_6bit_720p(&native, &cfg);
            if let Err(e) = write_bmp24(Path::new(&args[3]), NATIVE_W, NATIVE_H, &out) {
                eprintln!("WRITE FAIL: {e}");
                process::exit(1);
            }
            let levels = count_unique_levels(&out);
            let ms = t0.elapsed().as_secs_f64() * 1000.0;
            println!("OK: {sw}x{sh} -> {NATIVE_W}x{NATIVE_H} | {levels}/64 levels (strict 6-bit) | {ms:.2} ms -> {}", args[3]);
            if do_push {
                if let Err(e) = push_bluetooth(&args[3], mac) {
                    eprintln!("PUSH FAIL: {e}");
                    process::exit(1);
                }
            }
        }
        other => {
            eprintln!("Unknown command: {other}");
            process::exit(2);
        }
    }
}
