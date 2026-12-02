import json, sys, numpy as np, soundfile as sf, subprocess
from kokoro_onnx import Kokoro
rot = json.load(open(sys.argv[1])); out = sys.argv[2]
k = Kokoro('/home/claude/tts/kokoro-v1.0.onnx','/home/claude/tts/voices-v1.0.bin')
from vozes import VOZES
cfg=VOZES[rot['quadro']]
voz=sum(w*k.get_voice_style(v) for v,w in cfg['mix'].items())
SR = 24000
parts=[]; tempos=[]; t=0.1
parts.append(np.zeros(int(0.1*SR),dtype=np.float32))
for ci,c in enumerate(rot['cenas']):
    ini=t; frases=[]
    for fi,(f,tt) in enumerate(zip(c['fala'],c['tts'])):
        a,sr = k.create(tt, voice=voz, speed=cfg['speed'], lang='pt-br')
        a=a.astype(np.float32)
        # trim silence
        nz=np.where(np.abs(a)>0.01)[0]
        if len(nz): a=a[max(0,nz[0]-240):nz[-1]+1200]
        d=len(a)/SR
        frases.append({'texto':f,'ini':t,'fim':t+d})
        parts.append(a); t+=d
        pausa = 0.42 if f.strip().endswith('?') else 0.28
        if fi==len(c['fala'])-1: pausa=0.45
        parts.append(np.zeros(int(pausa*SR),dtype=np.float32)); t+=pausa
    tempos.append({'ini':ini,'fim':t,'frases':frases})
audio=np.concatenate(parts)
sf.write(out+'_raw.wav',audio,SR)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',out+'_raw.wav','-af',
 f"rubberband=pitch={2**(cfg['tom']/12):.4f}:formant=preserved,highpass=f=70,"+'equalizer=f=180:t=q:w=1:g=2,equalizer=f=3500:t=q:w=1:g=1.5,acompressor=ratio=2.5:threshold=-18dB:attack=10:release=120,aecho=0.8:0.5:30:0.08,loudnorm=I=-14:TP=-1.5:LRA=11',
 '-ar','48000',out+'.wav'],check=True)
json.dump({'duracao':t,'cenas':tempos},open(out+'_tempos.json','w'),ensure_ascii=False,indent=1)
print('duração', round(t,2))
