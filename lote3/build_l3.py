import importlib.util, collections
def load(f):
    sp=importlib.util.spec_from_file_location(f[:-3],f); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m.D
D=load('l3_a.py')+load('l3_b.py')+load('l3_c.py')
idx={d[0]:d for d in D}
PEND=__import__('importlib.util').util
PD=[]
for p in PD:
    if p['gancho']: assert len(p['gancho'].split())<=10,(p['vid'],p['gancho'])
    names=[i[0] for i in p['imgs']]; assert len(set(names))==len(names), p['vid']
def novos(p): return [i for i in p['imgs'] if i[0] not in p['existentes']]
assert len(D)==90 and len(idx)==90
for v,te,g,ab,imgs in D:
    assert len(imgs)==5, v
    assert len(g.split())<=10, (v,g)
    names=[i[0] for i in imgs]; assert len(set(names))==5, v

QNOME={'raiz':'Raiz','faixa':'Por trás da faixa','sabia':'Você sabia?','quebrada':'Quebrada que transforma','bronx':'Do Bronx pro mundo','mulheres':'Mulheres no mic'}
EST={'Raiz':'preto, papel de jornal, amarelo #FFD500, foto P&B com retícula, papel rasgado',
'Por trás da faixa':'caderno creme, vermelho #E93335, foto P&B, equipamento analógico de estúdio, papel rasgado',
'Você sabia?':'preto, verde #32E65A, foto P&B com retícula forte, papel rasgado, clima de revista de curiosidades',
'Quebrada que transforma':'muro cinza, foto P&B de bairro, papel rasgado azul #0057FF e laranja #FF7A00',
'Do Bronx pro mundo':'preto, vermelho #E53935, foto P&B dura com retícula, papel rasgado',
'Mulheres no mic':'roxo #7C3AED, rosa #FF2E88, papel amassado, retícula, luz de palco, giz colorido'}
ORDEM=[['faixa','quebrada','bronx'],['raiz','sabia','mulheres']]
HORAS=['13h','15h','18h']
cal=[]; dia=61
for n in range(31,46):
    for grupo in ORDEM:
        for h,q in zip(HORAS,grupo):
            cal.append((dia,h,f'rv_{q}_{n:03d}',q))
        dia+=1
assert len(cal)==90

out=[]
A=out.append
A("# RapVoz TikTok — Lote 3 (vídeos 181 a 270): pedido de imagens no formato 2.0\n")
A("Arquivo único para o Codex. Traz o texto **\"Meu pedido\"**, as **instruções de imagem** (com a **ABERTURA** em tela cheia), o **calendário** dos dias 61 a 90 e os **pedidos de imagem dos 90 vídeos novos**. No fim, a **lista de conferência** com a contagem exata e o **prompt de verificação**.\n")
A("**Total deste lote: 540 imagens novas** (90 vídeos × 6).\n")
A("Os roteiros, a checagem de 3 fontes e a narração eu faço antes da montagem; o Codex não precisa deles para gerar as imagens. A frase-gancho de cada vídeo aparece aqui só para orientar a composição da abertura: **ela não vai escrita na imagem**, eu coloco o texto na edição.\n\n---\n")

