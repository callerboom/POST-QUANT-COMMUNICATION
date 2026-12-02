# -*- coding: utf-8 -*-
"""
QUANT 60-Second Video Generator
Generates a standalone .mp4 video file with:
1. Native Windows TTS Voiceover audio
2. 5 Cinematic animated scenes with smooth camera zooms (Ken Burns effect)
3. Synchronized cyber kinetic captions & HUD overlays
4. H.264 MP4 video encoding via imageio-ffmpeg
"""
import os
import sys
import subprocess
import time
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = r"c:\Users\Praveen\Desktop\backup"
ASSETS_DIR = os.path.join(BASE_DIR, "video_assets")
OUTPUT_MP4 = os.path.join(BASE_DIR, "QUANT_60s_Explainer_Video.mp4")
AUDIO_WAV = os.path.join(BASE_DIR, "voiceover_temp.wav")
TEMP_VIDEO = os.path.join(BASE_DIR, "temp_video_no_audio.mp4")

WIDTH = 1280
HEIGHT = 720
FPS = 24
TOTAL_DURATION = 60  # seconds
TOTAL_FRAMES = FPS * TOTAL_DURATION

print("[1/4] Generating Synchronized Voiceover Audio using Windows SAPI...")
voice_script = (
    "Welcome to QUANT: an enterprise-grade secure communications platform engineered to defend "
    "chats, files, and emails against future quantum supercomputers. "
    "Alice enters the Secure Chat module and initiates a secure handshake with Bob. "
    "Via WebSockets, Bob receives the authorization prompt and clicks Accept. "
    "Behind the scenes, our C-engine executes NIST ML-KEM-768 lattice math. "
    "Without ever transmitting the secret key over the wire, both machines derive the exact same 256-bit session key "
    "in just 1.2 milliseconds! "
    "When Alice sends 'where are you', the message is encrypted with AES-256, "
    "sealed with a 128-bit tamper-proof Auth Tag, and signed with an unforgeable ML-DSA-65 quantum signature. "
    "Even if a hacker intercepts or tampers with the wire, the attack is blocked instantly. "
    "Bob reads the clean message. Unbroken quantum security achieved!"
)

# Generate WAV via PowerShell System.Speech
ps_cmd = f"""
Add-Type -AssemblyName System.Speech
$synth = New-Object System.Speech.Synthesis.SpeechSynthesizer
$synth.Rate = 0
$synth.SetOutputToWaveFile('{AUDIO_WAV}')
$synth.Speak('{voice_script}')
$synth.Dispose()
"""

try:
    subprocess.run(["powershell", "-Command", ps_cmd], check=True)
    print(f"[+] Audio generated: {AUDIO_WAV}")
    has_audio = os.path.exists(AUDIO_WAV)
except Exception as e:
    print(f"[!] Audio generation note: {e}")
    has_audio = False

# Scene definitions
scenes = [
    {
        "start": 0, "end": 10,
        "badge": "PHASE 1: APPLICATION BOOT & UI OVERVIEW",
        "title": "QUANT PLATFORM INITIALIZED",
        "sub": "Zero-Trust Post-Quantum Architecture",
        "img_path": os.path.join(ASSETS_DIR, "scene_1.jpg")
    },
    {
        "start": 10, "end": 22,
        "badge": "PHASE 2: SECURE CHAT & 2-PARTY HANDSHAKE",
        "title": "MUTUAL CONSENT HANDSHAKE",
        "sub": "Alice <-> Bob WebSockets Ephemeral Key Exchange",
        "img_path": os.path.join(ASSETS_DIR, "scene_1.jpg")
    },
    {
        "start": 22, "end": 38,
        "badge": "PHASE 3: BACKEND C-ENGINE & 1.2ms LATTICE MATH",
        "title": "NIST ML-KEM-768 DUAL-LOCK KEY EXCHANGE",
        "sub": "Latency: 1.2 ms | Keys Never Sent Over The Wire!",
        "img_path": os.path.join(ASSETS_DIR, "scene_3.jpg")
    },
    {
        "start": 38, "end": 50,
        "badge": "PHASE 4: MESSAGE TRANSMISSION & 4-LAYER PROTECTION",
        "title": "AES-256-GCM + AUTH TAG + ML-DSA SIGNATURE",
        "sub": "Cipher: WvXi60LW4JJ8oOE= | Tamper-Proof Seal Attached",
        "img_path": os.path.join(ASSETS_DIR, "scene_4.jpg")
    },
    {
        "start": 50, "end": 60,
        "badge": "PHASE 5: ATTACK INTERCEPTION & BOB DECRYPTION",
        "title": "WIRE TAMPERING BLOCKED: 100% QUANTUM IMMUNE",
        "sub": "Bob Decrypts 'where are u' | Quantum Secrecy Achieved",
        "img_path": os.path.join(ASSETS_DIR, "scene_2.jpg")
    }
]

# Load scene images
scene_images = []
for s in scenes:
    if os.path.exists(s["img_path"]):
        img = Image.open(s["img_path"]).convert("RGB")
        scene_images.append(img)
    else:
        # Fallback background
        scene_images.append(Image.new("RGB", (WIDTH, HEIGHT), (11, 17, 32)))

print("[2/4] Initializing Video Encoder (imageio_ffmpeg)...")
try:
    import imageio_ffmpeg
    ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
    print(f"[+] Found ffmpeg: {ffmpeg_exe}")
