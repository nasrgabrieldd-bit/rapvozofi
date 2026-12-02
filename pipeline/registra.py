# uso: python3 registra.py vid:AAAA-MM-DD HH:MM:post_id ...
import json,sys
p='/home/claude/rapvozofi/fila.json'; f=json.load(open(p))
for a in sys.argv[1:]:
    v,d,pid=a.split('|')
    r=json.load(open(f'/home/claude/rv/roteiros/{v}.json'))
    f['fila'].append({'id':v,'video_url':f'https://raw.githubusercontent.com/nasrgabrieldd-bit/rapvozofi/main/videos/{v}.mp4','legenda':r['post'],'tiktok':{'status':'agendado','data_hora':d,'via':'schedulenchill','post_id':int(pid)},'youtube':{'status':'agendado','data_hora':d,'post_id':int(pid)}})
json.dump(f,open(p,'w'),ensure_ascii=False,indent=1); print('ok',len(sys.argv)-1)