A("## 0. Meu pedido (colar no Codex)\n")
A("```\nEste pedido é meu. Quero que você execute as instruções do arquivo anexo \"rapvoz_lote3_pedido.md\".\n\n"
"1. Siga a seção \"1. Instruções de imagem\". Os arquivos fundo_01.png de cada quadro, que estou anexando, continuam sendo a referência de estilo. Mantenha o mesmo acabamento, recorte e transparência do lote anterior.\n"
"2. Como no lote 2, cada vídeo tem uma ABERTURA (g00_abertura.png), em tela cheia 1080 x 1920, sem transparência. Leia com atenção as regras dela na seção 1.\n"
"3. Gere a seção 3: os 90 vídeos novos, na ordem em que aparecem (do rv_faixa_031 ao rv_mulheres_045). Cada um tem exatamente 6 imagens: g00_abertura + c01 a c05.\n"
"4. Use exatamente os nomes de arquivo e os tamanhos pedidos e salve em rapvoz_videos/<id_do_video>/imagens/. Ao terminar cada vídeo, crie rapvoz_videos/<id_do_video>/manifest.md e um preview.png (prancha com as 6 imagens).\n"
"5. Pessoas reais (artistas): ilustração com traço desenhado visível (lápis, nanquim ou giz), nunca com aparência de fotografia. Isso é obrigatório. Nenhum texto legível em nenhuma imagem.\n"
"5b. Se um retrato de pessoa real for bloqueado (moderação de figura pública), não tente de novo com o mesmo pedido: gere no lugar, com o MESMO nome de arquivo, um RECORTE de microfone de mão com um objeto ligado ao tema do vídeo, nas cores do quadro, e anote a troca no manifest.md e no relatório de verificação.\n"
"6. Não precisa me mostrar cada vídeo antes de seguir: gere tudo em sequência. No fim, compacte a pasta rapvoz_videos inteira num único zip chamado rapvoz_lote3.zip.\n"
"7. Se precisar dividir, entregue em partes por dia de calendário: dias 61 a 70, 71 a 80 e 81 a 90. Não pule nenhum arquivo e não mude nomes.\n"
"8. Se não conseguir salvar direto numa pasta do meu computador, me diga exatamente quais arquivos baixar, com que nome e em qual pasta salvar.\n```\n\n---\n")

A("## 1. Instruções de imagem\n")
A("**Estilo.** O mesmo do lote anterior: colagem editorial de papel rasgado, recortes de jornal e revista, retícula, textura de papel, fita adesiva, contornos brancos de recorte. Use a paleta do quadro e o `fundo_01.png` do quadro como referência.\n")
A("| Quadro | Cores |\n|---|---|\n| Raiz | amarelo #FFD500 + preto |\n| Por trás da faixa | vermelho #E93335 + preto |\n| Você sabia? | verde #32E65A + preto |\n| Quebrada que transforma | azul #0057FF + laranja #FF7A00 |\n| Do Bronx pro mundo | vermelho #E53935 + preto |\n| Mulheres no mic | roxo #7C3AED + rosa #FF2E88 |\n")
A("### ABERTURA (g00_abertura.png)\n")
A("É o primeiro quadro do vídeo. A análise dos primeiros vídeos mostrou que a maioria das pessoas sai **no primeiro segundo**, então essa imagem precisa fazer o dedo parar de rolar.\n")
A("- **Formato:** PNG **1080 × 1920 px**, tela cheia, **sem transparência** (fundo preenchido até as bordas).\n"
"- **Um assunto só, grande e forte:** o objeto ou a cena descrita ocupa o centro e a parte de baixo, de **y ≈ 700 até y ≈ 1500**. Close, ângulo dramático (de baixo, de cima ou macro), contraste alto, cor do quadro bem saturada.\n"
"- **Faixa de cima mais calma:** de **y ≈ 260 até y ≈ 700**, deixe uma área mais lisa e escura (papel rasgado escuro, céu, parede, sombra), sem detalhe importante. É ali que eu coloco a frase-gancho em letras grandes.\n"
"- **Bordas:** os **250 px de cima**, os **420 px de baixo** e os **150 px da direita** ficam cobertos pelos botões do TikTok. Só textura e fundo ali, nada importante.\n"
"- **Sem texto, sem números, sem logos**, como todas as outras.\n"
"- **Com pessoa real:** pode ser retrato desenhado em close, sempre com traço visível (lápis, nanquim, giz), nunca aparência de foto.\n")
A("### Tipos que continuam iguais\n")
A("- **CENA**: PNG 1000 × 1250 px, fundo transparente, a cena dentro de uma folha de papel rasgado (bordas irregulares).\n"
"- **RECORTE**: PNG com fundo transparente, lado maior 1400 px, objeto recortado com borda branca de uns 12 px, como figurinha de papel.\n"
"- **RECORTE (pessoa real)**: mesmo formato do recorte, sempre desenho com traço visível (lápis, nanquim ou giz), nunca aparência de foto, respeitoso.\n")
A("### Regras que valem para todas as imagens\n")
A("1. Nenhum texto legível: nada de letras, números, placas, logos ou títulos. Onde houver papel escrito, use rabiscos ilegíveis.\n"
"2. Nenhuma marca registrada: sem gramofone do Grammy, sem logos de festival, gravadora, rede social, jogo ou marca de roupa e tênis (nem as três listras), sem capas de disco reais e sem reproduzir obras de grafiteiros reais.\n"
"3. Pessoas reais: só ilustração com traço desenhado visível. A ideia é o público reconhecer quem é, não fazer retrato fiel. Não copie fotos conhecidas. Sempre representar como adulto.\n"
"4. Pessoas privadas (público, crianças, familiares) aparecem só como silhueta, de costas ou de longe.\n"
"5. Transparência real (canal alfa) em CENA e RECORTE. Não use fundo branco ou xadrez desenhado.\n"
"6. Não precisa desenhar setas, círculos, coroas ou textos: isso entra na edição.\n"
"7. Retrato bloqueado por figura pública: troque por um recorte de objeto com o mesmo nome de arquivo (veja o item 5b do pedido) e siga em frente.\n")
A("**Onde salvar.** `rapvoz_videos/<id_do_video>/imagens/<nome_do_arquivo>.png` + `rapvoz_videos/<id_do_video>/manifest.md` + `rapvoz_videos/<id_do_video>/preview.png`.\n\n---\n")

