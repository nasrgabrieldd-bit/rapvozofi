import importlib.util, collections
sp=importlib.util.spec_from_file_location('l4','l4.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); D=m.D
assert len(D)==15
for v,dt,te,g,ab,imgs in D:
    assert len(imgs)==5 and len(g.split())<=10,(v,g)
    assert len({i[0] for i in imgs})==5
out=[];A=out.append
A("# RapVoz · Lote 4 · Rap na Tela (cinema e séries): pedido de imagens\n")
A("Série de **15 vídeos** sobre rap no cinema e nas séries (8 brasileiros e 7 dos EUA), com cortes curtos e versão longa. Novo quadro visual: **Rap na Tela**.\n")
A("**Total: 91 imagens** = 1 fundo do quadro + 15 vídeos × 6 imagens.\n")
A("A frase-gancho de cada vídeo está aqui só para orientar a abertura: **ela não vai escrita na imagem**.\n\n---\n")
A("## 0. Meu pedido (colar no Codex)\n")
A("```\nEste pedido é meu. Quero que você gere as imagens do arquivo anexo \"rapvoz_lote4_pedido.md\".\n\n"
"1. É um quadro visual NOVO (Rap na Tela). Primeiro gere o fundo do quadro (seção 1.1) e use ele como referência de estilo para todas as outras imagens do lote.\n"
"2. REGRA MAIS IMPORTANTE: nada copiado dos filmes e séries. Nenhum pôster, cena, frame, figurino reconhecível, personagem de ficção, logo de estúdio ou de streaming, troféu real (Oscar, Globo de Ouro, Leão de Cannes) ou título. As imagens mostram só o mundo real ligado ao tema: sets, câmeras, salas de cinema, ruas, palcos, objetos e as pessoas reais desenhadas.\n"
"3. Gere a seção 3 na ordem (rv_tela_001 a rv_tela_015). Cada vídeo tem exatamente 6 imagens: g00_abertura + c01 a c05.\n"
"4. Use exatamente os nomes de arquivo e os tamanhos pedidos e salve em rapvoz_tela/<id_do_video>/imagens/. O fundo vai em rapvoz_tela/_quadro/fundo_01.png. Ao terminar cada vídeo, crie rapvoz_tela/<id_do_video>/preview.png com as 6 imagens.\n"
"5. Pessoas reais (artistas): ilustração com traço desenhado visível (lápis, nanquim ou giz), nunca com aparência de fotografia, sempre adultas. Nenhum texto legível em nenhuma imagem.\n"
"5b. Se um retrato de pessoa real for bloqueado, não tente de novo com o mesmo pedido: gere no lugar, com o MESMO nome de arquivo, um RECORTE de microfone de mão com um objeto ligado ao tema do vídeo, nas cores do quadro, e anote a troca no relatório.\n"
"6. Não precisa me mostrar antes. No fim, rode a verificação da seção 5 e compacte a pasta rapvoz_tela inteira num único zip chamado rapvoz_lote4.zip.\n"
"7. Se não conseguir salvar direto numa pasta do meu computador, me diga exatamente quais arquivos baixar, com que nome e em qual pasta salvar.\n```\n\n---\n")
A("## 1. Instruções de imagem\n")
A("### 1.1 Fundo do quadro (rapvoz_tela/_quadro/fundo_01.png)\n")
A("- PNG **1080 × 1920 px**, sem transparência.\n- Colagem editorial de papel rasgado com retícula e textura de papel, no mesmo acabamento dos outros quadros da RapVoz.\n"
"- Paleta do quadro: **amarelo-claquete #F2C230** e **vermelho-cinema #C8102E** sobre **preto #0B0B0D** e cinza-grafite. Clima de sala de cinema escura com a luz do projetor.\n"
"- Formas abstratas e calmas: faixas de película de filme em papel rasgado, feixe de luz de projetor, retícula. Nada de carro, pessoa ou objeto no centro: é só o fundo onde as outras imagens entram.\n")
A("### 1.2 Estilo das imagens dos vídeos\n")
A("- Mesma colagem de papel rasgado do fundo, com fotos P&B com retícula e manchas de amarelo e vermelho.\n"
"- Cenários reais do Brasil (São Paulo, Rio, Salvador) e dos EUA (Los Angeles, Nova York, Detroit, Atlanta), sem placas e sem letreiros.\n")
A("### ABERTURA (g00_abertura.png)\n")
A("- PNG **1080 × 1920 px**, tela cheia, **sem transparência**.\n"
"- **Um assunto só, grande e forte**, ocupando o centro e a parte de baixo (de **y ≈ 700 até y ≈ 1500**). Close, ângulo dramático, contraste alto, amarelo e vermelho saturados.\n"
"- **Faixa de cima mais calma** (y ≈ 260 a 700): área lisa e escura, sem detalhe importante (é onde entra a frase-gancho).\n"
"- Os **250 px de cima**, os **420 px de baixo** e os **150 px da direita** ficam cobertos pelos botões do app: só textura ali.\n")
A("### Outros tipos\n")
A("- **CENA**: PNG 1000 × 1250 px, fundo transparente, a cena dentro de uma folha de papel rasgado (bordas irregulares).\n"
"- **RECORTE**: PNG com fundo transparente, lado maior 1400 px, objeto recortado com borda branca de uns 12 px, como figurinha de papel.\n"
"- **RECORTE (pessoa real)**: mesmo formato, sempre desenho com traço visível, respeitoso, sem copiar fotos conhecidas.\n")
A("### Regras para todas as imagens\n")
A("1. **Nada dos filmes e séries**: sem pôster, cena, frame, figurino icônico, personagem de ficção, logo de estúdio/streaming, troféu real ou título; nada que recrie uma cena famosa.\n"
"2. Nenhum texto legível: nada de letras, números, placas, logos ou títulos.\n"
"3. Nenhuma marca registrada: sem logos de carro, gravadora, festival, rádio, roupa ou tênis.\n"
"4. Sem armas, violência, dinheiro em destaque ou drogas.\n"
"5. Pessoas privadas só como silhueta, de costas ou de longe.\n"
"6. Transparência real (canal alfa) em CENA e RECORTE.\n\n---\n")
A("## 2. Calendário\n")
A("| Data | ID | Tema |\n|---|---|---|")
for v,dt,te,g,ab,imgs in D: A(f"| {dt} | {v} | {te} |")
A("\n---\n")
A("## 3. Pedidos de imagem\n")
cont=collections.Counter({'FUNDO':1})
for v,dt,te,g,ab,imgs in D:
    A(f"### {v} · {dt} · {te}\n")
    A(f"- **Gancho (só referência, não escrever na imagem):** \"{g}\"\n- **Salvar em:** rapvoz_tela/{v}/imagens/\n")
    A("| Arquivo | Tipo | Descrição |\n|---|---|---|")
    A(f"| g00_abertura.png | ABERTURA | {ab} |"); cont['ABERTURA']+=1
    for f,t,dsc in imgs:
        A(f"| {f}.png | {'RECORTE (pessoa real)' if t=='PESSOA' else t} | {dsc} |"); cont[t]+=1
    A("")
TOT=sum(cont.values())
A("---\n\n## 4. Lista de conferência\n")
A(f"| Tipo | Quantidade |\n|---|---|\n| Fundo do quadro (1080×1920) | 1 |\n| ABERTURA (1080×1920, sem transparência) | {cont['ABERTURA']} |\n| CENA (1000×1250, transparente) | {cont['CENA']} |\n| RECORTE (objeto) | {cont['RECORTE']} |\n| RECORTE (pessoa real, desenho) | {cont['PESSOA']} |\n| **Total** | **{TOT}** |\n")
A("| Vídeo | Arquivos |\n|---|---|")
for v,dt,te,g,ab,imgs in D: A(f"| {v} | g00_abertura.png, "+", ".join(i[0]+'.png' for i in imgs)+" |")
A("\n## 5. Prompt de verificação (mandar ao Codex quando ele disser que terminou)\n")
A("```\nAntes de compactar, confira a entrega do Lote 4 (Rap na Tela) contra a seção 4 do arquivo rapvoz_lote4_pedido.md:\n\n"
f"1. Devem existir rapvoz_tela/_quadro/fundo_01.png e 15 pastas (rv_tela_001 a rv_tela_015), cada uma com imagens/ e preview.png. Total esperado: {TOT} imagens.\n"
"2. fundo_01.png e todo g00_abertura.png: 1080 x 1920 px, SEM transparência. CENA: 1000 x 1250 px com canal alfa. RECORTE: lado maior 1400 px com canal alfa.\n"
"3. Nenhuma imagem pode ter texto legível, número, logo, marca, nem pôster, cena, personagem, logo de estúdio/streaming ou troféu real dos filmes e séries. Sem armas, dinheiro em destaque ou drogas.\n"
"4. Pessoas reais só em desenho com traço visível, adultas, nunca com aparência de foto.\n"
"5. Gere verificacao_lote4.md com: vídeo | arquivos encontrados (de 6) | tamanhos corretos | problemas, e a lista de retratos trocados por objeto.\n"
"6. Se faltar algo ou houver imagem fora do padrão, gere de novo só esses arquivos e só então compacte o rapvoz_lote4.zip.\n```\n")
open('rapvoz_lote4_pedido.md','w',encoding='utf-8').write('\n'.join(out))
print(dict(cont),TOT)
