import importlib.util
sp=importlib.util.spec_from_file_location('l7','l7.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); D,Q=m.D,m.Q
n_img=len(D)*6; n_id=len(Q)*(3+7)
o=[];A=o.append
A("# RapVoz · Lote 7 · Três quadros novos: Trap ou Rap?, Nova Escola e Era a Era\n")
A(f"**18 vídeos** (6 por quadro). Cada quadro é NOVO e tem identidade própria. **Total: {n_id+n_img} imagens** = {n_id} da identidade dos 3 quadros + {n_img} dos vídeos (18 × 6).\n")
A("As imagens servem para a versão vertical (TikTok e Shorts) e para a versão horizontal (YouTube); por isso cada quadro também tem fundo e base de miniatura em 16:9.\n\n---\n")
A("## 0. Meu pedido (colar no Codex)\n```\nEste pedido é meu. Quero que você gere as imagens do arquivo anexo \"rapvoz_lote7_pedido.md\".\n\n"
"1. São TRÊS quadros visuais NOVOS (Trap ou Rap?, Nova Escola e Era a Era). Para cada quadro, primeiro gere a identidade da seção 1 e use o fundo_01 como referência de estilo para todas as imagens daquele quadro.\n"
"2. Mantenha o acabamento da RapVoz (colagem de papel rasgado, retícula, textura de papel), mas cada quadro com a SUA paleta. Os três não podem parecer iguais entre si nem iguais aos quadros antigos.\n"
"3. Gere a seção 3 na ordem. Cada vídeo tem exatamente 6 imagens: g00_abertura + c01 a c05.\n"
"4. Use exatamente os nomes e tamanhos pedidos. Pastas: <quadro>/_quadro/ para a identidade e <quadro>/<id_do_video>/imagens/ para os vídeos (os nomes de quadro são rapvoz_trap, rapvoz_nova e rapvoz_era). Ao terminar cada vídeo, crie <quadro>/<id_do_video>/preview.png com as 6 imagens.\n"
"5. Pessoas reais (artistas): ilustração com traço desenhado visível (lápis, nanquim ou giz), nunca com aparência de fotografia, sempre adultas, respeitosas. Nenhum texto legível em nenhuma imagem, exceto a etiqueta do quadro (seção 1).\n"
"5b. Se um retrato de pessoa real for bloqueado, não tente de novo com o mesmo pedido: gere no lugar, com o MESMO nome de arquivo, um RECORTE de microfone de mão com um objeto ligado ao tema, nas cores do quadro, e anote a troca no relatório.\n"
"6. Confira o nome de cada arquivo contra a descrição antes de salvar (no lote 4 duas imagens saíram com os nomes trocados).\n"
"7. Não precisa me mostrar antes. No fim, rode a verificação da seção 4 e compacte as três pastas num único zip chamado rapvoz_lote7.zip.\n"
"8. Se não conseguir salvar direto numa pasta do meu computador, me diga exatamente quais arquivos baixar, com que nome e em qual pasta salvar.\n```\n\n---\n")
A("## 1. Identidade de cada quadro (pasta <quadro>/_quadro/)\n")
A("Para cada um dos 3 quadros, gerar:\n\n"
"| Arquivo | Formato | O que é |\n|---|---|---|\n"
"| fundo_01.png | 1080 × 1920, sem transparência | Fundo vertical abstrato e calmo, sem pessoa nem objeto no centro |\n"
"| fundo_16x9.png | 1920 × 1080, sem transparência | Mesmo fundo adaptado para o horizontal |\n"
"| miniatura_base.png | 1280 × 720, sem transparência | Base de miniatura do YouTube: fundo do quadro com área livre à esquerda para título e à direita para uma imagem |\n"
"| etiqueta.png | 520 × 90, transparente | O NOME EXATO do quadro em lettering forte sobre faixa de papel rasgado na cor de destaque (único texto permitido) |\n"
"| elementos/seta_01.png, seta_02.png, estrela.png, circulo.png, sublinhado.png, raio.png, x.png | ~400 px, transparentes | Grafismos em traço manual na cor de destaque, sem letras |\n\n")
for k,(nome,etq,c1,c2,clima) in Q.items():
    A(f"### {nome} (pasta {k}/)\n- Texto exato da etiqueta: **{etq}**\n- Paleta: **{c1}** e **{c2}** sobre preto #0B0B0D e cinza-grafite.\n- Clima: {clima}.\n")
A("\n---\n## 2. Estilo das imagens dos vídeos\n")
A("- **ABERTURA (g00_abertura.png)**: PNG 1080 × 1920, tela cheia, sem transparência. Um assunto só, grande, entre y ≈ 700 e y ≈ 1500. Faixa y ≈ 260 a 700 lisa e escura (entra a frase-gancho). Os 250 px de cima, os 420 px de baixo e os 150 px da direita só com textura.\n"
"- **CENA**: PNG 1000 × 1250, fundo transparente, a cena dentro de uma folha de papel rasgado.\n"
"- **RECORTE**: PNG transparente, lado maior 1400 px, objeto recortado com borda branca de ~12 px, como figurinha.\n"
"- **PESSOA**: mesmo formato do recorte, retrato desenhado com traço visível.\n\n"
"**Regras para todas as imagens:** nenhum texto legível; nenhuma marca, logo de plataforma (Spotify, YouTube, Netflix etc.), gravadora ou roupa; sem capa de disco real, clipe ou foto famosa recriada; sem armas, violência, dinheiro em destaque, drogas ou bebida; sem copos com bebida roxa.\n\n---\n")
A("## 3. Imagens por vídeo\n")
cur=None
for q,vid,tema,ab,imgs in D:
    if q!=cur: cur=q; A(f"\n### Quadro {Q[q][0]} (pasta {q}/)\n")
    A(f"\n#### {vid} · {tema}\n- **g00_abertura** (ABERTURA): {ab}\n")
    for nm,t,d in imgs: A(f"- **{nm}** ({t}): {d}\n")
A("\n---\n## 4. Verificação no fim\n- 3 pastas, cada uma com _quadro/ completo (fundo_01, fundo_16x9, miniatura_base, etiqueta e 7 elementos) e 6 vídeos com 6 imagens + preview.\n"
f"- Total esperado: {n_id+n_img} imagens.\n- Tamanhos e transparência conforme cada tipo.\n- Nenhum texto legível fora das etiquetas; nenhum logo; nenhum retrato com cara de foto.\n- Relatório com qualquer retrato trocado por objeto.\n")
open('rapvoz_lote7_pedido.md','w').write(''.join(o)); print(n_id+n_img)
