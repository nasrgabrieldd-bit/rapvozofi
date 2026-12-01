# Pedido v2 (complementar) das imagens dos longos: só o que falta, conforme as imagens do Lote 1.
import json, sys
sys.path.insert(0,'/home/claude/rapvoz_lote/yt'); import yt_temas as t
D={d['id']:d for d in t.D}
M=json.load(open('/home/claude/rapvoz_lote/yt/mapa_imgs.json'))
old=open('/home/claude/entrega_yt/rapvoz_youtube_pedido.md').read()
instr=old[old.index('## 1. Instruções de imagem'):old.index('## 2. Calendário')]
EXTRA={
'yt_006':(['Estúdio de gravação simples dos anos 90 com mesa de som e microfone, sem pessoas.','Avenida paulistana à noite com faróis borrados e prédios em silhueta.','Gravação de cena de filme numa laje de periferia, equipe fictícia de costas.'],['Disco de vinil com selo liso.','Caderno de rimas em espiral fechado.','Bilhete de cinema genérico sem texto.']),
'yt_007':(['Estúdio de gravação com pandeiro e microfone lado a lado.','Estúdio de rádio com microfone antigo e fones, sem pessoas.','Quadra de escola de samba com bandeiras lisas e bateria fictícia de costas.'],['Pandeiro.','Microfone de rádio antigo.','Disco de vinil com selo liso.']),
'yt_010':(['Trem metropolitano passando por bairro de periferia ao entardecer.','Roda de batalha de rima num bar, MCs fictícios de costas, luz amarela.','Muro com grafite abstrato (só formas) molhado de chuva.'],['Cartão de transporte genérico sem texto.','Microfone com fio enrolado.','Xícara de café de padaria.']),
'yt_011':(['Estúdio de TV dos anos 90 com câmeras e plateia fictícia de costas.','Ladeira do Rio com casarões e bonde amarelo ao fundo.','Biblioteca escolar com estantes e mesa de estudo.'],['Fita cassete sem etiqueta.','Livro fechado com marcador.','Caneta tinteiro.']),
'yt_012':(['Estúdio de gravação escuro com luz azul e piano.','Salvador vista da Cidade Baixa, com o elevador antigo ao fundo.','Palco de festival com luzes azuis e plateia fictícia de costas.'],['Teclado elétrico antigo.','Vela acesa num castiçal.','Pilha de discos de vinil sem capa.']),
'yt_013':(['Estúdio de rádio dos anos 90 com toca-fitas e microfone, sem pessoas.'],[]),
'yt_014':(['Rua de Compton com casas baixas e palmeiras ao entardecer.'],[]),
'yt_015':(['Fábrica de automóveis antiga de Detroit vista de fora, chaminés e neve.','Casa móvel num estacionamento no inverno.','Estúdio de gravação com cabine de voz iluminada.'],['Microfone de mão.','Par de luvas de trabalho.','Rolo de filme 35 mm.']),
'yt_017':(['Festa de quadra no Bronx dos anos 70 com caixas de som, público fictício de costas.','Oficina com jovens fictícios de costas aprendendo em toca-discos.','Vagão de metrô com grafite abstrato (só formas) parado na estação.'],['Caixa de som grande antiga.','Microfone de mão com fio.','Tênis de cano alto sem marca.']),
'yt_019':(['Plateia de cerimônia em silhueta com holofotes cruzados.','Estúdio de gravação com troféus genéricos numa prateleira.','Sala de imprensa com microfones sobre uma mesa.'],['Holofote de palco.','Microfone de imprensa.','Disco dourado genérico emoldurado, sem texto.']),
'yt_024':(['Loja de rua com camisetas na vitrine, sem letreiro legível.','Escritório com computador e caixas de envio empilhadas.','Show com público fictício de costas e palco iluminado.'],['Camiseta dobrada lisa.','Etiqueta de roupa em branco.','Máquina de costura.']),
'yt_031':(['Rua de Queens com trem elevado ao fundo, anos 80.','Estúdio de programa musical de TV dos anos 80 com luzes e câmeras.','Loja de tênis dos anos 80 com prateleiras (sem marcas).'],['Tênis branco de cano baixo sem cadarço e sem marca.','Toca-fitas boombox.','Óculos escuros.']),
'yt_034':(['Estádio à noite visto de fora com luzes acesas.','Palco sendo montado no gramado por equipe fictícia de costas.','Arquibancada em silhueta com luzes de celular acesas.'],['Estatueta abstrata de premiação sem marca.','Fone de retorno de palco.','Ingresso genérico sem texto.']),
}
PRONTOS={'yt_002':'publicado em 02/12 (já agendado)','yt_028':'publicado em 03/12 (já agendado)'}
ESCRITOS={'yt_008','yt_021','yt_003','yt_001','yt_029'}
L=[]; tot=0; tab=[]
for data,vid,q,nb,n,tit in M:
    d=D[vid]
    if vid in PRONTOS:
        tab.append(f'| {data[8:]}/{data[5:7]} | {vid} | {tit} | {n} | pronto | 0 |'); continue
    pics=[('y00_capa','CAPA',d['capa'])]
    cenas=d['cenas']; recs=d['recs']; ec,er=EXTRA.get(vid,([],[]))
    if n>=17:
        pics+= [(f'y0{i+1}_cena','CENA LARGA',c) for i,c in enumerate(cenas)]
    else:
        pics+= [(f'y0{i+1}_cena','CENA LARGA',c) for i,c in enumerate(cenas)]
        pics+= [(f'y0{i+4}_recorte','RECORTE',c) for i,c in enumerate(recs)]
        k=7
        for c in ec: pics.append((f'y{k:02d}_cena','CENA LARGA',c)); k+=1
    tot+=len(pics)
    st='roteiro pronto' if vid in ESCRITOS else 'roteiro depois'
    tab.append(f'| {data[8:]}/{data[5:7]} | {vid} | {tit} | {n} | {st} | {len(pics)} |')
    L.append(f'### {vid} · {data[8:]}/{data[5:7]} · {tit}\nQuadro: {q} · já temos {n} imagens do Lote 1 · **pedir {len(pics)}**\n')
    for nome,tipo,desc in pics: L.append(f'- `{nome}.png` ({tipo}): {desc}')
    L.append('')
