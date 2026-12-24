# spec.json do LONGO 16:9 (1920x1080)

Arquivos de cada longo (pasta /home/claude/longos/LN):
- `roteiro.json`: lista de capítulos `{cap, pars, cenas}`; `cenas[i]` = tags da cena do parágrafo i, tiradas do roteiro: CODEX (imagem Lx_n), BANCO (busca Pexels), PRINT (matéria), GRÁFICO (mapa, linha do tempo, contador...), FICHA.
- `tempos.json`: `pars[]` com `cap` (índice do capítulo), `p` (índice do parágrafo no capítulo), `ini`, `fim`, `words[].w/ini`.
- /home/claude/longos/bq_longos.json: lista [id, busca] dos clipes de banco (ex.: ["L1_3", "crowd concert hands up slow motion"]); o arquivo do clipe será `vid:lg_L1_3`.
- Imagens do Codex: `img:L1_7` (arquivo assets/img/L1_7.jpg, 1920x1080).

Motor: /home/claude/longos/plano_spec_h.py (leia). Formato:
```json
{"cenas": [
 {"c": 0, "p": 0, "bg": "img:L1_1", "els": [{"k": "big", "t": "12 ANOS|SEM INÉDITAS", "w": "doze", "x": "L", "y": 200, "size": 130, "hi": ["12"]}]},
 {"c": 0, "p": 1, "bg": "dados", "tr": "flash", "els": [{"k": "num", "a": 0, "b": 12, "suf": " ANOS", "w": "doze", "x": "L", "y": 300}]},
 {"c": 0, "p": 2, "bg": "vid:lg_L1_3", "els": [{"k": "lower", "t": "SÃO PAULO · 2014", "s": "show de lançamento", "w": "show", "x": 120, "y": 760}]}
]}
```
Regras:
- Uma cena por parágrafo, na ordem: todos os pares (c, p) de tempos.json, sem pular. A 1ª é c=0, p=0.
- Fundo (`bg`): siga a tag CODEX/BANCO do parágrafo quando existir (CODEX Lx_n → `img:Lx_n`; BANCO → o clipe de bq_longos com busca mais parecida → `vid:lg_Lx_k`). GRÁFICO/FICHA/PRINT → `dados` (fundo de blobs roxo/rosa) com os elementos que desenham o gráfico. Sem tag: repita uma imagem ou clipe coerente, ou use `dados`. Nunca 3 fundos iguais seguidos.
- Transições `tr`: whip, flash, cor, up (alterne; use iris/glitch raramente na virada de capítulo).
- Elementos (até 3 por cena), `w` = começo de uma palavra (minúsculo, com acento, como em words[].w) DESTE parágrafo:
  - `big`: título Anton, `t` com `|` (até 3 linhas, ~16 caracteres por linha), `x` "L" (x=120) ou "R" (x=1000), `y` 150–600, `size` 100–150, `hi` = palavras em rosa.
  - `tag`: etiqueta curta. `mono`: data/lugar ("SÃO PAULO · 1988"). `lower`: tarja de nome/lugar com `t` e `s`, y 760.
  - `card`: cartão creme com `t` (título, ex. nome de disco/evento) e `s`. `pills`: até 4 itens [[texto, palavra]].
  - `num`: contador (`a`, `b`, `pre`, `suf`) só com números ditos. `stamp`: carimbo de 1–2 palavras, `y` ~540, `x` "R" ou "L".
  - `notif`: notificação de celular (`t`, `s`). `print`: só se houver o arquivo assets/img/prints/<t>.png (ainda não há — NÃO use print por enquanto; no lugar, use `tag` com o nome do veículo + `card` com a manchete resumida em poucas palavras, sem copiar a matéria).
- Texto na metade em que a imagem é mais calma (em geral L). Nada abaixo de y 830 (legenda) exceto `lower` (y 760). Nada acima de y 140.
- Gancho dos capítulos: no 1º parágrafo de cada capítulo, um `big` com o título do capítulo ou a pergunta principal.
- Só fatos ditos na fala; nada de letra de música, logo ou marca.
Valide: JSON; todos os (c,p) em ordem; todo `w` existe no parágrafo; ids `img:` existem em roteiro (CODEX) e `vid:` em bq_longos.
