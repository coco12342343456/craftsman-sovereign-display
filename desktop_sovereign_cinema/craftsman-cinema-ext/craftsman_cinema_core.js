// ============================================================================
// Craftsman Sovereign Cinema & Marathon Core v2.3 — Universal Multi-System Edition
// Works on ALL systems (Windows Rust Shell, Chrome/Edge/Kiwi Android/Mac/Linux):
//   - Zero-Copy Hardware-Composited Video Presets (0 Skia readback, 0 banding!)
//   - Cinema Machine #1 Presets: Cinema Punch / D65 Warm / Night Dimmer / Native
//   - Marathon Machine #2 Presets: Far 3-4m Elder-Clear Vibrant / Ceiling 1m Dim / 12h Cool Cap
//   - Auto-Lock YouTube HD (or Cool 720p/1080p cap for 8-12h thermal endurance!)
//   - jk's exact 6-Byte Audio DSP (VELVET / CRYSTAL / 3D WIDE / BASS+) on YouTube/YT Music
// 100% Trusted-Types CSP Safe (0 innerHTML) | MIT [SHIELD:JK-32/6-MIT-AS-IS]
// ============================================================================
(() => {
  if (window.__CRAFTSMAN_CINEMA_LOADED__) return;
  window.__CRAFTSMAN_CINEMA_LOADED__ = true;

  const HOST = location.hostname || "";
  const IS_NETFLIX = HOST.includes("netflix.com");
  const IS_YOUTUBE = HOST.includes("youtube.com");
  const STORAGE_KEY = "craftsman_sovereign_cinema_v22";

  // Pure hardware-composited zero-copy CSS filters (ZERO Skia readback, ZERO banding, ZERO ringing!)
  const VIDEO_PRESETS = {
    far34:  { css: "brightness(1.07) contrast(1.09) saturate(1.22) sepia(0.06)", label: "🔭 ไกล 3-4 ม. (สีแจ่มสบายตา)" },
    ceil1m: { css: "brightness(0.76) contrast(1.03) saturate(1.10) sepia(0.14)", label: "🛏️ เพดาน 1 ม. (หรี่ไม่แสบตา)" },
    cinema: { css: "contrast(1.04) saturate(1.04)", label: "🎬 Cinema Punch (Zero-Copy)" },
    warm:   { css: "contrast(1.03) saturate(1.02) sepia(0.05)", label: "☀️ D65 Warm LED Fix" },
    night:  { css: "brightness(0.84) contrast(1.05) sepia(0.08)", label: "🌙 Night EyeDimmer" },
    native: { css: "none", label: "Pure Native (1:1 Zero-Copy)" }
  };

  // Exact 6-Byte Audio Control Packets from jk's craftsman-player/src/dsp.rs
  const AUDIO_PRESETS = {
    velvet:  [1, 185, 78,  95,  120, 145],
    crystal: [2, 120, 188, 215, 135, 45],
    wide3d:  [3, 150, 140, 175, 250, 70],
    bass:    [4, 240, 115, 135, 110, 130],
    off:     [0, 128, 128, 128, 85,  0]
  };

  let cfg = { videoPreset: "cinema", audioPreset: "velvet", lockHd: true, cool12h: false };
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (raw) cfg = Object.assign(cfg, JSON.parse(raw));
  } catch (_) {}

  function saveCfg() {
    try { localStorage.setItem(STORAGE_KEY, JSON.stringify(cfg)); } catch (_) {}
    if (typeof chrome !== "undefined" && chrome.storage && chrome.storage.local) {
      try { chrome.storage.local.set({ [STORAGE_KEY]: cfg }); } catch (_) {}
    }
  }

  // --------------------------------------------------------------------------
  // 1) PURE ZERO-COPY VIDEO LAYER + YOUTUBE HD1080+ AUTO-LOCK
  // --------------------------------------------------------------------------
  function applyVideoFilter() {
    const p = VIDEO_PRESETS[cfg.videoPreset] || VIDEO_PRESETS.cinema;
    const videos = document.querySelectorAll("video");
    for (let i = 0; i < videos.length; i++) {
      if (videos[i].style.filter !== p.css) {
        videos[i].style.filter = p.css;
      }
    }
  }

  let lastYtVideoId = "";
  function requestYoutubeHighBitrate() {
    if (!IS_YOUTUBE || !cfg.lockHd) return;
    try {
      const mp = document.getElementById("movie_player");
      if (!mp || typeof mp.getAvailableQualityLevels !== "function") return;
      const vidId = (typeof mp.getVideoData === "function" && mp.getVideoData()) ? mp.getVideoData().video_id : "";
      if (!vidId || vidId === lastYtVideoId) return;
      const levels = mp.getAvailableQualityLevels() || [];
      if (!levels.length) return;
      // Cool 12h Mode locks 720p/1080p (zero 4K heat waste on 720p projector!); Normal HD picks up to 4K
      const pref = cfg.cool12h ? ["hd720", "hd1080"] : ["hd2160", "hd1440", "hd1080", "hd720"];
      const pick = pref.find(q => levels.includes(q));
      if (pick && typeof mp.setPlaybackQualityRange === "function") {
        mp.setPlaybackQualityRange(pick, pick);
        lastYtVideoId = vidId;
      }
    } catch (_) {}
  }

  // --------------------------------------------------------------------------
  // 2) JK'S 6-BYTE AUDIO DSP (Auto-On YouTube & YT Music; DRM-safe on Netflix)
  // --------------------------------------------------------------------------
  let actx = null, hookedAudioVid = null;
  let lowShelf = null, midPeak = null, highShelf = null;
  let gLL = null, gLR = null, gRL = null, gRR = null, limiter = null;

  function ensureAudioGraph(video) {
    if (IS_NETFLIX || !video) return false;
    if (hookedAudioVid === video && actx) {
      if (actx.state === "suspended") actx.resume().catch(() => {});
      return true;
    }
    if (video.__craftsmanAudioHooked) return false;
    try {
      const Ctx = window.AudioContext || window.webkitAudioContext;
      if (!Ctx) return false;
      actx = new Ctx();
      const src = actx.createMediaElementSource(video);
      video.__craftsmanAudioHooked = true;
      hookedAudioVid = video;

      lowShelf = actx.createBiquadFilter(); lowShelf.type = "lowshelf"; lowShelf.frequency.value = 110;
      midPeak = actx.createBiquadFilter(); midPeak.type = "peaking"; midPeak.frequency.value = 2600; midPeak.Q.value = 1.1;
      highShelf = actx.createBiquadFilter(); highShelf.type = "highshelf"; highShelf.frequency.value = 8500;

      const splitter = actx.createChannelSplitter(2);
      const merger = actx.createChannelMerger(2);
      gLL = actx.createGain(); gLR = actx.createGain();
      gRL = actx.createGain(); gRR = actx.createGain();

      limiter = actx.createDynamicsCompressor();
      limiter.knee.value = 18; limiter.attack.value = 0.003; limiter.release.value = 0.15;

      src.connect(lowShelf);
      lowShelf.connect(midPeak);
      midPeak.connect(highShelf);
      highShelf.connect(splitter);
      splitter.connect(gLL, 0); gLL.connect(merger, 0, 0);
      splitter.connect(gLR, 1); gLR.connect(merger, 0, 0);
      splitter.connect(gRL, 0); gRL.connect(merger, 0, 1);
      splitter.connect(gRR, 1); gRR.connect(merger, 0, 1);
      merger.connect(limiter);
      limiter.connect(actx.destination);

      applyAudioPreset();
      return true;
    } catch (_) {
      return false;
    }
  }

  function applyAudioPreset() {
    if (IS_NETFLIX || !actx || !lowShelf) return;
    if (actx.state === "suspended") actx.resume().catch(() => {});
    const p = AUDIO_PRESETS[cfg.audioPreset] || AUDIO_PRESETS.velvet;
    const bypass = p[0] === 0;
    const bassDb   = bypass ? 0 : ((p[1] - 128) / 128) * 18;
    const midDb    = bypass ? 0 : ((p[2] - 128) / 128) * 18;
    const trebleDb = bypass ? 0 : ((p[3] - 128) / 128) * 18;
    const w        = bypass ? 0 : ((p[4] - 85) / 170) * 0.85;
    const limAmt   = bypass ? 0 : (p[5] / 255);
    const now = actx.currentTime;

    lowShelf.gain.setTargetAtTime(bassDb, now, 0.02);
    midPeak.gain.setTargetAtTime(midDb, now, 0.02);
    highShelf.gain.setTargetAtTime(trebleDb, now, 0.02);
    gLL.gain.setTargetAtTime(1.0 + w, now, 0.02);
    gRR.gain.setTargetAtTime(1.0 + w, now, 0.02);
    gLR.gain.setTargetAtTime(-w, now, 0.02);
    gRL.gain.setTargetAtTime(-w, now, 0.02);
    limiter.threshold.setTargetAtTime(bypass ? 0 : (-2 - limAmt * 16), now, 0.02);
    limiter.ratio.setTargetAtTime(bypass ? 1 : (2 + limAmt * 10), now, 0.02);
  }

  function hookPlayingMedia() {
    applyVideoFilter();
    requestYoutubeHighBitrate();
    if (IS_YOUTUBE && cfg.audioPreset !== "off") {
      const vids = document.querySelectorAll("video");
      for (let i = 0; i < vids.length; i++) {
        if (!vids[i].paused && vids[i].readyState >= 2) {
          ensureAudioGraph(vids[i]);
          break;
        }
      }
    }
  }

  // --------------------------------------------------------------------------
  // 3) SILENT FLOATING HUD (Zero popup on open; Alt+Shift+C to inspect/tune)
  // --------------------------------------------------------------------------
  let hudEl = null, toastEl = null, toastTimer = null;

  function showToast(msg) {
    if (!toastEl) {
      toastEl = document.createElement("div");
      toastEl.style.cssText =
        "position:fixed;top:16px;right:18px;z-index:2147483647;background:rgba(6,78,59,0.94);" +
        "color:#ecfdf5;border:1px solid #10b981;padding:8px 14px;border-radius:8px;" +
        "font:700 13px system-ui,sans-serif;pointer-events:none;transition:opacity 0.25s;opacity:0;";
      (document.documentElement || document.body).appendChild(toastEl);
    }
    toastEl.textContent = "Craftsman: " + msg;
    toastEl.style.opacity = "1";
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => { if (toastEl) toastEl.style.opacity = "0"; }, 2000);
  }

  function getStreamTelemetry() {
    const v = Array.from(document.querySelectorAll("video")).find(m => m.videoWidth > 0);
    if (!v) return "ZERO-COPY READY";
    const q = v.getVideoPlaybackQuality ? v.getVideoPlaybackQuality() : null;
    const drop = q ? ` | drop ${q.droppedVideoFrames}/${q.totalVideoFrames}` : "";
    return `${v.videoWidth}x${v.videoHeight} Zero-Copy${drop}`;
  }

  function makeEl(tag, css, text) {
    const el = document.createElement(tag);
    if (css) el.style.cssText = css;
    if (text !== undefined) el.textContent = text;
    return el;
  }

  function renderHud() {
    if (!hudEl) {
      hudEl = makeEl("div",
        "position:fixed;bottom:18px;right:18px;z-index:2147483647;background:rgba(10,15,26,0.95);" +
        "color:#e2e8f0;border:1px solid #38bdf8;border-radius:12px;padding:12px 14px;width:310px;" +
        "font:13px system-ui,sans-serif;box-shadow:0 10px 30px rgba(0,0,0,0.65);display:none;"
      );
      hudEl.id = "craftsman-cinema-hud";
      (document.documentElement || document.body).appendChild(hudEl);
    }
    while (hudEl.firstChild) hudEl.removeChild(hudEl.firstChild);

    const head = makeEl("div", "display:flex;justify-content:space-between;align-items:center;margin-bottom:8px");
    head.appendChild(makeEl("b", "color:#38bdf8", "Craftsman Universal v2.3 (Zero-Copy)"));
    const closeBtn = makeEl("button", "background:none;border:none;color:#94a3b8;cursor:pointer;font-size:15px", "X");
    closeBtn.onclick = () => { hudEl.style.display = "none"; };
    head.appendChild(closeBtn);
    hudEl.appendChild(head);

    hudEl.appendChild(makeEl("div", "font:11.5px monospace;color:#4ade80;margin-bottom:8px", getStreamTelemetry()));
    hudEl.appendChild(makeEl("div", "margin-bottom:5px;color:#94a3b8;font-size:11.5px", "VIDEO (DirectComposition Zero-Copy):"));

    const vRow = makeEl("div", "display:flex;flex-wrap:wrap;gap:5px;margin-bottom:8px");
    Object.keys(VIDEO_PRESETS).forEach(k => {
      const on = cfg.videoPreset === k;
      const b = makeEl("button",
        `padding:5px 8px;border-radius:6px;border:1px solid ${on?"#4ade80":"#334155"};background:${on?"#15803d":"#1e293b"};color:#fff;font-size:12px;cursor:pointer`,
        VIDEO_PRESETS[k].label
      );
      b.onclick = () => { cfg.videoPreset = k; saveCfg(); applyVideoFilter(); renderHud(); };
      vRow.appendChild(b);
    });
    hudEl.appendChild(vRow);

    if (IS_YOUTUBE) {
      const hdLbl = makeEl("label", "display:flex;align-items:center;gap:6px;font-size:12px;margin-bottom:8px;cursor:pointer;color:#7dd3fc");
      const hdChk = document.createElement("input");
      hdChk.type = "checkbox"; hdChk.checked = !!cfg.lockHd;
      hdChk.onchange = () => { cfg.lockHd = !!hdChk.checked; lastYtVideoId = ""; saveCfg(); requestYoutubeHighBitrate(); renderHud(); };
      hdLbl.appendChild(hdChk);
      hdLbl.appendChild(document.createTextNode("Auto-Lock YouTube HD (กันภาพแตก 480p)"));
      hudEl.appendChild(hdLbl);

      const coolLbl = makeEl("label", "display:flex;align-items:center;gap:6px;font-size:12px;margin-bottom:8px;cursor:pointer;color:#86efac");
      const coolChk = document.createElement("input");
      coolChk.type = "checkbox"; coolChk.checked = !!cfg.cool12h;
      coolChk.onchange = () => { cfg.cool12h = !!coolChk.checked; lastYtVideoId = ""; saveCfg(); requestYoutubeHighBitrate(); renderHud(); };
      coolLbl.appendChild(coolChk);
      coolLbl.appendChild(document.createTextNode("🛡️ โหมดอึด 12 ชม. (ล็อก 720p/1080p เย็นเจี๊ยบ)"));
      hudEl.appendChild(coolLbl);
    }

    hudEl.appendChild(makeEl("div", "margin-bottom:5px;color:#94a3b8;font-size:11.5px", "AUDIO (jk 6-Byte DSP):"));
    const aRow = makeEl("div", "display:flex;flex-wrap:wrap;gap:5px");
    if (IS_NETFLIX) {
      aRow.appendChild(makeEl("span", "color:#94a3b8;font-size:11.5px", "Netflix DRM Audio: Native Passthrough"));
    } else {
      Object.keys(AUDIO_PRESETS).forEach(k => {
        const on = cfg.audioPreset === k;
        const b = makeEl("button",
          `padding:4px 7px;border-radius:6px;border:1px solid ${on?"#38bdf8":"#334155"};background:${on?"#0369a1":"#1e293b"};color:#fff;font-size:11.5px;cursor:pointer`,
          k.toUpperCase()
        );
        b.onclick = () => { cfg.audioPreset = k; saveCfg(); hookPlayingMedia(); applyAudioPreset(); renderHud(); };
        aRow.appendChild(b);
      });
    }
    hudEl.appendChild(aRow);
    hudEl.appendChild(makeEl("div", "margin-top:8px;color:#64748b;font-size:11px", "Alt+Shift+C (HUD) | Alt+Shift+V (Video) | F11 (Fullscreen)"));
  }

  function toggleHud() {
    renderHud();
    hudEl.style.display = (hudEl.style.display === "none") ? "block" : "none";
  }

  window.addEventListener("keydown", (e) => {
    if (e.altKey && e.shiftKey && (e.key === "C" || e.key === "c")) {
      e.preventDefault(); toggleHud();
    } else if (e.altKey && e.shiftKey && (e.key === "V" || e.key === "v")) {
      e.preventDefault();
      const order = ["far34", "ceil1m", "cinema", "warm", "night", "native"];
      cfg.videoPreset = order[(order.indexOf(cfg.videoPreset) + 1) % order.length];
      saveCfg(); applyVideoFilter();
      showToast(VIDEO_PRESETS[cfg.videoPreset].label);
      if (hudEl && hudEl.style.display !== "none") renderHud();
    }
  });

  if (typeof chrome !== "undefined" && chrome.runtime && chrome.runtime.onMessage) {
    chrome.runtime.onMessage.addListener((msg, _sender, sendResponse) => {
      if (msg && msg.type === "GET_STATE") {
        sendResponse({ cfg, telemetry: getStreamTelemetry(), isNetflix: IS_NETFLIX });
      } else if (msg && msg.type === "SET_STATE") {
        cfg = Object.assign(cfg, msg.patch || {});
        saveCfg(); hookPlayingMedia(); applyAudioPreset();
        sendResponse({ ok: true, cfg, telemetry: getStreamTelemetry() });
      }
    });
  }

  document.addEventListener("play", (ev) => {
    applyVideoFilter();
    requestYoutubeHighBitrate();
    if (ev.target && ev.target.tagName === "VIDEO" && IS_YOUTUBE && cfg.audioPreset !== "off") {
      ensureAudioGraph(ev.target);
    }
  }, true);

  setInterval(hookPlayingMedia, 2000);
  applyVideoFilter();
})();
