# Batida boom bap própria (sintetizada), uma variação por quadro, + scratch curto na saída do gancho.
# uso: python3 beat.py <quadro> <duracao_s> <t_scratch> <saida.wav>
import sys, numpy as np, soundfile as sf
SR = 48000
CFG = {  # bpm, semente, nota do baixo (Hz), swing
    'raiz': (88, 1, 55.0, 0.58), 'por_tras_da_faixa': (84, 2, 49.0, 0.60),
    'voce_sabia': (94, 3, 61.7, 0.55), 'quebrada_que_transforma': (91, 4, 58.3, 0.57),
    'do_bronx_pro_mundo': (90, 5, 46.2, 0.60), 'mulheres_no_mic': (86, 6, 52.0, 0.58),
    'linha_do_rap': (90, 7, 55.0, 0.56), 'destino_rap': (92, 8, 49.0, 0.57), 'mito_ou_fato': (88, 9, 58.3, 0.58), 'caderno_do_rap': (84, 10, 52.0, 0.59)}
q, dur, tsc, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
bpm, seed, fb, sw = CFG[q]
rng = np.random.default_rng(seed)
n = int((dur + 1) * SR); mix = np.zeros(n, np.float32)
def env(len_s, dec):
    t = np.arange(int(len_s * SR)) / SR; return np.exp(-t / dec), t
def kick():
    e, t = env(0.45, 0.11); f = 48 + 90 * np.exp(-t / 0.03)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * e * 0.95).astype(np.float32)
def snare():
    e, t = env(0.30, 0.07); nz = rng.standard_normal(len(t)) * e
    nz = np.convolve(nz, np.ones(6) / 6, 'same'); body = np.sin(2 * np.pi * 185 * t) * np.exp(-t / 0.05)
    return ((nz * 0.55 + body * 0.35)).astype(np.float32)
def hat(open_=False):
    e, t = env(0.18 if open_ else 0.06, 0.05 if open_ else 0.015); nz = rng.standard_normal(len(t))
    nz = nz - np.convolve(nz, np.ones(3) / 3, 'same')
    return (nz * e * 0.22).astype(np.float32)
def bass(len_s, f):
    e, t = env(len_s, len_s * 0.6); return (np.sin(2 * np.pi * f * t) * e * 0.45).astype(np.float32)
def put(x, at):
    i = int(at * SR)
    if i >= n: return
    j = min(n, i + len(x)); mix[i:j] += x[:j - i]
K, S = kick(), snare()
beat = 60 / bpm; bar = 4 * beat
padrao_k = [[0, 1.5, 2.75], [0, 0.75, 2.5], [0, 1.75, 2.5]][seed % 3]
notas = [1, 1, 1.189, 0.891]
b = 0; t0 = 0.0
while t0 < dur:
    for k in padrao_k: put(K, t0 + k * beat)
    for s in (1, 3): put(S, t0 + s * beat)
    for i in range(8):
        off = (i // 2) * beat + (0 if i % 2 == 0 else sw * beat)
        put(hat(open_=(i == 7 and b % 2 == 1)), t0 + off)
    put(bass(bar * 0.9, fb * notas[b % 4]), t0)
    b += 1; t0 += bar
# scratch: dois vai-e-vem rápidos (ruído filtrado + tom com glissando)
if tsc > 0:
    L = 0.32; t = np.arange(int(L * SR)) / SR
    vel = np.sin(2 * np.pi * t / (L / 2))            # direção do disco
    f = 380 + 900 * np.abs(vel)
    tone = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.25
    nz = rng.standard_normal(len(t)) * 0.35
    nz = np.convolve(nz, np.ones(4) / 4, 'same')
    sc = (tone + nz) * np.abs(vel) * np.hanning(len(t))
    put(sc.astype(np.float32) * 0.9, tsc - 0.12)
# fade out final
fo = int(1.2 * SR); mix[-fo:] *= np.linspace(1, 0, fo)
mix /= max(1e-6, np.abs(mix).max()); mix *= 0.9
sf.write(out, np.stack([mix, mix], 1), SR)
print('beat ok', q, bpm, round(dur, 1))
