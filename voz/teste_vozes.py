# Teste de vozes (roda no GitHub Actions, CPU). Gera o mesmo trecho em vários motores.
import os, sys, time, json, torch, soundfile as sf, numpy as np
torch.set_num_threads(os.cpu_count())
OUT='saida'; os.makedirs(OUT, exist_ok=True)
TXT=open('voz/texto_teste.txt',encoding='utf-8').read().strip()
REF_TXT=open('voz/texto_ref.txt',encoding='utf-8').read().strip()
etapa=sys.argv[1]
log={}
def salva(nome,wav,sr,t0):
    wav=np.asarray(wav,dtype=np.float32).squeeze()
    sf.write(f'{OUT}/{nome}.wav',wav,sr); log[nome]={'seg_audio':round(len(wav)/sr,1),'seg_gerar':round(time.time()-t0,1)}
    print(nome,log[nome],flush=True)
if etapa=='qwen_design':
    from qwen_tts import Qwen3TTSModel
    m=Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign',device_map='cpu',dtype=torch.float32)
    VOZES=json.load(open('voz/vozes_design.json',encoding='utf-8'))
    for nome,instr in VOZES.items():
        t0=time.time(); w,sr=m.generate_voice_design(text=REF_TXT,language='Portuguese',instruct=instr); salva(f'ref_{nome}',w[0],sr,t0)
        t0=time.time(); w,sr=m.generate_voice_design(text=TXT,language='Portuguese',instruct=instr); salva(f'qwen_design_{nome}',w[0],sr,t0)
elif etapa=='qwen_clone':
    from qwen_tts import Qwen3TTSModel
    m=Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-Base',device_map='cpu',dtype=torch.float32)
    for f in sorted(os.listdir('refs')):
        if not f.endswith('.wav'): continue
        nome=f[4:-4]; t0=time.time()
        w,sr=m.generate_voice_clone(text=TXT,language='Portuguese',ref_audio=f'refs/{f}',ref_text=REF_TXT); salva(f'qwen_clone_{nome}',w[0],sr,t0)
elif etapa=='chatterbox':
    from huggingface_hub import snapshot_download, hf_hub_download
    import shutil
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    loc='cb'
    snapshot_download('ResembleAI/chatterbox',local_dir=loc,allow_patterns=['ve.pt','s3gen.pt','grapheme_mtl_merged_expanded_v1.json','conds.pt','Cangjie5_TC.json','t3_mtl23ls_v3.safetensors'])
    p=snapshot_download('ResembleAI/Chatterbox-Multilingual-pt-br',local_dir='ptbr')
    for f in os.listdir(p):
        dst=None
        if f.endswith('.safetensors') and f.startswith('t3'): dst=f'{loc}/{f}'
        if f=='s3gen_v3.pt': dst=f'{loc}/s3gen.pt'
        if f=='grapheme_mtl_merged_expanded_v1.json': dst=f'{loc}/{f}'
        if dst:
            if os.path.exists(dst): os.remove(dst)
            shutil.copyfile(f'{p}/{f}',dst)
    print(os.listdir(loc),flush=True)
    m=ChatterboxMultilingualTTS.from_local(loc,'cpu',t3_model='t3_pt_br.safetensors')
    for f in sorted(os.listdir('refs')):
        if not f.endswith('.wav'): continue
        nome=f[4:-4]
        for ex,cfg in [(0.5,0.5),(0.7,0.35)]:
            t0=time.time(); w=m.generate(TXT,language_id='pt',audio_prompt_path=f'refs/{f}',exaggeration=ex,cfg_weight=cfg)
            salva(f'chatterbox_{nome}_ex{ex}',w.cpu().numpy(),m.sr,t0)
elif etapa=='cb_padrao':
    from huggingface_hub import snapshot_download
    import shutil
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    loc='cb'
    snapshot_download('ResembleAI/chatterbox',local_dir=loc,allow_patterns=['ve.pt','s3gen.pt','grapheme_mtl_merged_expanded_v1.json','conds.pt','Cangjie5_TC.json'])
    p=snapshot_download('ResembleAI/Chatterbox-Multilingual-pt-br',local_dir='ptbr')
    print(os.listdir(p),flush=True)
    for f in os.listdir(p):
        dst=None
        if f.endswith('.safetensors') and f.startswith('t3'): dst=f'{loc}/{f}'
        if f=='s3gen_v3.pt': dst=f'{loc}/s3gen.pt'
        if f in ('grapheme_mtl_merged_expanded_v1.json','conds.pt'): dst=f'{loc}/{f}'
        if dst:
            if os.path.exists(dst): os.remove(dst)
            shutil.copyfile(f'{p}/{f}',dst)
    m=ChatterboxMultilingualTTS.from_local(loc,'cpu',t3_model='t3_pt_br.safetensors')
    for ex,cfg in [(0.5,0.5),(0.8,0.3),(1.0,0.3)]:
        t0=time.time(); w=m.generate(TXT,language_id='pt',exaggeration=ex,cfg_weight=cfg)
        salva(f'cb_ptbr_padrao_ex{ex}',w.cpu().numpy(),m.sr,t0)
json.dump(log,open(f'{OUT}/log_{etapa}.json','w'),indent=1)
