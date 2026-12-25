// ============================================================================
// Craftsman Sovereign Cinema Shell (Pure Safe Rust + System WebView2)
// Mashup of jk's originals:
//   - lean-browser-shell (zero Chrome bloat, zero telemetry)
//   - bitty-codebook-64b + projector 6-bit Perceptual Video Compositor
//   - craftsman-player / craftsman-ext 6-Byte Audio DSP (VELVET/CRYSTAL/3D WIDE/BASS+)
//   - CraftsmanEyeDimmer Night Mode
// License: MIT | Shield: [SHIELD:JK-32/6-MIT-AS-IS]
// ============================================================================
#![forbid(unsafe_code)]
#![cfg_attr(not(debug_assertions), windows_subsystem = "windows")]

use std::env;
use std::path::PathBuf;

use tao::event::{Event, KeyEvent, WindowEvent};
use tao::event_loop::{ControlFlow, EventLoop};
use tao::keyboard::KeyCode;
use tao::window::{Fullscreen, WindowBuilder};
use wry::{WebContext, WebViewBuilder};

const HOME_HTML: &str = include_str!("../home.html");
const CRAFTSMAN_CORE_JS: &str = include_str!("../../craftsman-cinema-ext/craftsman_cinema_core.js");

// Only activate the YouTube/Netflix cinema hooks on YouTube & Netflix origins
const AUTO_INIT_WRAPPER: &str = r#"
(function() {
  const h = (location && location.hostname) ? location.hostname : "";
  if (h.includes("youtube.com") || h.includes("netflix.com")) {
    const start = () => {
      try { __CRAFTSMAN_BODY__ } catch (_) {}
    };
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", start, { once: true });
    } else {
      start();
    }
  }
})();
"#;

fn resolve_profile_dir() -> PathBuf {
    let base = env::var_os("LOCALAPPDATA")
        .map(PathBuf::from)
        .unwrap_or_else(env::temp_dir);
    base.join("CraftsmanSovereignCinema").join("WebView2Profile")
}

fn main() -> wry::Result<()> {
    let target_url = env::args().nth(1).and_then(|arg| match arg.to_lowercase().as_str() {
        "youtube" | "yt" => Some("https://www.youtube.com".to_string()),
        "netflix" | "nf" => Some("https://www.netflix.com".to_string()),
        "music" | "ytmusic" => Some("https://music.youtube.com".to_string()),
        s if s.starts_with("https://") || s.starts_with("http://") => Some(arg),
        _ => None,
    });

    let init_script = AUTO_INIT_WRAPPER.replace("__CRAFTSMAN_BODY__", CRAFTSMAN_CORE_JS);

    let event_loop = EventLoop::new();
    let window = WindowBuilder::new()
        .with_title("Craftsman Sovereign Cinema — 6-bit Video + 6-Byte Audio (F11 Fullscreen)")
        .with_inner_size(tao::dpi::LogicalSize::new(1280.0, 720.0))
        .build(&event_loop)
        .expect("Failed to create window");

    let profile_dir = resolve_profile_dir();
    let _ = std::fs::create_dir_all(&profile_dir);
    let mut web_context = WebContext::new(Some(profile_dir));

    let builder = WebViewBuilder::with_web_context(&mut web_context)
        .with_devtools(false)
        .with_initialization_script(&init_script);

    let _webview = match target_url {
        Some(url) => builder.with_url(&url).build(&window)?,
        None => builder.with_html(HOME_HTML).build(&window)?,
    };

    let mut is_fullscreen = false;
    event_loop.run(move |event, _, control_flow| {
        *control_flow = ControlFlow::Wait;
        match event {
            Event::WindowEvent {
                event: WindowEvent::CloseRequested,
                ..
            } => {
                *control_flow = ControlFlow::Exit;
            }
            Event::WindowEvent {
                event:
                    WindowEvent::KeyboardInput {
                        event:
                            KeyEvent {
                                physical_key: KeyCode::F11,
                                state: tao::event::ElementState::Pressed,
                                repeat: false,
                                ..
                            },
                        ..
                    },
                ..
            } => {
                is_fullscreen = !is_fullscreen;
                if is_fullscreen {
                    window.set_fullscreen(Some(Fullscreen::Borderless(None)));
                } else {
                    window.set_fullscreen(None);
                }
            }
            _ => {}
        }
    });
}
