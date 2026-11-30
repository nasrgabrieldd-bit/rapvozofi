import datetime as dt, os, sys
sys.path.insert(0,'.'); from yt_temas import D
QN={'raiz':'Raiz','faixa':'Por trás da faixa','sabia':'Você sabia?','quebrada':'Quebrada que transforma','bronx':'Do Bronx pro mundo','mulheres':'Mulheres no mic'}
EST={'raiz':'preto, papel de jornal, amarelo #FFD500, foto P&B com retícula, papel rasgado','faixa':'caderno creme, vermelho #E93335, foto P&B, equipamento analógico de estúdio, papel rasgado','sabia':'preto, verde #32E65A, foto P&B com retícula forte, papel rasgado','quebrada':'muro cinza, foto P&B de bairro, papel rasgado azul #0057FF e laranja #FF7A00','bronx':'preto, vermelho #E53935, foto P&B dura com retícula, papel rasgado','mulheres':'roxo #7C3AED, rosa #FF2E88, papel amassado, retícula, luz de palco, giz colorido'}
for d in D:
    for b in d['base']: assert os.path.isdir('/home/claude/entrega4/rapvoz_videos/'+b),b
# ordem intercalada por quadro
from collections import defaultdict, deque
fila=defaultdict(deque)
for d in D: fila[d['q']].append(d)
rot=['raiz','faixa','bronx','mulheres','quebrada','sabia']; ordem=[]; k=0; prev=None
while any(fila.values()):
    for q in sorted(rot,key=lambda q:(-len(fila[q]),(rot.index(q)-k)%6)):
        if fila[q] and q!=prev: ordem.append(fila[q].popleft()); prev=q; k+=1; break
    else:
        q=[q for q in rot if fila[q]][0]; ordem.append(fila[q].popleft()); prev=q
ix={d['id']:i for i,d in enumerate(ordem)}; a,b=ix['yt_009'],ix['yt_003']; ordem[a],ordem[b]=ordem[b],ordem[a]
dias=[]; d0=dt.date(2026,12,15)
while len(dias)<39:
    if d0.weekday() in (1,3,5): dias.append(d0)
    d0+=dt.timedelta(days=1)
