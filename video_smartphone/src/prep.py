# Build voice track + timeline + mouth amplitude for each video
import json, subprocess, numpy as np, sys, os
from scipy.io import wavfile
SR = 44100; FPS = 30; TOTAL = 30.0
W = os.path.dirname(os.path.abspath(__file__))

def dur(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))

for v in ('v1', 'v2', 'v3'):
    d = os.path.join(W, v)
    raw = [os.path.join(d, f'0{i}.trim.wav') for i in range(1, 6)]
    V = sum(dur(f) for f in raw)
    lead, tail_min, gap_min = 0.35, 1.0, 0.22
    budget = TOTAL - lead - tail_min - 4 * gap_min
    tempo = max(1.0, V / budget)
    clips = []
    for i, f in enumerate(raw):
        out = os.path.join(d, f'0{i+1}.fit.wav')
        af = f'atempo={tempo:.4f},loudnorm=I=-15:TP=-1.5:LRA=7' if tempo > 1.001 else 'loudnorm=I=-15:TP=-1.5:LRA=7'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f, '-af', af, '-ar', str(SR), '-ac', '1', out], check=True)
        sr, x = wavfile.read(out); x = x.astype(np.float32) / 32768
        clips.append(x)
    Vf = sum(len(c) for c in clips) / SR
    spare = TOTAL - lead - tail_min - Vf
    gap = max(gap_min, min(0.6, spare / 4))
    track = np.zeros(int(TOTAL * SR), np.float32)
    t = lead; scenes = []
    for i, c in enumerate(clips):
        L = len(c) / SR
        a = int(t * SR); track[a:a + len(c)] += c[:len(track) - a]
        start = 0.0 if i == 0 else t - gap / 2
        scenes.append({'vStart': round(t, 3), 'vLen': round(L, 3), 'start': round(start, 3)})
        t += L + gap
    for i, s in enumerate(scenes):
        s['end'] = scenes[i + 1]['start'] if i < 4 else TOTAL
    wavfile.write(os.path.join(d, 'voice.wav'), SR, (np.clip(track, -1, 1) * 32767).astype(np.int16))
    # mouth amplitude per frame
    n = int(TOTAL * FPS); hop = SR // FPS
    amp = []
    for k in range(n):
        seg = track[k * hop:(k + 1) * hop]
        amp.append(float(np.sqrt(np.mean(seg ** 2))) if len(seg) else 0)
    m = max(amp) or 1
    amp = [round(min(1, (a / m) * 1.6), 3) for a in amp]
    json.dump({'scenes': scenes, 'amp': amp, 'tempo': tempo, 'total': TOTAL}, open(os.path.join(d, 'timeline.json'), 'w'))
    print(v, f'voice={V:.2f}s tempo={tempo:.3f} gap={gap:.2f} lastVoiceEnd={t-gap:.2f}')