except Exception as e:
    print(f"[X] imageio-ffmpeg error: {e}")
    sys.exit(1)

# Start ffmpeg pipe for video frames
ffmpeg_cmd = [
    ffmpeg_exe,
    "-y",
    "-f", "rawvideo",
    "-vcodec", "rawvideo",
    "-s", f"{WIDTH}x{HEIGHT}",
    "-pix_fmt", "rgb24",
    "-r", str(FPS),
    "-i", "-",
    "-c:v", "libx264",
    "-pix_fmt", "yuv420p",
    "-preset", "veryfast",
    "-crf", "22",
    TEMP_VIDEO
]

proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE)

print(f"[3/4] Rendering {TOTAL_FRAMES} frames with Ken Burns pan & kinetic HUD overlays...")

# Fonts
try:
    font_badge = ImageFont.truetype("arialbd.ttf", 18)
    font_title = ImageFont.truetype("arialbd.ttf", 32)
    font_sub = ImageFont.truetype("arial.ttf", 20)
    font_timer = ImageFont.truetype("arialbd.ttf", 16)
except:
    font_badge = font_title = font_sub = font_timer = ImageFont.load_default()

t_start = time.time()

for frame_idx in range(TOTAL_FRAMES):
    current_time = frame_idx / FPS
    
    # Identify scene
    s_idx = 0
    for idx, s in enumerate(scenes):
        if current_time >= s["start"] and current_time < s["end"]:
            s_idx = idx
            break
    s = scenes[s_idx]
    base_img = scene_images[s_idx]
    
    # Ken Burns Zoom calculation (1.0 to 1.12 over scene duration)
    scene_dur = s["end"] - s["start"]
    progress = (current_time - s["start"]) / scene_dur
    scale = 1.0 + (progress * 0.10)
    
    w_crop = int(WIDTH / scale)
    h_crop = int(HEIGHT / scale)
    
    # Center crop and resize
    base_w, base_h = base_img.size
    cx = base_w // 2
    cy = base_h // 2
    crop_box = (cx - w_crop // 2, cy - h_crop // 2, cx + w_crop // 2, cy + h_crop // 2)
    frame = base_img.crop(crop_box).resize((WIDTH, HEIGHT), Image.Resampling.BILINEAR)
    
    draw = ImageDraw.Draw(frame)
    
    # Cinematic Vignette / Gradient overlays
    # Top HUD bar
    draw.rectangle([(0, 0), (WIDTH, 70)], fill=(11, 17, 32, 220))
    draw.line([(0, 70), (WIDTH, 70)], fill=(56, 189, 248), width=2)
    
    # Top HUD text
    draw.text((30, 22), "QUANT: POST-QUANTUM CRYPTOGRAPHY PLATFORM", fill=(0, 240, 255), font=font_badge)
    time_str = f"{int(current_time):02d}:00 / 01:00"
    draw.text((WIDTH - 160, 22), time_str, fill=(248, 250, 252), font=font_timer)
    
    # Progress Bar on top line
    p_w = int((current_time / TOTAL_DURATION) * WIDTH)
    draw.line([(0, 70), (p_w, 70)], fill=(0, 255, 128), width=4)
    
    # Bottom HUD Box (Kinetic Subtitles & Phase Banner)
    draw.rectangle([(60, HEIGHT - 150), (WIDTH - 60, HEIGHT - 30)], fill=(15, 23, 42), outline=(56, 189, 248), width=2)
    
    # Phase Badge
    draw.rectangle([(80, HEIGHT - 140), (80 + 380, HEIGHT - 115)], fill=(2, 132, 199))
    draw.text((90, HEIGHT - 138), s["badge"], fill=(255, 255, 255), font=font_badge)
    
    # Main Scene Title & Subtitle
    draw.text((80, HEIGHT - 105), s["title"], fill=(255, 255, 255), font=font_title)
    draw.text((80, HEIGHT - 65), s["sub"], fill=(56, 189, 248), font=font_sub)
    
    # Send raw RGB bytes to ffmpeg
    proc.stdin.write(frame.tobytes())
    
    if (frame_idx + 1) % 120 == 0:
        pct = int(((frame_idx + 1) / TOTAL_FRAMES) * 100)
        print(f"  --> Rendered {frame_idx + 1}/{TOTAL_FRAMES} frames ({pct}%)...")

proc.stdin.close()
proc.wait()
print(f"[+] Video frames encoded in {time.time() - t_start:.1f}s!")

# [4/4] Combine Video + Audio
print("[4/4] Muxing Video and Synchronized Audio into Final MP4...")
if has_audio:
    mux_cmd = [
        ffmpeg_exe,
        "-y",
        "-i", TEMP_VIDEO,
        "-i", AUDIO_WAV,
        "-c:v", "copy",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        OUTPUT_MP4
    ]
    subprocess.run(mux_cmd, check=True)
    if os.path.exists(TEMP_VIDEO): os.remove(TEMP_VIDEO)
    if os.path.exists(AUDIO_WAV): os.remove(AUDIO_WAV)
else:
    # If no audio, rename temp video
    if os.path.exists(OUTPUT_MP4): os.remove(OUTPUT_MP4)
    os.rename(TEMP_VIDEO, OUTPUT_MP4)

print(f"\n=======================================================")
print(f" [SUCCESS] 60-SECOND STANDALONE MP4 VIDEO READY!")
print(f" Saved at: {OUTPUT_MP4}")
print(f"=======================================================")
