import numpy as np, soundfile as sf, subprocess
from kokoro_onnx import Kokoro
from vozes import VOZES
k=Kokoro('/home/claude/tts/kokoro-v1.0.onnx','/home/claude/tts/voices-v1.0.bin')
TXT={'raiz':'Raiz. Da raiz ao ritmo. Esse lugar é chamado de berço do rip róp paulistano. E ele é uma estação de metrô.',
'por_tras_da_faixa':'Por trás da faixa. A história que mora no som. Um poema escrito há mais de cem anos virou uma das faixas mais marcantes do rap nacional.',
'voce_sabia':'Você sabia? Rap que surpreende. A dança que nasceu nas festas de rua do Bronx ganhou medalha de ouro olímpica.',
'quebrada_que_transforma':'Quebrada que transforma. Território, cultura, futuro. Durante anos, toda quarta-feira, um bar da periferia ficava em silêncio. Era poesia.',
'do_bronx_pro_mundo':'Do Bronx pro mundo. A história que cruzou o oceano. Durante décadas, esse prêmio só tinha ido para a música clássica e o jazz.',
'mulheres_no_mic':'Mulheres no mic. Vozes que abrem caminho. Numa única noite, ela levou cinco Grammys para casa e mudou a história do rip róp.'}
parts=[]
for q,cfg in VOZES.items():
    st=sum(w*k.get_voice_style(v) for v,w in cfg['mix'].items())
    a,sr=k.create(TXT[q],voice=st,speed=cfg['speed'],lang='pt-br')
    sf.write(f'/tmp/a_{q}.wav',a,sr)
    tom=2**(cfg['tom']/12)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'/tmp/a_{q}.wav','-af',f'rubberband=pitch={tom:.4f}:formant=preserved,highpass=f=70,equalizer=f=180:t=q:w=1:g=2,equalizer=f=3500:t=q:w=1:g=1.5,acompressor=ratio=2.5:threshold=-18dB,loudnorm=I=-14:TP=-1.5','-ar','48000',f'/tmp/b_{q}.wav'],check=True)
    parts.append(f'/tmp/b_{q}.wav')
with open('/tmp/lista.txt','w') as f:
    for p in parts: f.write(f"file '{p}'\nfile '/tmp/sil.wav'\n")
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','lavfi','-i','anullsrc=r=48000:cl=mono','-t','0.9','/tmp/sil.wav'],check=True)
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','/tmp/lista.txt','-ac','1','-ar','48000','-c:a','libmp3lame','-b:a','160k','/home/claude/rv/amostras_vozes_quadros.mp3'],check=True)
print('ok')