A("## 2. Calendário (dias 61 a 90)\n")
A("Três vídeos por dia, sempre de quadros diferentes. Os Lotes 1 e 2 ocupam os dias 1 a 60; os dias 61 a 90 são dos 90 vídeos novos. As datas reais eu acerto na hora de agendar.\n")
A("| Dia | Hora | ID | Quadro | Tema |\n|---|---|---|---|---|")
for dia,h,v,q in cal: A(f"| {dia} | {h} | {v} | {QNOME[q]} | {idx[v][1]} |")
A("\n---\n")

A("## 3. Pedidos de imagem (90 vídeos novos)\n")
for dia,h,v,q in cal:
    _,tema,g,ab,imgs=idx[v]; Q=QNOME[q]
    A(f"### {v} — {tema}\n")
    A(f"- **Quadro:** {Q} · **Dia {dia}, {h}**\n- **Estilo:** igual ao fundo_01 do quadro {Q} ({EST[Q]}).\n- **Gancho (só referência, não escrever na imagem):** \"{g}\"\n- **Salvar em:** rapvoz_videos/{v}/imagens/\n")
    A("| Arquivo | Tipo | Descrição |\n|---|---|---|")
    A(f"| g00_abertura.png | ABERTURA | {ab} |")
    for f,t,dsc in imgs:
        tipo='RECORTE (pessoa real)' if t=='PESSOA' else t
        A(f"| {f}.png | {tipo} | {dsc} |")
    A("")
A("---\n")

A("## 4. Lista de conferência\n")
cont=collections.Counter()
for v,te,g,ab,imgs in D:
    cont['ABERTURA']+=1
    for f,t,dsc in imgs: cont[t]+=1
for p in PD:
    if p['abertura']: cont['ABERTURA']+=1
    for f,t,dsc in novos(p): cont[t]+=1
