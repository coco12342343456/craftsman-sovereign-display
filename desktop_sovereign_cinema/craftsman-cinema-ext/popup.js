const VP = [
  ["far34","🔭 ไกล 3-4 ม."],
  ["ceil1m","🛏️ เพดาน 1 ม."],
  ["cinema","🎬 Cinema"],
  ["warm","☀️ Warm"],
  ["night","🌙 Night"],
  ["native","Pure Native"]
];
const AP = [["velvet","VELVET"],["crystal","CRYSTAL"],["wide3d","3D WIDE"],["bass","BASS+"],["off","OFF"]];

function sendTab(msg, cb) {
  chrome.tabs.query({ active: true, currentWindow: true }, (tabs) => {
    if (!tabs || !tabs[0]) return;
    chrome.tabs.sendMessage(tabs[0].id, msg, (resp) => {
      if (chrome.runtime.lastError || !resp) {
        document.getElementById("tel").textContent = "เปิดแท็บ YouTube หรือ Netflix ก่อนครับ";
        return;
      }
      cb(resp);
    });
  });
}

function draw(state) {
  const { cfg, telemetry, isNetflix } = state;
  document.getElementById("tel").textContent = telemetry || "Ready";
  document.getElementById("strict6").checked = !!cfg.lockHd;

  const vRow = document.getElementById("vRow");
  vRow.replaceChildren();
  VP.forEach(([k, lbl]) => {
    const b = document.createElement("button");
    b.textContent = lbl;
    if (cfg.videoPreset === k) b.className = "on";
    b.onclick = () => sendTab({ type: "SET_STATE", patch: { videoPreset: k } }, draw);
    vRow.appendChild(b);
  });

  const aRow = document.getElementById("aRow");
  aRow.replaceChildren();
  if (isNetflix) {
    const s = document.createElement("span");
    s.style.fontSize = "11.5px";
    s.style.color = "#94a3b8";
    s.textContent = "Netflix DRM Audio: Native";
    aRow.appendChild(s);
  } else {
    AP.forEach(([k, lbl]) => {
      const b = document.createElement("button");
      b.textContent = lbl;
      if (cfg.audioPreset === k) b.className = "aon";
      b.onclick = () => sendTab({ type: "SET_STATE", patch: { audioPreset: k } }, draw);
      aRow.appendChild(b);
    });
  }
}

document.getElementById("strict6").onchange = (e) => {
  sendTab({ type: "SET_STATE", patch: { lockHd: !!e.target.checked } }, draw);
};

sendTab({ type: "GET_STATE" }, draw);
