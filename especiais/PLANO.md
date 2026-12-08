# Especiais RapVoz — lote 1 (aprovado pelo usuário em 30/11/2026)
8 especiais, seg/qua/sex/dom às 15h, de 7/12 a 20/12. Motor: lemo-opuscar (node + playwright).
Quadros: 97 Transit Map = Linha do Rap | 32 Silkscreen = Destino Rap | 29 Halftone Dossier = Mito ou Fato? | 17 Sketchnote = Caderno do Rap (fatos/história/notícias, NUNCA tom de ensinar).
Agenda proposta (temas a confirmar com pesquisa tripla, sem repetir os longos):
- seg 7/12  Linha do Rap #1 — rap nacional em estações (1988 Cultura de Rua → 2026)
- qua 9/12  Destino Rap #1 — São Paulo do hip-hop (São Bento, Praça Roosevelt, 24 de Maio...)
- sex 11/12 Mito ou Fato? #1 — "Rapper's Delight foi o primeiro rap gravado?" (King Tim III, Fatback, 1979)
- dom 13/12 Caderno do Rap #1 — o hip-hop nas leis e nas escolas em 2026 (decreto 2023, PL 3839, H2E)
- seg 14/12 Linha do Rap #2 — hip-hop mundial 1973 → 2026
- qua 16/12 Destino Rap #2 — Nova York do hip-hop (Sedgwick, Lincoln Center, Queensbridge, Hollis)
- sex 18/12 Mito ou Fato? #2 — "Grafite é crime no Brasil?" (Lei 12.408/2011: grafite autorizado não é crime; pichação continua sendo)
- dom 20/12 Caderno do Rap #2 — a definir
Regras: Bambaataa NÃO é citado (pedido do usuário). Sem falar mal de ninguém; fontes nos créditos da descrição, não na tela.
Fluxo: roteiro + checagem → montar no motor → prompt Codex (se precisar de imagem) → prompt das miniaturas → programar junto com os longos.

Imagens: pedido em /home/claude/entrega_esp/rapvoz_especiais_pedido.md (24 imgs: esp_02 e esp_06 serigrafia 6 cores; esp_03 e esp_07 objetos P&B para retícula). Linha e Caderno não usam imagem. Miniaturas saem de quadros do próprio vídeo.
Render: PAUSADO até as imagens do Codex chegarem (lembrete de checagem desligado).

esp_01 Linha do Rap #1: roteiro e checagem prontos (especiais/esp_01/roteiro.md e roteiro.json), narração 148 s, filme em lemo-opuscar/films/esp_01 (transit-map), mix em especiais/esp_01/out/mix.wav. Rechecar PL 3839 no Senado antes de publicar.

## Revisão 08/12/2026 (aprovada pelo usuário: troca de temas por repetição com os longos)
Os temas de 30/11 repetiam longos agendados (yt_003, yt_017, yt_028, yt_029, yt_031) e o esp_01. Novos temas, 4 por semana às 15h:
- esp_02 · sex 11/12 · Mito ou Fato? #1 — ferramentas do rap (Technics, 12", rótulos, Mr. Magic) — motor: rv/dossie.py, imagens codex/esp_03 — PRONTO
- esp_03 · dom 13/12 · Linha do Rap #2 — trap brasileiro (Atlanta → Rock in Rio Lisboa 2026) — motor: lemo transit-map (build_linha.py) — render
- esp_04 · seg 14/12 · Caderno do Rap #1 — rap do Nordeste (Legião Hip Hop, Faces do Subúrbio, Clã Nordestino, Rapadura, Don L) — motor: rv/caderno.py — PRONTO
- esp_05 · qua 16/12 · Mito ou Fato? #2 — grafite brasileiro (Vallauri, Dia do Grafite, Tate, Kelburn, Kobra/Guinness) — imagens codex/esp_07 — render
- esp_06 · sex 18/12 · Linha do Rap #3 — rap carioca (1993 → BK' no estádio 2026) — render
- esp_07 · dom 20/12 · Caderno do Rap #2 — o rap em 2026 (retrospectiva; usar Retrospectiva Spotify 2026, Grammy Latino 2026; evitar repetir esp_03/esp_06) — a fazer
Destino Rap pausado até o Codex fazer cidades novas (imagens SP/NY repetem os longos).