head=f'''# RapVoz YouTube · pedido de imagens COMPLEMENTARES (v2)

**Este arquivo substitui o pedido anterior dos longos** (`rapvoz_youtube_pedido.md`, de 273 imagens). Agora cada vídeo usa primeiro as imagens que já existem do Lote 1 e só pede o que falta: a capa da miniatura e as cenas dos fatos novos que o Reel não mostrava. Vídeos com poucas imagens no Lote 1 pedem mais.

**Total: {tot} imagens** para 37 vídeos (os 2 primeiros já estão prontos e agendados).

---

## 0. Meu pedido (colar no Codex)

```
Este pedido é meu. Quero que você execute as instruções do arquivo anexo "rapvoz_youtube_pedido_v2.md". Ele substitui o pedido anterior dos vídeos longos do YouTube.

1. Siga a seção "1. Instruções de imagem". Os arquivos fundo_01.png de cada quadro, que estou anexando, continuam sendo a referência de estilo (colagem de papel rasgado, retícula, P&B com a cor do quadro).
2. Este lote é HORIZONTAL (16:9) e tem três tipos: CAPA (1920 x 1080, sem transparência), CENA LARGA (1600 x 900, com transparência) e RECORTE (lado maior 1400 px, com transparência).
3. Gere os vídeos NA ORDEM da seção 3 (eles estão na ordem em que vão ao ar). Cada vídeo tem a sua própria lista de arquivos: gere exatamente esses, com esses nomes.
4. Salve em rapvoz_youtube/<id_do_video>/imagens/. Ao terminar cada vídeo, crie rapvoz_youtube/<id_do_video>/manifest.md e um preview.png com as imagens dele.
5. Pessoas reais: nenhum retrato de ninguém. Pessoas que aparecerem são fictícias, de costas, em silhueta ou de longe. Nenhum texto legível, número, logo ou marca em nenhuma imagem.
6. Não precisa me mostrar cada vídeo antes de seguir. Entregue em 3 zips, nesta ordem, assim que cada parte ficar pronta: parte 1 = os 6 primeiros vídeos da lista; parte 2 = os 12 seguintes; parte 3 = o resto. Nomes: rapvoz_youtube_p1.zip, rapvoz_youtube_p2.zip, rapvoz_youtube_p3.zip.
7. Se não conseguir salvar direto numa pasta do meu computador, me diga exatamente quais arquivos baixar, com que nome e em qual pasta salvar.
```

---

'''
mapa='## 2. Mapa: o que já temos e o que falta\n\n| Data | Vídeo | Tema | Imagens do Lote 1 | Situação | Pedir |\n|---|---|---|---|---|---|\n'+'\n'.join(tab)+'\n\nRegra: um longo de 5 minutos usa umas 18 imagens diferentes. Com 17 ou mais do Lote 1, peço só a capa e 3 cenas dos fatos novos. Com 11 ou 12, peço também 3 recortes (e 1 cena extra quando são 11). Com só 6, peço 9 imagens novas além da capa.\n\n---\n\n## 3. Pedidos por vídeo (na ordem em que vão ao ar)\n\n'
open('/home/claude/entrega_yt/rapvoz_youtube_pedido_v2.md','w').write(head+instr+'---\n\n'+mapa+'\n'.join(L))
print('total',tot)
