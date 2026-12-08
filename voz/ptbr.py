# Chatterbox PT-BR V3 (pacote oficial de português do Brasil da Resemble AI), CPU.
# Código de inferência: Space oficial ResembleAI/Chatterbox-Multilingual-TTS-pt-br (revisão fixa).
import os, sys, time, json, urllib.request, torch, soundfile as sf
from huggingface_hub import hf_hub_download, snapshot_download
REV='9e515821e826e207cd617a0fdd0223899ed108ea'
sp=snapshot_download('ResembleAI/Chatterbox-Multilingual-TTS-pt-br',repo_type='space',revision=REV,local_dir='space')
sys.path.insert(0,sp)
from chatterbox.src.chatterbox.tts import ChatterboxTTS
torch.set_num_threads(os.cpu_count())
d='ptbr'; [os.makedirs(x,exist_ok=True) for x in (d,'saida','refs')]
for f in ['t3_pt_br.safetensors','s3gen_v3.pt','grapheme_mtl_merged_expanded_v1.json']: hf_hub_download('ResembleAI/Chatterbox-Multilingual-pt-br',f,local_dir=d)
hf_hub_download('ResembleAI/chatterbox','ve.pt',local_dir=d)
refs=[]
for nome,u in [('masc_pt_m1','https://storage.googleapis.com/chatterbox-demo-samples/mtl_prompts/pt_m1.flac'),('masc_pt_prompts1','https://storage.googleapis.com/chatterbox-demo-samples/mtl_prompts/pt/pt_prompts1.flac')]:
    try:
        urllib.request.urlretrieve(u,f'refs/{nome}.flac'); y,sr=sf.read(f'refs/{nome}.flac'); sf.write(f'refs/{nome}.wav',y,sr); refs.append(f'refs/{nome}.wav'); print('ref ok',nome,len(y)/sr,flush=True)
    except Exception as e: print('sem ref',nome,e,flush=True)
m=ChatterboxTTS.from_local(d,'cpu')
TXT=open('voz/texto_teste.txt',encoding='utf-8').read().strip()
log={}
for r in refs:
    nome=os.path.basename(r)[:-4]
    for tag,ex,cfg in [('natural',0.5,0.5),('animado',0.8,0.3)]:
        t0=time.time(); w=m.generate(TXT,audio_prompt_path=r,exaggeration=ex,cfg_weight=cfg,language_id='pt')
        w=w.squeeze().cpu().numpy(); sf.write(f'saida/cbbr_{nome}_{tag}.wav',w,m.sr)
        log[f'{nome}_{tag}']={'seg_audio':round(len(w)/m.sr,1),'seg_gerar':round(time.time()-t0,1)}; print(nome,tag,log[f'{nome}_{tag}'],flush=True)
json.dump(log,open('saida/log_cbbr.json','w'),indent=1)