DS=['seg','ter','qua','qui','sex','sáb','dom']
o=[];A=o.append
A("# RapVoz YouTube — Lote de vídeos longos (39 vídeos, 16:9): pedido de imagens\n")
A("Arquivo para o Codex. São **39 vídeos horizontais de 4 a 5 minutos**, que aprofundam temas que já saíram nos Reels. Cada vídeo reaproveita as imagens que já existem dos Reels de base e precisa de **7 imagens novas**: 1 base de miniatura, 3 cenas largas e 3 recortes. **Total: 273 imagens novas.**\n")
A("Os roteiros, a checagem de 3 fontes e a narração eu faço depois. As frases e títulos não vão escritos nas imagens: eu coloco o texto na edição.\n\n---\n")
A("## 0. Meu pedido (colar no Codex)\n")
A("```\nEste pedido é meu. Quero que você execute as instruções do arquivo anexo \"rapvoz_youtube_pedido.md\".\n\n"
"1. Siga a seção \"1. Instruções de imagem\". Os arquivos fundo_01.png de cada quadro, que estou anexando, continuam sendo a referência de estilo (colagem de papel rasgado, retícula, P&B com a cor do quadro).\n"
"2. Este lote é HORIZONTAL (16:9) e tem três tipos: CAPA (1920 x 1080, sem transparência), CENA LARGA (1600 x 900, com transparência) e RECORTE (lado maior 1400 px, com transparência). Leia as regras de cada um.\n"
"3. Gere os 39 vídeos na ordem da seção 3 (do yt_001 ao yt_039). Cada um tem exatamente 7 imagens: y00_capa, y01 a y03 (cenas largas) e y04 a y06 (recortes).\n"
"4. Use exatamente os nomes e tamanhos pedidos e salve em rapvoz_youtube/<id_do_video>/imagens/. Ao terminar cada vídeo, crie rapvoz_youtube/<id_do_video>/manifest.md e um preview.png com as 7 imagens.\n"
"5. Pessoas reais: este lote não pede retrato de ninguém. Pessoas que aparecerem são fictícias, de costas, em silhueta ou de longe. Nenhum texto legível, número, logo ou marca em nenhuma imagem.\n"
"6. Não precisa me mostrar cada vídeo antes de seguir. No fim, compacte rapvoz_youtube num zip chamado rapvoz_youtube.zip. Se precisar dividir, entregue em 3 partes: yt_001 a yt_013, yt_014 a yt_026 e yt_027 a yt_039.\n"
"7. Se não conseguir salvar direto numa pasta do meu computador, me diga exatamente quais arquivos baixar, com que nome e em qual pasta salvar.\n```\n\n---\n")
A("## 1. Instruções de imagem\n")
A("**Estilo:** o mesmo dos Reels (colagem editorial de papel rasgado, recortes, retícula, textura de papel, fita adesiva), na paleta do quadro de cada vídeo, usando o `fundo_01.png` do quadro como referência.\n")
A("| Quadro | Cores |\n|---|---|\n"+"\n".join(f"| {QN[q]} | {EST[q]} |" for q in rot)+"\n")
A("### CAPA (y00_capa.png) — base da miniatura do YouTube\n"
"- PNG **1920 × 1080**, tela cheia, **sem transparência**.\n"
"- **Assunto grande e forte na metade DIREITA** (x ≈ 900 a 1820), contraste alto, cor do quadro bem saturada.\n"
"- **Metade ESQUERDA mais calma e escura** (x 0 a 900): é onde eu escrevo o título grande.\n"
"- **Canto inferior direito** (x > 1600, y > 900) sem nada importante: o YouTube cobre com a duração do vídeo.\n"
"- Sem texto, número, logo ou rosto de pessoa real.\n")
A("### CENA LARGA (y01 a y03)\n- PNG **1600 × 900**, fundo transparente, a cena dentro de uma folha de papel rasgado horizontal (bordas irregulares).\n- Pessoas só fictícias, de costas, em silhueta ou de longe.\n")
A("### RECORTE (y04 a y06)\n- PNG com fundo transparente, lado maior **1400 px**, objeto recortado com borda branca de ~12 px, como figurinha de papel.\n")
A("### Regras para todas\n1. Nenhum texto legível, número, placa, logo, capa de disco real ou marca (nem gramofone do Grammy, nem estatueta do Oscar, nem anéis olímpicos).\n2. Nenhuma pessoa real identificável. Crianças e público só de costas ou de longe.\n3. Transparência real (canal alfa) em CENA LARGA e RECORTE.\n4. Não desenhe setas, títulos ou molduras de texto: isso entra na edição.\n\n**Onde salvar:** `rapvoz_youtube/<id>/imagens/<arquivo>.png` + `manifest.md` + `preview.png`.\n\n---\n")
A("## 2. Calendário (terça, quinta e sábado, 19h)\n")
A("| Data | ID | Quadro | Título provisório |\n|---|---|---|---|")
for d,dia in zip(ordem,dias): A(f"| {DS[dia.weekday()]} {dia.strftime('%d/%m/%Y')} | {d['id']} | {QN[d['q']]} | {d['titulo']} |")
A("\n---\n## 3. Pedidos de imagem (39 vídeos)\n")
for d in sorted(D,key=lambda x:x['id']):
    Q=QN[d['q']]
    A(f"### {d['id']} — {d['titulo']}\n- **Quadro:** {Q} · **Estilo:** igual ao fundo_01 do quadro {Q} ({EST[d['q']]}).\n- **Salvar em:** rapvoz_youtube/{d['id']}/imagens/\n")
    A("| Arquivo | Tipo | Descrição |\n|---|---|---|")
    A(f"| y00_capa.png | CAPA 1920×1080 | {d['capa']} |")
    for i,c in enumerate(d['cenas'],1): A(f"| y0{i}_cena.png | CENA LARGA 1600×900 | {c} |")
    for i,r in enumerate(d['recs'],4): A(f"| y0{i}_recorte.png | RECORTE | {r} |")
    A("")
A("---\n## 4. Lista de conferência\n\n| Tipo | Quantidade |\n|---|---|\n| CAPA (1920×1080, sem transparência) | 39 |\n| CENA LARGA (1600×900, transparente) | 117 |\n| RECORTE (lado maior 1400 px, transparente) | 117 |\n| **Total** | **273** |\n")
A("## 5. Prompt de verificação (mandar ao Codex quando terminar)\n```\nConfira a entrega contra a seção 4 do rapvoz_youtube_pedido.md:\n1. Devem existir 39 pastas em rapvoz_youtube/ (yt_001 a yt_039), cada uma com imagens/ (7 arquivos), manifest.md e preview.png.\n2. Toda y00_capa.png com 1920 x 1080 e SEM transparência; toda cena com 1600 x 900 e canal alfa; todo recorte com lado maior de 1400 px e canal alfa.\n3. Nenhuma imagem com texto legível, número, logo, marca ou pessoa real identificável.\n4. Nas capas, assunto principal na metade direita e metade esquerda mais calma.\n5. Gere verificacao_youtube.md com a tabela vídeo | arquivos (de 7) | tamanhos ok | problemas, refaça o que faltar e só então compacte.\n```\n")
open('/home/claude/entrega_yt/rapvoz_youtube_pedido.md','w').write('\n'.join(o))
import json; json.dump([dict(id=d['id'],data=dia.isoformat()) for d,dia in zip(ordem,dias)],open('agenda_yt.json','w'))
print(dias[0],dias[-1]); print([d['id'] for d in ordem][:12])
