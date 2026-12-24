"""Narração Kokoro de um longo, com tempo de cada palavra.
uso: python3 narra_longo.py /home/claude/longos2/LN  (lê roteiro.json e tts.json; grava narr.wav e tempos.json)
tts.json: {"palavra ou expressão": "grafia fonética"} — só a voz muda; legenda e tempos.json guardam o texto original."""
import json, re, sys, subprocess, os
import numpy as np, soundfile as sf
sys.path.insert(0, '/home/claude/rapvozofi/pipeline')
from ttsmap import tts as tts_base
from kokoro_onnx import Kokoro

D = sys.argv[1]
rot = json.load(open(f'{D}/roteiro.json'))
MAP = json.load(open(f'{D}/tts.json')) if os.path.exists(f'{D}/tts.json') else {}
REG = [(re.compile(r'(?<![\wÀ-ÿ])' + re.escape(a) + r'(?![\wÀ-ÿ])'), b) for a, b in sorted(MAP.items(), key=lambda x: -len(x[0]))]

def tts(s):
    for r, b in REG:
        s = r.sub(b, s)
    return tts_base(s)

def frases(p):
    return [f.strip() for f in re.split(r'(?<=[.?!:])\s+', p) if f.strip()]

k = Kokoro('/home/claude/tts/kokoro-v1.0.onnx', '/home/claude/tts/voices-v1.0.bin')
voz = 0.6 * k.get_voice_style('pm_alex') + 0.4 * k.get_voice_style('pm_santa')
SR = 24000; SPEED = 1.02
parts = [np.zeros(int(0.15 * SR), np.float32)]; t = 0.15
pars = []
for ci, c in enumerate(rot):
    if ci > 0:
        parts.append(np.zeros(int(0.6 * SR), np.float32)); t += 0.6
    for pi, p in enumerate(c['pars']):
        ini = t; words = []
        fs = frases(p)
        for j, f in enumerate(fs):
            a, _ = k.create(tts(f), voice=voz, speed=SPEED, lang='pt-br')
            a = a.astype(np.float32)
            nz = np.where(np.abs(a) > 0.01)[0]
            if len(nz):
                a = a[max(0, nz[0] - 240):nz[-1] + 1200]
            d = len(a) / SR
            ws = f.split(); pesos = []
            for w in ws:
                lw = re.sub(r'[^\wÀ-ÿ-]', '', w)
                ph = k.tokenizer.phonemize(tts(lw), 'pt-br') if lw else ''
                pp = max(2, len(ph.replace(' ', '')))
                if re.search(r'[,:;]$', w): pp += 3
                if re.search(r'[.?!]$', w) and w is not ws[-1]: pp += 5
                pesos.append(pp)
            tot = sum(pesos); acc = 0.0
            for w, pp in zip(ws, pesos):
                words.append({'w': w, 'ini': round(t + d * acc / tot, 3)})
                acc += pp
            parts.append(a); t += d
            pausa = 0.42 if f.endswith('?') else 0.28
            if j == len(fs) - 1: pausa = 0.5
            parts.append(np.zeros(int(pausa * SR), np.float32)); t += pausa
        pars.append({'cap': ci, 'capn': c['cap'], 'p': pi, 'ini': round(ini, 3), 'fim': round(t, 3), 'txt': p, 'words': words})
    print(ci, round(t, 1), flush=True)
sf.write(f'{D}/narr_raw.wav', np.concatenate(parts), SR)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{D}/narr_raw.wav', '-af',
                'highpass=f=70,equalizer=f=180:t=q:w=1:g=2,equalizer=f=3500:t=q:w=1:g=1.5,'
                'acompressor=ratio=2.5:threshold=-18dB:attack=10:release=120,aecho=0.8:0.5:30:0.08,'
                'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', f'{D}/narr.wav'], check=True)
os.remove(f'{D}/narr_raw.wav')
json.dump({'duracao': round(t, 3), 'pars': pars}, open(f'{D}/tempos.json', 'w'), ensure_ascii=False, indent=1)
print('duracao', round(t, 1))
