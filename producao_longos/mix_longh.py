"""Mixa narração + batida (abaixa sob a voz) + efeitos (cues.json) e junta ao vídeo.
uso: LONG_DIR=... python3 mix_longh.py video.mp4|lista.txt saida.mp4"""
import json, sys, os, subprocess
import numpy as np, soundfile as sf
SR = 48000; H = os.environ['LONG_DIR']; vin, vout = sys.argv[1], sys.argv[2]
SFX = '/home/claude/motion/sfx'
DUR = json.load(open(f'{H}/tempos.json'))['duracao']; N = int(DUR * SR) + SR
V = np.zeros(N, np.float32); a, _ = sf.read(f'{H}/narr.wav', dtype='float32'); a = a.mean(1) if a.ndim > 1 else a; V[:min(N, len(a))] = a[:N]
B = np.zeros(N, np.float32); b, _ = sf.read(f'{H}/beat.flac', dtype='float32'); b = b.mean(1) if b.ndim > 1 else b; B[:min(N, len(b))] = b[:N]
S = np.zeros(N, np.float32); cache = {}
ALT = {'shutter': 'click', 'tvon': 'buzz', 'rip': 'whip'}
for t, n, g in json.load(open(f'{H}/cues.json')):
    if n not in cache:
        f = f'{SFX}/{n}.wav'
        if not os.path.exists(f): f = f'{SFX}/{ALT.get(n, "pop")}.wav'
        cache[n] = sf.read(f, dtype='float32')[0]
    x = cache[n]; i = int(max(0, t) * SR); j = min(N, i + len(x)); S[i:j] += x[:j - i] * g
env = np.sqrt(np.convolve(V ** 2, np.ones(2880) / 2880, 'same')); on = (env > 0.02).astype(np.float32)
duck = np.zeros_like(on); k = 0.0
for i in range(0, N, 480):
    k += (on[i] - k) * (0.5 if on[i] > k else 0.04); duck[i:i + 480] = k
mix = V + B * 0.13 * (1 - 0.55 * duck) + S * 0.18
sf.write(f'{H}/mix_raw.flac', np.clip(mix, -1, 1), SR, subtype='PCM_16')
subprocess.run(['ffmpeg', '-y', '-v', 'error'] + (['-f', 'concat', '-safe', '0'] if vin.endswith('.txt') else []) + ['-i', vin, '-i', f'{H}/mix_raw.flac', '-filter_complex',
    f'[1:a]loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.89,atrim=0:{DUR:.3f},afade=t=out:st={DUR-1.5:.3f}:d=1.5[a]',
    '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', '-movflags', '+faststart', vout], check=True)
os.remove(f'{H}/mix_raw.flac'); print('mix ok')