A(f"Imagens novas a gerar:\n\n| Tipo | Quantidade |\n|---|---|\n| ABERTURA (1080×1920, sem transparência) | {cont['ABERTURA']} |\n| CENA (1000×1250, transparente) | {cont['CENA']} |\n| RECORTE (objeto) | {cont['RECORTE']} |\n| RECORTE (pessoa real, desenho) | {cont['PESSOA']} |\n| **Total** | **{sum(cont.values())}** |\n")
A("**Por vídeo:**\n")
A("| Vídeo | Imagens | Arquivos |\n|---|---|---|")
for dia,h,v,q in cal:
    names=['g00_abertura']+[i[0] for i in idx[v][4]]
    A(f"| {v} | 6 | {', '.join(n+'.png' for n in names)} |")
A(f"| **Total** | **{6*len(D)}** | 90 pastas × 6 imagens |\n")
TOT=sum(cont.values())
A("## 5. Prompt de verificação (mandar ao Codex quando ele disser que terminou)\n")
A("```\nAntes de compactar, confira a entrega do Lote 3 da RapVoz contra a seção 4 do arquivo rapvoz_lote3_pedido.md:\n\n"
"1. Devem existir 90 pastas em rapvoz_videos/ (do rv_faixa_031 ao rv_mulheres_045), cada uma com a subpasta imagens/, um manifest.md e um preview.png.\n"
"2. Cada pasta deve ter os 6 arquivos da seção 4. Imagens novas esperadas: "+str(TOT)+" ("+str(cont['ABERTURA'])+" aberturas, "+str(cont['CENA'])+" cenas, "+str(cont['RECORTE'])+" recortes de objeto e "+str(cont['PESSOA'])+" recortes de pessoa real).\n"
"3. Todo g00_abertura.png deve ter 1080 x 1920 px e NÃO pode ter transparência. Toda CENA deve ter 1000 x 1250 px com canal alfa. Todo RECORTE deve ter o lado maior com 1400 px e canal alfa.\n"
"4. Nenhuma imagem pode ter texto legível, número, logo ou marca. Pessoas reais só em desenho com traço visível, nunca com aparência de foto, e sempre adultas.\n"
"5. Nas aberturas, a faixa de y 260 a 700 deve estar mais calma e escura (sem nada importante), e o assunto principal deve ocupar o centro e a parte de baixo.\n"
"6. Gere um relatório verificacao_lote3.md com uma tabela: vídeo | arquivos encontrados (de quantos esperados) | tamanhos corretos (sim/não) | problemas. No fim, o total de imagens encontradas, a lista de tudo que faltou ou está fora do padrão e a lista de retratos trocados por objeto por bloqueio de figura pública.\n"
"7. Se faltar algo ou houver imagem fora do padrão, gere de novo só esses arquivos, rode a conferência outra vez e só então compacte o rapvoz_lote3.zip.\n```\n")
A("---\n\n## 6. Regras de montagem deste lote (para mim, não é para o Codex)\n")
A("- **Abertura (0 a 3 s):** g00_abertura em tela cheia com zoom lento; frase-gancho grande no centro da faixa de cima (Anton, até ~9 palavras, legível em menos de 1 s); voz entra em 0,1 s, sem pausa na primeira frase; batida boom bap própria por baixo da voz; transição com scratch para a primeira cena.\n"
"- **Legenda:** blocos por sentido (terminam em pontuação, nunca em artigo, preposição ou \"que\"); no máximo 2 linhas equilibradas; nenhuma viúva; sem separar nome próprio, data ou título entre aspas; caixa centralizada na tela (x = 540), largura até 780 px.\n"
"- **Roteiro:** checagem de 3 fontes antes de narrar; se a checagem mudar um fato do gancho, eu ajusto a frase (ela não está na imagem). Vídeos acima de 1 minuto. Sem pedir para seguir e sem tela de fontes (fontes na legenda do post).\n"
"- **Depois de 2 semanas no ar:** puxar retenção e fontes de tráfego e ajustar a abertura antes de montar a segunda metade.\n")
open('rapvoz_lote3_pedido.md','w',encoding='utf-8').write('\n'.join(out))
print(dict(cont), sum(cont.values()))
