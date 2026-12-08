# Mix de especial: narração + batida do quadro (baixa) + efeitos (carimbo, wipes).
# uso: python3 mix_esp.py <quadro> narracao.wav narracao_tempos.json saida.wav [carimbos t1,t2..] [wipes t1,t2..]
import sys, subprocess, numpy as np, soundfile as sf, json
q, voz, tem, out = sys.argv[1:5]
car = [float(x) for x in sys.argv[5].split(',')] if len(sys.argv) > 5 and sys.argv[5] else []
wps = [float(x) for x in sys.argv[6].split(',')] if len(sys.argv) > 6 and sys.argv[6] else []
SR = 48000
v, sr = sf.read(voz, dtype='float32')
if v.ndim > 1: v = v.mean(1)
assert sr == SR
dur = len(v) / SR + 0.8
t1 = json.load(open(tem))['cenas'][0]['fim']
subprocess.run(['python3', '/home/claude/rv/beat.py', q, str(dur), str(t1), '/tmp/_beat.wav'], check=True)
b, _ = sf.read('/tmp/_beat.wav', dtype='float32'); b = b.mean(1)[:int(dur * SR)]
n = int(dur * SR); mix = np.zeros(n, np.float32)
mix[:len(v)] += v
# ducking simples: música mais baixa quando há voz
env = np.convolve(np.abs(np.pad(v, (0, n - len(v)))), np.ones(4800) / 4800, 'same')
duck = np.where(env > 0.01, 0.10, 0.20).astype(np.float32)
duck = np.convolve(duck, np.ones(9600) / 9600, 'same')
mix[:len(b)] += b[:n] * duck[:len(b)]
rng = np.random.default_rng(3)
def put(x, at, g=1.0):
    i = int(at * SR)
    if 0 <= i < n: j = min(n, i + len(x)); mix[i:j] += x[:j - i] * g
t = np.arange(int(0.6 * SR)) / SR
f = 120 * np.exp(-t / 0.08) + 45
boom = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.18)
clk = rng.standard_normal(len(t)) * np.exp(-t / 0.008)
stamp = (boom * 0.9 + clk * 0.5).astype(np.float32)
for c in car: put(stamp, c, 0.8)
tw = np.arange(int(0.45 * SR)) / SR
wh = rng.standard_normal(len(tw)); wh = np.convolve(wh, np.ones(30) / 30, 'same') * np.sin(np.pi * tw / 0.45) ** 2
for w in wps: put(wh.astype(np.float32), w - 0.22, 0.35)
mix /= max(1.0, np.abs(mix).max() / 0.95)
sf.write('/tmp/_mix.wav', np.stack([mix, mix], 1), SR)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '/tmp/_mix.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', out], check=True)
print('mix ok', round(dur, 1))
