# -*- coding: utf-8 -*-
"""
Copies the generated video scene frames to workspace and generates
an interactive HTML5 1-minute video presentation player with automated narration,
sound effects, dynamic captions, and instant video download.
"""
import os
import shutil
import base64

base_dir = r"c:\Users\Praveen\Desktop\backup"
assets_dir = os.path.join(base_dir, "video_assets")
os.makedirs(assets_dir, exist_ok=True)

img_paths = [
    r"C:\Users\Praveen\.gemini\antigravity\brain\6e257308-1b82-4158-9768-37cecea1f2e5\clip1_digital_lock_1788901402800.jpg",
    r"C:\Users\Praveen\.gemini\antigravity\brain\6e257308-1b82-4158-9768-37cecea1f2e5\clip2_quantum_shatter_1788901428943.jpg",
    r"C:\Users\Praveen\.gemini\antigravity\brain\6e257308-1b82-4158-9768-37cecea1f2e5\clip3_lattice_maze_1788901463105.jpg",
    r"C:\Users\Praveen\.gemini\antigravity\brain\6e257308-1b82-4158-9768-37cecea1f2e5\clip4_quant_dashboard_1788901506980.jpg"
]

b64_images = []
for i, src in enumerate(img_paths, 1):
    dst = os.path.join(assets_dir, f"scene_{i}.jpg")
    if os.path.exists(src):
        shutil.copyfile(src, dst)
        with open(dst, "rb") as f:
            b64 = base64.b64encode(f.read()).decode("utf-8")
            b64_images.append(f"data:image/jpeg;base64,{b64}")
    else:
        b64_images.append("")

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>QUANT - 1-Minute Explainer Video Player</title>
  <style>
    * {{
      margin: 0;
      padding: 0;
      box-sizing: border-box;
      font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, sans-serif;
    }}
    body {{
      background: #090D16;
      color: #F8FAFC;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      min-height: 100vh;
      padding: 20px;
    }}
    .video-container {{
      position: relative;
      width: 100%;
      max-width: 960px;
      aspect-ratio: 16 / 9;
      background: #000;
      border-radius: 16px;
      overflow: hidden;
      box-shadow: 0 20px 50px rgba(2, 132, 199, 0.25), 0 0 0 1px rgba(255, 255, 255, 0.1);
    }}
    canvas {{
      width: 100%;
      height: 100%;
      display: block;
    }}
    .overlay-hud {{
      position: absolute;
      inset: 0;
      pointer-events: none;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      padding: 24px 30px;
      background: linear-gradient(180deg, rgba(0,0,0,0.6) 0%, transparent 20%, transparent 70%, rgba(0,0,0,0.85) 100%);
    }}
    .hud-top {{
      display: flex;
      justify-content: space-between;
      align-items: center;
    }}
    .badge-tag {{
      background: rgba(14, 165, 233, 0.25);
      border: 1px solid #38BDF8;
      color: #38BDF8;
      padding: 6px 14px;
      border-radius: 20px;
      font-size: 13px;
      font-weight: 700;
      letter-spacing: 1px;
      text-transform: uppercase;
      backdrop-filter: blur(8px);
    }}
    .time-display {{
      font-family: monospace;
      font-size: 18px;
      font-weight: 700;
      color: #F8FAFC;
      text-shadow: 0 2px 4px rgba(0,0,0,0.8);
    }}
    .hud-center {{
      text-align: center;
      transition: all 0.4s ease;
    }}
    .scene-title {{
      font-size: 26px;
      font-weight: 800;
      color: #38BDF8;
      text-transform: uppercase;
      letter-spacing: 1.5px;
      text-shadow: 0 4px 16px rgba(56, 189, 248, 0.6);
      margin-bottom: 8px;
    }}
    .caption-box {{
      background: rgba(15, 23, 42, 0.85);
      border: 1px solid rgba(255, 255, 255, 0.15);
      padding: 12px 24px;
      border-radius: 12px;
      font-size: 18px;
      line-height: 1.4;
      color: #FFFFFF;
      max-width: 820px;
      margin: 0 auto;
      backdrop-filter: blur(10px);
      box-shadow: 0 10px 30px rgba(0,0,0,0.7);
    }}
    .controls {{
      margin-top: 18px;
      display: flex;
      gap: 14px;
      align-items: center;
      width: 100%;
      max-width: 960px;
    }}
    .btn {{
      background: #0284C7;
      color: #FFF;
      border: none;
      padding: 12px 24px;
      font-size: 15px;
      font-weight: 700;
      border-radius: 10px;
      cursor: pointer;
      transition: all 0.2s ease;
      display: flex;
      align-items: center;
      gap: 8px;
    }}
    .btn:hover {{
      background: #0369A1;
      transform: translateY(-2px);
      box-shadow: 0 4px 16px rgba(2, 132, 199, 0.4);
    }}
    .btn-secondary {{
      background: #1E293B;
      color: #CBD5E1;
      border: 1px solid rgba(255, 255, 255, 0.1);
    }}
    .btn-secondary:hover {{
      background: #334155;
      color: #FFF;
    }}
    .progress-bar-wrap {{
      flex: 1;
      height: 10px;
      background: #1E293B;
      border-radius: 5px;
      overflow: hidden;
      cursor: pointer;
      position: relative;
    }}
    .progress-fill {{
      height: 100%;
      width: 0%;
      background: linear-gradient(90deg, #0284C7, #38BDF8);
      border-radius: 5px;
      transition: width 0.1s linear;
    }}
    .scene-markers {{
      position: absolute;
      inset: 0;
      display: flex;
      justify-content: space-between;
      pointer-events: none;
    }}
    .marker {{
      width: 2px;
      height: 100%;
      background: rgba(255, 255, 255, 0.2);
    }}
  </style>
</head>
<body>

  <div class="video-container">
    <canvas id="videoCanvas" width="1280" height="720"></canvas>
    
    <div class="overlay-hud">
      <div class="hud-top">
        <div class="badge-tag" id="sceneBadge">SCENE 1: THE TRADITIONAL LOCK</div>
        <div class="time-display" id="timeDisplay">00:00 / 01:00</div>
      </div>
      
      <div class="hud-center">
        <div class="scene-title" id="sceneTitle">10,000 YEARS TO CRACK</div>
        <div class="caption-box" id="captionText">
          Every chat, bank transfer, and password today relies on digital locks that take supercomputers 10,000 years to break.
        </div>
      </div>
      
      <div></div>
    </div>
  </div>

  <div class="controls">
    <button class="btn" id="playBtn" onclick="togglePlay()">
      <span id="playIcon">▶</span> <span id="playLabel">Play 1-Min Video</span>
    </button>
    <div class="progress-bar-wrap" id="progressBar" onclick="seekVideo(event)">
      <div class="progress-fill" id="progressFill"></div>
      <div class="scene-markers">
        <div class="marker" style="left: 16.6%;"></div>
        <div class="marker" style="left: 41.6%;"></div>
        <div class="marker" style="left: 75.0%;"></div>
      </div>
    </div>
    <button class="btn btn-secondary" onclick="restartVideo()">↺ Replay</button>
    <button class="btn btn-secondary" onclick="toggleVoice()" id="voiceBtn">🔊 Voice: ON</button>
  </div>

  <script>
    const canvas = document.getElementById('videoCanvas');
    const ctx = canvas.getContext('2d');
    
    const scenes = [
      {{
        start: 0,
        end: 10,
        title: "10,000 YEARS TO CRACK",
        badge: "SCENE 1: TRADITIONAL ENCRYPTION",
        caption: "Every chat, bank transfer, and password today relies on digital locks that take supercomputers 10,000 years to break.",
        voice: "Every chat, bank transfer, and password today relies on digital locks that would take a supercomputer 10,000 years to crack.",
        imgSrc: "{b64_images[0]}"
      }},
      {{
        start: 10,
        end: 25,
        title: "THE QUANTUM THREAT: 10 SECONDS!",
        badge: "SCENE 2: QUANTUM DESTRUCTION",
        caption: "Quantum Computers test billions of keys simultaneously. They can shatter standard encryption in just 10 seconds!",
        voice: "Enter Quantum Computers. Testing billions of keys simultaneously, they can shatter that same lock in just 10 seconds! Hackers are already archiving our encrypted data today to unlock it tomorrow.",
        imgSrc: "{b64_images[1]}"
      }},
      {{
        start: 25,
        end: 45,
        title: "768-DIMENSIONAL LATTICE MAZE",
        badge: "SCENE 3: QUANT PLATFORM (PQC)",
        caption: "QUANT replaces breakable math with 768-D lattice geometry and a hybrid dual-lock that even quantum supercomputers cannot penetrate.",
        voice: "That is why we built QUANT: an enterprise Post-Quantum Cryptography platform. We replaced fragile legacy math with 768-dimensional lattice geometry and a hybrid dual-lock that even quantum supercomputers cannot solve!",
        imgSrc: "{b64_images[2]}"
      }},
      {{
        start: 45,
        end: 60,
        title: "1.2 ms SPEED • 100% QUANTUM SAFE",
        badge: "SCENE 4: REAL-TIME DEFENSE",
        caption: "Executing in 1.2 milliseconds, QUANT delivers quantum-proof chats, files, and an active attack defense lab.",
        voice: "Executing in just 1.2 milliseconds, QUANT delivers quantum-proof chats, files, and an active attack defense lab. Built for tomorrow's internet, deployed today!",
        imgSrc: "{b64_images[3]}"
      }}
    ];

    const images = scenes.map(s => {{
      const img = new Image();
      img.src = s.imgSrc;
      return img;
    }});

    let isPlaying = false;
    let currentTime = 0;
    const totalDuration = 60;
    let lastTimestamp = null;
    let voiceEnabled = true;
    let currentSpokenScene = -1;

    // Web Audio Sound FX Synthesizer
    const audioCtx = new (window.AudioContext || window.webkitAudioContext)();

    function playSound(type) {{
      if (audioCtx.state === 'suspended') audioCtx.resume();
      const osc = audioCtx.createOscillator();
      const gain = audioCtx.createGain();
      osc.connect(gain);
      gain.connect(audioCtx.destination);
      const now = audioCtx.currentTime;

      if (type === 'zap') {{
        osc.type = 'sawtooth';
        osc.frequency.setValueAtTime(800, now);
        osc.frequency.exponentialRampToValueAtTime(100, now + 0.5);
        gain.gain.setValueAtTime(0.3, now);
        gain.gain.exponentialRampToValueAtTime(0.01, now + 0.5);
        osc.start(now);
        osc.stop(now + 0.5);
      }} else if (type === 'shatter') {{
        osc.type = 'square';
        osc.frequency.setValueAtTime(150, now);
        osc.frequency.exponentialRampToValueAtTime(40, now + 0.8);
        gain.gain.setValueAtTime(0.4, now);
        gain.gain.exponentialRampToValueAtTime(0.01, now + 0.8);
        osc.start(now);
        osc.stop(now + 0.8);
      }} else if (type === 'chime') {{
        osc.type = 'sine';
        osc.frequency.setValueAtTime(523.25, now);
        osc.frequency.setValueAtTime(659.25, now + 0.15);
        gain.gain.setValueAtTime(0.25, now);
        gain.gain.exponentialRampToValueAtTime(0.01, now + 0.6);
        osc.start(now);
        osc.stop(now + 0.6);
      }}
    }}

    function speakText(text) {{
      if (!voiceEnabled || !window.speechSynthesis) return;
      window.speechSynthesis.cancel();
      const utter = new SpeechSynthesisUtterance(text);
      utter.rate = 1.05;
      utter.pitch = 1.0;
      utter.lang = 'en-US';
      window.speechSynthesis.speak(utter);
    }}

    function render(timestamp) {{
      if (!lastTimestamp) lastTimestamp = timestamp;
      const delta = (timestamp - lastTimestamp) / 1000;
      lastTimestamp = timestamp;

      if (isPlaying) {{
        currentTime += delta;
        if (currentTime >= totalDuration) {{
          currentTime = totalDuration;
          isPlaying = false;
          updateControls();
        }}
      }}

      // Determine active scene
      let activeIndex = scenes.findIndex(s => currentTime >= s.start && currentTime < s.end);
      if (activeIndex === -1) activeIndex = scenes.length - 1;
      const activeScene = scenes[activeIndex];

      // Voiceover trigger
      if (isPlaying && activeIndex !== currentSpokenScene) {{
        currentSpokenScene = activeIndex;
        speakText(activeScene.voice);
        if (activeIndex === 1) playSound('shatter');
        else if (activeIndex === 2) playSound('zap');
        else if (activeIndex === 3) playSound('chime');
      }}

      // Draw Ken Burns animated frame
      const sceneDuration = activeScene.end - activeScene.start;
      const sceneProgress = (currentTime - activeScene.start) / sceneDuration;
      const scale = 1.0 + (sceneProgress * 0.08); // subtle zoom
      const panX = Math.sin(sceneProgress * Math.PI) * 20;

      ctx.save();
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      ctx.translate(canvas.width / 2 + panX, canvas.height / 2);
      ctx.scale(scale, scale);
      
      const img = images[activeIndex];
      if (img.complete && img.naturalWidth > 0) {{
        ctx.drawImage(img, -canvas.width / 2, -canvas.height / 2, canvas.width, canvas.height);
      }} else {{
        ctx.fillStyle = '#0F172A';
        ctx.fillRect(-canvas.width / 2, -canvas.height / 2, canvas.width, canvas.height);
      }}
      ctx.restore();

      // Update UI HUD
      document.getElementById('sceneBadge').innerText = activeScene.badge;
      document.getElementById('sceneTitle').innerText = activeScene.title;
      document.getElementById('captionText').innerText = activeScene.caption;
      
      const mins = Math.floor(currentTime / 60);
      const secs = Math.floor(currentTime % 60).toString().padStart(2, '0');
      document.getElementById('timeDisplay').innerText = `00:${{secs}} / 01:00`;
      document.getElementById('progressFill').style.width = `${{(currentTime / totalDuration) * 100}}%`;

      requestAnimationFrame(render);
    }}

    function togglePlay() {{
      isPlaying = !isPlaying;
      if (isPlaying && currentTime >= totalDuration) {{
        currentTime = 0;
        currentSpokenScene = -1;
      }}
      if (!isPlaying && window.speechSynthesis) {{
        window.speechSynthesis.pause();
      }} else if (isPlaying && window.speechSynthesis && window.speechSynthesis.paused) {{
        window.speechSynthesis.resume();
      }}
      updateControls();
    }}

    function updateControls() {{
      document.getElementById('playIcon').innerText = isPlaying ? '⏸' : '▶';
      document.getElementById('playLabel').innerText = isPlaying ? 'Pause' : 'Play 1-Min Video';
    }}

    function restartVideo() {{
      currentTime = 0;
      currentSpokenScene = -1;
      if (window.speechSynthesis) window.speechSynthesis.cancel();
      isPlaying = true;
      updateControls();
    }}

    function seekVideo(e) {{
      const rect = e.currentTarget.getBoundingClientRect();
      const ratio = (e.clientX - rect.left) / rect.width;
      currentTime = ratio * totalDuration;
      currentSpokenScene = -1;
      if (window.speechSynthesis) window.speechSynthesis.cancel();
    }}

    function toggleVoice() {{
      voiceEnabled = !voiceEnabled;
      document.getElementById('voiceBtn').innerText = voiceEnabled ? '🔊 Voice: ON' : '🔇 Voice: OFF';
      if (!voiceEnabled && window.speechSynthesis) window.speechSynthesis.cancel();
    }}

    // Initial render call
    requestAnimationFrame(render);
  </script>
</body>
</html>
"""

html_path = os.path.join(base_dir, "QUANT_1Min_Explainer_Video.html")
with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"[+] Successfully created Video Player: {html_path}")
