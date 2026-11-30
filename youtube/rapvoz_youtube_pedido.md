# RapVoz YouTube — Lote de vídeos longos (39 vídeos, 16:9): pedido de imagens

Arquivo para o Codex. São **39 vídeos horizontais de 4 a 5 minutos**, que aprofundam temas que já saíram nos Reels. Cada vídeo reaproveita as imagens que já existem dos Reels de base e precisa de **7 imagens novas**: 1 base de miniatura, 3 cenas largas e 3 recortes. **Total: 273 imagens novas.**

Os roteiros, a checagem de 3 fontes e a narração eu faço depois. As frases e títulos não vão escritos nas imagens: eu coloco o texto na edição.

---

## 0. Meu pedido (colar no Codex)

```
Este pedido é meu. Quero que você execute as instruções do arquivo anexo "rapvoz_youtube_pedido.md".

1. Siga a seção "1. Instruções de imagem". Os arquivos fundo_01.png de cada quadro, que estou anexando, continuam sendo a referência de estilo (colagem de papel rasgado, retícula, P&B com a cor do quadro).
2. Este lote é HORIZONTAL (16:9) e tem três tipos: CAPA (1920 x 1080, sem transparência), CENA LARGA (1600 x 900, com transparência) e RECORTE (lado maior 1400 px, com transparência). Leia as regras de cada um.
3. Gere os 39 vídeos na ordem da seção 3 (do yt_001 ao yt_039). Cada um tem exatamente 7 imagens: y00_capa, y01 a y03 (cenas largas) e y04 a y06 (recortes).
4. Use exatamente os nomes e tamanhos pedidos e salve em rapvoz_youtube/<id_do_video>/imagens/. Ao terminar cada vídeo, crie rapvoz_youtube/<id_do_video>/manifest.md e um preview.png com as 7 imagens.
5. Pessoas reais: este lote não pede retrato de ninguém. Pessoas que aparecerem são fictícias, de costas, em silhueta ou de longe. Nenhum texto legível, número, logo ou marca em nenhuma imagem.
6. Não precisa me mostrar cada vídeo antes de seguir. No fim, compacte rapvoz_youtube num zip chamado rapvoz_youtube.zip. Se precisar dividir, entregue em 3 partes: yt_001 a yt_013, yt_014 a yt_026 e yt_027 a yt_039.
7. Se não conseguir salvar direto numa pasta do meu computador, me diga exatamente quais arquivos baixar, com que nome e em qual pasta salvar.
```

---

## 1. Instruções de imagem

**Estilo:** o mesmo dos Reels (colagem editorial de papel rasgado, recortes, retícula, textura de papel, fita adesiva), na paleta do quadro de cada vídeo, usando o `fundo_01.png` do quadro como referência.

| Quadro | Cores |
|---|---|
| Raiz | preto, papel de jornal, amarelo #FFD500, foto P&B com retícula, papel rasgado |
| Por trás da faixa | caderno creme, vermelho #E93335, foto P&B, equipamento analógico de estúdio, papel rasgado |
| Do Bronx pro mundo | preto, vermelho #E53935, foto P&B dura com retícula, papel rasgado |
| Mulheres no mic | roxo #7C3AED, rosa #FF2E88, papel amassado, retícula, luz de palco, giz colorido |
| Quebrada que transforma | muro cinza, foto P&B de bairro, papel rasgado azul #0057FF e laranja #FF7A00 |
| Você sabia? | preto, verde #32E65A, foto P&B com retícula forte, papel rasgado |

### CAPA (y00_capa.png) — base da miniatura do YouTube
- PNG **1920 × 1080**, tela cheia, **sem transparência**.
- **Assunto grande e forte na metade DIREITA** (x ≈ 900 a 1820), contraste alto, cor do quadro bem saturada.
- **Metade ESQUERDA mais calma e escura** (x 0 a 900): é onde eu escrevo o título grande.
- **Canto inferior direito** (x > 1600, y > 900) sem nada importante: o YouTube cobre com a duração do vídeo.
- Sem texto, número, logo ou rosto de pessoa real.

### CENA LARGA (y01 a y03)
- PNG **1600 × 900**, fundo transparente, a cena dentro de uma folha de papel rasgado horizontal (bordas irregulares).
- Pessoas só fictícias, de costas, em silhueta ou de longe.

### RECORTE (y04 a y06)
- PNG com fundo transparente, lado maior **1400 px**, objeto recortado com borda branca de ~12 px, como figurinha de papel.

### Regras para todas
1. Nenhum texto legível, número, placa, logo, capa de disco real ou marca (nem gramofone do Grammy, nem estatueta do Oscar, nem anéis olímpicos).
2. Nenhuma pessoa real identificável. Crianças e público só de costas ou de longe.
3. Transparência real (canal alfa) em CENA LARGA e RECORTE.
4. Não desenhe setas, títulos ou molduras de texto: isso entra na edição.

**Onde salvar:** `rapvoz_youtube/<id>/imagens/<arquivo>.png` + `manifest.md` + `preview.png`.

---

## 2. Calendário (terça, quinta e sábado, 19h)

| Data | ID | Quadro | Título provisório |
|---|---|---|---|
| ter 15/12/2026 | yt_002 | Por trás da faixa | Diário de um Detento e Negro Drama: as histórias por trás de dois clássicos |
| qui 17/12/2026 | yt_028 | Do Bronx pro mundo | 11 de agosto de 1973: a festa que criou o hip-hop |
| sáb 19/12/2026 | yt_008 | Por trás da faixa | Emicida e AmarElo: Belchior, Ismália e Principia |
| ter 22/12/2026 | yt_021 | Quebrada que transforma | CUFA e AfroReggae: o hip-hop que transformou o Rio |
| qui 24/12/2026 | yt_003 | Raiz | Estação São Bento: onde o hip-hop paulistano nasceu |
| sáb 26/12/2026 | yt_001 | Raiz | Racionais MC's: do Consciência Black ao Sobrevivendo no Inferno |
| ter 29/12/2026 | yt_010 | Por trás da faixa | Criolo e Não Existe Amor em SP |
| qui 31/12/2026 | yt_029 | Do Bronx pro mundo | Rapper's Delight e Sylvia Robinson: o primeiro hit do rap |
| sáb 02/01/2027 | yt_022 | Quebrada que transforma | Batalhas de rima: Santa Cruz, Aldeia, Duelo de MCs e o freestyle |
| ter 05/01/2027 | yt_035 | Mulheres no mic | Pioneiras do rap brasileiro: Sharylaine, Dina Di, Nega Gizza e Negra Li |
| qui 07/01/2027 | yt_023 | Quebrada que transforma | Saraus e slams: a poesia que nasceu no bar e na praça |
| sáb 09/01/2027 | yt_016 | Você sabia? | Rap, MC, hip-hop: de onde vêm essas palavras |
| ter 12/01/2027 | yt_009 | Por trás da faixa | Emicida antes de AmarElo: Passarinhos, Boa Esperança e Mandume |
| qui 14/01/2027 | yt_011 | Por trás da faixa | Gabriel o Pensador: o rap que fez perguntas ao Brasil |
| sáb 16/01/2027 | yt_030 | Do Bronx pro mundo | Grandmaster Flash: The Message e o Hall da Fama do Rock |
| ter 19/01/2027 | yt_036 | Mulheres no mic | Rainhas do rap americano: MC Lyte, Queen Latifah e Salt-N-Pepa |
| qui 21/01/2027 | yt_024 | Quebrada que transforma | LAB Fantasma: como uma camiseta virou empresa |
| sáb 23/01/2027 | yt_017 | Você sabia? | Os elementos do hip-hop e a Zulu Nation |
| ter 26/01/2027 | yt_004 | Raiz | Antes do rap nacional: bailes black, rádio e o primeiro disco |
| qui 28/01/2027 | yt_012 | Por trás da faixa | Baco Exu do Blues: Bluesman e o prêmio em Cannes |
| sáb 30/01/2027 | yt_031 | Do Bronx pro mundo | Run-DMC: o dia em que o rap derrubou o muro do rock |
| ter 02/02/2027 | yt_037 | Mulheres no mic | Lauryn Hill e Missy Elliott: duas mulheres que mudaram o rap |
| qui 04/02/2027 | yt_025 | Quebrada que transforma | Rap além do eixo: GOG em Brasília e Brô MC's em Dourados |
| sáb 06/02/2027 | yt_018 | Você sabia? | Como nasce uma batida: sample, scratch, beatbox, boom bap e trap |
| ter 09/02/2027 | yt_005 | Raiz | As posses e a Casa do Hip Hop: quando o hip-hop virou escola |
| qui 11/02/2027 | yt_013 | Por trás da faixa | Dear Mama e Juicy: dois clássicos dos anos 90 |
| sáb 13/02/2027 | yt_032 | Do Bronx pro mundo | Breaking: do papelão no Bronx às Olimpíadas |
| ter 16/02/2027 | yt_038 | Mulheres no mic | Cardi B e Doechii: as mulheres no topo do Grammy de rap |
| qui 18/02/2027 | yt_026 | Quebrada que transforma | Rappers que investiram na quebrada: Nipsey Hussle, Chance the Rapper e Jay-Z |
| sáb 20/02/2027 | yt_019 | Você sabia? | Rap no Grammy: do boicote de 1989 aos recordes |
| ter 23/02/2027 | yt_006 | Raiz | Sabotage: o rap que entrou no cinema |
| qui 25/02/2027 | yt_014 | Por trás da faixa | Kendrick Lamar: Alright, DAMN. e o Pulitzer |
| sáb 27/02/2027 | yt_033 | Do Bronx pro mundo | Os filmes e a TV que espalharam o hip-hop: Wild Style, Beat Street e Yo! MTV Raps |
| ter 02/03/2027 | yt_039 | Mulheres no mic | Nova geração: Flora Matos, Tássia Reis, Drik Barbosa e Tasha & Tracie |
| qui 04/03/2027 | yt_027 | Quebrada que transforma | Hip-hop que salva vidas: Hip Hop Public Health e Nas em Harvard |
| sáb 06/03/2027 | yt_020 | Você sabia? | O rap ganhou os palcos: Broadway, Kennedy Center e o Hall da Fama dos Compositores |
| ter 09/03/2027 | yt_007 | Raiz | Rappin' Hood e o samba no rap |
| qui 11/03/2027 | yt_015 | Por trás da faixa | Lose Yourself: como o rap chegou ao Oscar |
| sáb 13/03/2027 | yt_034 | Do Bronx pro mundo | Super Bowl 2022: o hip-hop no maior palco dos EUA |

---
## 3. Pedidos de imagem (39 vídeos)

### yt_001 — Racionais MC's: do Consciência Black ao Sobrevivendo no Inferno
- **Quadro:** Raiz · **Estilo:** igual ao fundo_01 do quadro Raiz (preto, papel de jornal, amarelo #FFD500, foto P&B com retícula, papel rasgado).
- **Salvar em:** rapvoz_youtube/yt_001/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Quatro discos de vinil em leque sobre um muro de periferia ao entardecer, luz amarela vindo de trás, sem capas reais (rótulos lisos). |
| y01_cena.png | CENA LARGA 1600×900 | Rua de periferia paulistana no fim dos anos 80, sobrados de bloco, fios, jovens fictícios de costas andando. |
| y02_cena.png | CENA LARGA 1600×900 | Pequeno escritório de gravadora independente dos anos 90 com caixas de discos empilhadas e telefone antigo. |
| y03_cena.png | CENA LARGA 1600×900 | Sala de aula de cursinho com alunos fictícios de costas e um livro grosso sobre a mesa, luz de janela. |
| y04_recorte.png | RECORTE | Toca-fitas portátil antigo. |
| y05_recorte.png | RECORTE | Pilha de caixas de papelão com discos. |
| y06_recorte.png | RECORTE | Microfone antigo com fio enrolado. |

### yt_002 — Diário de um Detento e Negro Drama: as histórias por trás de dois clássicos
- **Quadro:** Por trás da faixa · **Estilo:** igual ao fundo_01 do quadro Por trás da faixa (caderno creme, vermelho #E93335, foto P&B, equipamento analógico de estúdio, papel rasgado).
- **Salvar em:** rapvoz_youtube/yt_002/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Caderno espiral aberto com páginas de rabiscos ilegíveis, iluminado por uma luz vermelha lateral, sombra de grade de janela sobre ele. |
| y01_cena.png | CENA LARGA 1600×900 | Muro alto de presídio visto de longe, céu nublado, arame no topo, sem placas. |
| y02_cena.png | CENA LARGA 1600×900 | Palco de premiação de TV dos anos 90 com troféus genéricos e luzes, plateia em silhueta. |
| y03_cena.png | CENA LARGA 1600×900 | Estúdio de gravação com dois microfones lado a lado, cadeiras vazias, luz vermelha. |
| y04_recorte.png | RECORTE | Caneta esferográfica gasta. |
| y05_recorte.png | RECORTE | Troféu genérico em forma de estatueta abstrata. |
| y06_recorte.png | RECORTE | Fita cassete com etiqueta em branco. |

### yt_003 — Estação São Bento: onde o hip-hop paulistano nasceu
- **Quadro:** Raiz · **Estilo:** igual ao fundo_01 do quadro Raiz (preto, papel de jornal, amarelo #FFD500, foto P&B com retícula, papel rasgado).
- **Salvar em:** rapvoz_youtube/yt_003/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Escadaria de saída de metrô vista de baixo, b-boy fictício em silhueta no topo em movimento de dança, luz amarela forte. |
| y01_cena.png | CENA LARGA 1600×900 | Largo do centro de São Paulo nos anos 80, roda de dançarinos fictícios de costas, prédios antigos ao fundo. |
| y02_cena.png | CENA LARGA 1600×900 | Corredor de galeria comercial antiga com vitrines de discos e roupas, sem letreiros. |
| y03_cena.png | CENA LARGA 1600×900 | Grafite abstrato (só formas e cores) num muro do centro, com rádio boombox no chão. |
| y04_recorte.png | RECORTE | Rádio boombox prateado. |
| y05_recorte.png | RECORTE | Pedaço de papelão dobrado usado como pista de dança. |
| y06_recorte.png | RECORTE | Tênis de cano alto sem marca. |

### yt_004 — Antes do rap nacional: bailes black, rádio e o primeiro disco
- **Quadro:** Raiz · **Estilo:** igual ao fundo_01 do quadro Raiz (preto, papel de jornal, amarelo #FFD500, foto P&B com retícula, papel rasgado).
- **Salvar em:** rapvoz_youtube/yt_004/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Globo espelhado de baile pendurado sobre pista escura, reflexos amarelos, silhuetas de dançarinos fictícios com cabelo black power. |
| y01_cena.png | CENA LARGA 1600×900 | Salão de baile black dos anos 70 com equipe de som e caixas empilhadas, público fictício em silhueta. |
| y02_cena.png | CENA LARGA 1600×900 | Locutor fictício de costas num estúdio de rádio AM antigo, mesa de som e microfone. |
| y03_cena.png | CENA LARGA 1600×900 | Prensagem de discos: prateleiras com vinis em fábrica antiga, sem marcas. |
| y04_recorte.png | RECORTE | Caixa de som grande de equipe de baile. |
| y05_recorte.png | RECORTE | Rádio de pilha antigo. |
| y06_recorte.png | RECORTE | Disco de vinil com rótulo amarelo liso. |

### yt_005 — As posses e a Casa do Hip Hop: quando o hip-hop virou escola
- **Quadro:** Raiz · **Estilo:** igual ao fundo_01 do quadro Raiz (preto, papel de jornal, amarelo #FFD500, foto P&B com retícula, papel rasgado).
- **Salvar em:** rapvoz_youtube/yt_005/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Mãos de várias pessoas fictícias empilhadas umas sobre as outras em círculo, visto de cima, sobre chão de concreto pintado de amarelo. |
| y01_cena.png | CENA LARGA 1600×900 | Centro cultural de bairro com oficina de grafite, jovens fictícios de costas pintando um muro abstrato. |
| y02_cena.png | CENA LARGA 1600×900 | Reunião de coletivo numa garagem: cadeiras em roda, cartazes sem texto, luz de lâmpada. |
| y03_cena.png | CENA LARGA 1600×900 | Sala de aula de escola pública com toca-discos sobre a mesa do professor. |
| y04_recorte.png | RECORTE | Fanzine grampeado com rabiscos ilegíveis. |
| y05_recorte.png | RECORTE | Megafone. |
| y06_recorte.png | RECORTE | Pilha de livros amarrados com barbante. |

### yt_006 — Sabotage: o rap que entrou no cinema
- **Quadro:** Raiz · **Estilo:** igual ao fundo_01 do quadro Raiz (preto, papel de jornal, amarelo #FFD500, foto P&B com retícula, papel rasgado).
- **Salvar em:** rapvoz_youtube/yt_006/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Claquete de cinema aberta em frente a um morro de São Paulo ao anoitecer, luz amarela de poste. |
| y01_cena.png | CENA LARGA 1600×900 | Set de filmagem de rua com câmera de cinema e refletor, equipe fictícia de costas. |
| y02_cena.png | CENA LARGA 1600×900 | Viela de favela paulistana com escadaria e casas de bloco, fim de tarde. |
| y03_cena.png | CENA LARGA 1600×900 | Sala de cinema com tela acesa (imagem abstrata) e poltronas vazias. |
| y04_recorte.png | RECORTE | Câmera de cinema antiga em tripé. |
| y05_recorte.png | RECORTE | Microfone de estúdio com tela anti-sopro. |
| y06_recorte.png | RECORTE | Rolo de filme 35 mm. |

### yt_007 — Rappin' Hood e o samba no rap
- **Quadro:** Raiz · **Estilo:** igual ao fundo_01 do quadro Raiz (preto, papel de jornal, amarelo #FFD500, foto P&B com retícula, papel rasgado).
- **Salvar em:** rapvoz_youtube/yt_007/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Pandeiro e microfone lado a lado sobre mesa de bar de samba, luz amarela quente, fundo de roda de samba desfocada. |
| y01_cena.png | CENA LARGA 1600×900 | Roda de samba de fundo de quintal com músicos fictícios de costas, cavaquinho e surdo. |
| y02_cena.png | CENA LARGA 1600×900 | Bairro de Heliópolis visto do alto, casas de bloco e telhados, entardecer. |
| y03_cena.png | CENA LARGA 1600×900 | Palco de show com banda de samba e um MC fictício de costas ao centro. |
| y04_recorte.png | RECORTE | Cavaquinho. |
| y05_recorte.png | RECORTE | Surdo de samba. |
| y06_recorte.png | RECORTE | Chapéu panamá. |

### yt_008 — Emicida e AmarElo: Belchior, Ismália e Principia
- **Quadro:** Por trás da faixa · **Estilo:** igual ao fundo_01 do quadro Por trás da faixa (caderno creme, vermelho #E93335, foto P&B, equipamento analógico de estúdio, papel rasgado).
- **Salvar em:** rapvoz_youtube/yt_008/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Disco de vinil com rótulo amarelo liso quebrado em duas partes, de uma saem flores e da outra notas musicais desenhadas, fundo vermelho. |
| y01_cena.png | CENA LARGA 1600×900 | Igreja simples de bairro com coral fictício de costas, luz entrando pela janela. |
| y02_cena.png | CENA LARGA 1600×900 | Torre de farol à beira-mar à noite com lua cheia, clima de poema. |
| y03_cena.png | CENA LARGA 1600×900 | Estúdio de gravação com piano, toca-discos e flores sobre o piano. |
| y04_recorte.png | RECORTE | Toca-discos antigo com braço levantado. |
| y05_recorte.png | RECORTE | Agogô. |
| y06_recorte.png | RECORTE | Livro de poemas antigo fechado. |

### yt_009 — Emicida antes de AmarElo: Passarinhos, Boa Esperança e Mandume
- **Quadro:** Por trás da faixa · **Estilo:** igual ao fundo_01 do quadro Por trás da faixa (caderno creme, vermelho #E93335, foto P&B, equipamento analógico de estúdio, papel rasgado).
- **Salvar em:** rapvoz_youtube/yt_009/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Pássaro de papel vermelho voando para fora de uma gaiola aberta, fundo de prédios de São Paulo em preto e branco. |
| y01_cena.png | CENA LARGA 1600×900 | Cozinha de apartamento de luxo com avental pendurado e louça, sem pessoas. |
| y02_cena.png | CENA LARGA 1600×900 | Mapa antigo do sul da África desenhado à mão, com coroa simples sobre ele. |
| y03_cena.png | CENA LARGA 1600×900 | Revoada de pássaros sobre prédios de São Paulo ao pôr do sol. |
| y04_recorte.png | RECORTE | Gaiola aberta. |
| y05_recorte.png | RECORTE | Avental de empregada doméstica pendurado num cabide. |
| y06_recorte.png | RECORTE | Coroa simples de metal. |

### yt_010 — Criolo e Não Existe Amor em SP
- **Quadro:** Por trás da faixa · **Estilo:** igual ao fundo_01 do quadro Por trás da faixa (caderno creme, vermelho #E93335, foto P&B, equipamento analógico de estúdio, papel rasgado).
- **Salvar em:** rapvoz_youtube/yt_010/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Coração de papel vermelho rasgado ao meio sobre a avenida Paulista à noite em preto e branco, luzes de carros borradas. |
| y01_cena.png | CENA LARGA 1600×900 | Largo urbano de São Paulo à noite com bar e mesas na calçada, pessoas fictícias de costas. |
| y02_cena.png | CENA LARGA 1600×900 | Viaduto de concreto com chuva e luz de poste, cidade cinza. |
| y03_cena.png | CENA LARGA 1600×900 | Palco de premiação de TV com dois microfones e luz vermelha. |
| y04_recorte.png | RECORTE | Guarda-chuva preto fechado. |
| y05_recorte.png | RECORTE | Coração de papel costurado. |
| y06_recorte.png | RECORTE | Fone de ouvido antigo. |

### yt_011 — Gabriel o Pensador: o rap que fez perguntas ao Brasil
- **Quadro:** Por trás da faixa · **Estilo:** igual ao fundo_01 do quadro Por trás da faixa (caderno creme, vermelho #E93335, foto P&B, equipamento analógico de estúdio, papel rasgado).
- **Salvar em:** rapvoz_youtube/yt_011/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Ponto de interrogação gigante feito de papel recortado vermelho sobre uma praia carioca em preto e branco. |
| y01_cena.png | CENA LARGA 1600×900 | Calçadão de praia do Rio com prédios ao fundo, pessoas fictícias de costas. |
| y02_cena.png | CENA LARGA 1600×900 | Rádio FM dos anos 90 com dial aceso numa estante. |
| y03_cena.png | CENA LARGA 1600×900 | Sala de aula com quadro-negro cheio de pontos de interrogação desenhados (sem letras). |
| y04_recorte.png | RECORTE | Relógio de parede antigo. |
| y05_recorte.png | RECORTE | Rádio portátil dos anos 90. |
| y06_recorte.png | RECORTE | Ponto de interrogação de papel. |

### yt_012 — Baco Exu do Blues: Bluesman e o prêmio em Cannes
- **Quadro:** Por trás da faixa · **Estilo:** igual ao fundo_01 do quadro Por trás da faixa (caderno creme, vermelho #E93335, foto P&B, equipamento analógico de estúdio, papel rasgado).
- **Salvar em:** rapvoz_youtube/yt_012/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Moldura dourada de museu vazia pendurada num muro de Salvador, luz vermelha, sombra de um homem fictício olhando para ela. |
| y01_cena.png | CENA LARGA 1600×900 | Pelourinho de Salvador com casarões coloridos em preto e branco, ladeira de pedra. |
| y02_cena.png | CENA LARGA 1600×900 | Galeria de arte com quadros abstratos e público fictício de costas. |
| y03_cena.png | CENA LARGA 1600×900 | Festival de publicidade à beira-mar com palco e telão (imagem abstrata), sem logos. |
| y04_recorte.png | RECORTE | Moldura dourada vazia. |
| y05_recorte.png | RECORTE | Troféu genérico em forma de leão estilizado, sem texto. |
| y06_recorte.png | RECORTE | Violão de blues antigo. |

### yt_013 — Dear Mama e Juicy: dois clássicos dos anos 90
- **Quadro:** Por trás da faixa · **Estilo:** igual ao fundo_01 do quadro Por trás da faixa (caderno creme, vermelho #E93335, foto P&B, equipamento analógico de estúdio, papel rasgado).
- **Salvar em:** rapvoz_youtube/yt_013/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Dois discos de vinil lado a lado com rótulos lisos, um com uma rosa vermelha e outro com uma coroa, sobre mesa de madeira. |
| y01_cena.png | CENA LARGA 1600×900 | Sala de biblioteca grande e antiga com estantes altas e mesas de leitura. |
| y02_cena.png | CENA LARGA 1600×900 | Rua de Brooklyn com prédios de tijolo e escadas de incêndio, anos 90. |
| y03_cena.png | CENA LARGA 1600×900 | Banca de revistas antiga de esquina com revistas de capa sem texto. |
| y04_recorte.png | RECORTE | Rosa vermelha. |
| y05_recorte.png | RECORTE | Coroa dourada simples. |
| y06_recorte.png | RECORTE | Envelope de carta aberto com letra ilegível. |

### yt_014 — Kendrick Lamar: Alright, DAMN. e o Pulitzer
- **Quadro:** Por trás da faixa · **Estilo:** igual ao fundo_01 do quadro Por trás da faixa (caderno creme, vermelho #E93335, foto P&B, equipamento analógico de estúdio, papel rasgado).
- **Salvar em:** rapvoz_youtube/yt_014/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Poste de luz numa rua de Compton ao entardecer, com uma silhueta fictícia equilibrada no topo, céu vermelho. |
| y01_cena.png | CENA LARGA 1600×900 | Passeata pacífica com pessoas fictícias de costas e cartazes sem texto, rua larga. |
| y02_cena.png | CENA LARGA 1600×900 | Biblioteca universitária com medalha sobre uma mesa de madeira. |
| y03_cena.png | CENA LARGA 1600×900 | Sala de jazz com saxofone, piano e baixo acústico, sem pessoas. |
| y04_recorte.png | RECORTE | Saxofone. |
| y05_recorte.png | RECORTE | Medalha dourada lisa com fita. |
| y06_recorte.png | RECORTE | Cartaz em branco de protesto. |

### yt_015 — Lose Yourself: como o rap chegou ao Oscar
- **Quadro:** Por trás da faixa · **Estilo:** igual ao fundo_01 do quadro Por trás da faixa (caderno creme, vermelho #E93335, foto P&B, equipamento analógico de estúdio, papel rasgado).
- **Salvar em:** rapvoz_youtube/yt_015/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Troféu dourado genérico em forma de estrela sobre poltrona vazia de cinema, holofote vermelho, fundo escuro. |
| y01_cena.png | CENA LARGA 1600×900 | Rua de Detroit no inverno com fábricas e casas antigas, neve suja. |
| y02_cena.png | CENA LARGA 1600×900 | Batalha de rima em casa de show escura, plateia fictícia de costas, luz vermelha. |
| y03_cena.png | CENA LARGA 1600×900 | Teatro de cerimônia de gala com palco iluminado e poltronas vazias. |
| y04_recorte.png | RECORTE | Claquete de cinema. |
| y05_recorte.png | RECORTE | Folha de caderno amassada com letra ilegível. |
| y06_recorte.png | RECORTE | Moletom com capuz dobrado. |

### yt_016 — Rap, MC, hip-hop: de onde vêm essas palavras
- **Quadro:** Você sabia? · **Estilo:** igual ao fundo_01 do quadro Você sabia? (preto, verde #32E65A, foto P&B com retícula forte, papel rasgado).
- **Salvar em:** rapvoz_youtube/yt_016/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Dicionário antigo aberto com letras ilegíveis e um microfone saindo de dentro das páginas, luz verde. |
| y01_cena.png | CENA LARGA 1600×900 | Festa de rua no Bronx dos anos 70 com MC fictício de costas e caixas de som. |
| y02_cena.png | CENA LARGA 1600×900 | Biblioteca antiga com escada de madeira e livros, clima de pesquisa. |
| y03_cena.png | CENA LARGA 1600×900 | Mapa-múndi antigo com setas desenhadas à mão entre continentes (sem nomes). |
| y04_recorte.png | RECORTE | Lupa. |
| y05_recorte.png | RECORTE | Dicionário grosso fechado. |
| y06_recorte.png | RECORTE | Microfone antigo. |

### yt_017 — Os elementos do hip-hop e a Zulu Nation
- **Quadro:** Você sabia? · **Estilo:** igual ao fundo_01 do quadro Você sabia? (preto, verde #32E65A, foto P&B com retícula forte, papel rasgado).
- **Salvar em:** rapvoz_youtube/yt_017/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Quatro objetos em cruz sobre fundo preto com luz verde: toca-discos, microfone, lata de spray e tênis de dança. |
| y01_cena.png | CENA LARGA 1600×900 | Muro de grafite abstrato (só formas e cores) com artista fictício de costas. |
| y02_cena.png | CENA LARGA 1600×900 | Roda de breaking com dançarino fictício girando de cabeça para baixo, plateia de costas. |
| y03_cena.png | CENA LARGA 1600×900 | DJ fictício de costas em festa de quadra com dois toca-discos. |
| y04_recorte.png | RECORTE | Lata de spray sem marca. |
| y05_recorte.png | RECORTE | Toca-discos. |
| y06_recorte.png | RECORTE | Livro aberto com luz saindo (conhecimento). |

### yt_018 — Como nasce uma batida: sample, scratch, beatbox, boom bap e trap
- **Quadro:** Você sabia? · **Estilo:** igual ao fundo_01 do quadro Você sabia? (preto, verde #32E65A, foto P&B com retícula forte, papel rasgado).
- **Salvar em:** rapvoz_youtube/yt_018/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Mão fictícia sobre disco de vinil girando com rastros de luz verde, ao lado de uma MPC com botões acesos. |
| y01_cena.png | CENA LARGA 1600×900 | Quarto de produtor com computador, teclado e caixas de som, luz verde. |
| y02_cena.png | CENA LARGA 1600×900 | Loja de discos usados com caixotes cheios de vinis. |
| y03_cena.png | CENA LARGA 1600×900 | Rapaz fictício de costas fazendo beatbox num palco pequeno com microfone. |
| y04_recorte.png | RECORTE | Bateria eletrônica antiga. |
| y05_recorte.png | RECORTE | Fones de ouvido grandes. |
| y06_recorte.png | RECORTE | Agulha de toca-discos em close. |

### yt_019 — Rap no Grammy: do boicote de 1989 aos recordes
- **Quadro:** Você sabia? · **Estilo:** igual ao fundo_01 do quadro Você sabia? (preto, verde #32E65A, foto P&B com retícula forte, papel rasgado).
- **Salvar em:** rapvoz_youtube/yt_019/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Cadeira vazia de cerimônia com reserva sem texto, troféu genérico dourado ao lado, luz verde dramática. |
| y01_cena.png | CENA LARGA 1600×900 | Tapete de cerimônia de premiação com fotógrafos fictícios de costas. |
| y02_cena.png | CENA LARGA 1600×900 | Sala de TV dos anos 80 com aparelho de tubo ligado (imagem abstrata). |
| y03_cena.png | CENA LARGA 1600×900 | Bastidor de premiação com cadeiras e microfone, pessoas fictícias de costas. |
| y04_recorte.png | RECORTE | Troféu genérico em forma de disco dourado (não é o gramofone). |
| y05_recorte.png | RECORTE | Envelope de premiação fechado. |
| y06_recorte.png | RECORTE | Televisor de tubo antigo. |

### yt_020 — O rap ganhou os palcos: Broadway, Kennedy Center e o Hall da Fama dos Compositores
- **Quadro:** Você sabia? · **Estilo:** igual ao fundo_01 do quadro Você sabia? (preto, verde #32E65A, foto P&B com retícula forte, papel rasgado).
- **Salvar em:** rapvoz_youtube/yt_020/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Cortina vermelha de teatro se abrindo e revelando um microfone de rap sob holofote verde. |
| y01_cena.png | CENA LARGA 1600×900 | Teatro da Broadway por dentro com plateia fictícia de costas e palco iluminado. |
| y02_cena.png | CENA LARGA 1600×900 | Salão de gala com lustres e mesas redondas, sem logos. |
| y03_cena.png | CENA LARGA 1600×900 | Mesa de compositor com folhas de letras ilegíveis, caneta-tinteiro e lâmpada. |
| y04_recorte.png | RECORTE | Caneta-tinteiro. |
| y05_recorte.png | RECORTE | Medalha com fita colorida. |
| y06_recorte.png | RECORTE | Ingresso de teatro sem texto. |

### yt_021 — CUFA e AfroReggae: o hip-hop que transformou o Rio
- **Quadro:** Quebrada que transforma · **Estilo:** igual ao fundo_01 do quadro Quebrada que transforma (muro cinza, foto P&B de bairro, papel rasgado azul #0057FF e laranja #FF7A00).
- **Salvar em:** rapvoz_youtube/yt_021/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Tambor de percussão no alto de uma laje de favela carioca, com a cidade ao fundo, luz azul e laranja. |
| y01_cena.png | CENA LARGA 1600×900 | Quadra de favela com oficina de percussão, crianças fictícias de costas. |
| y02_cena.png | CENA LARGA 1600×900 | Vista do alto de favela do Rio ao entardecer, casas coloridas. |
| y03_cena.png | CENA LARGA 1600×900 | Sala de jornal comunitário com máquina de escrever e papéis. |
| y04_recorte.png | RECORTE | Tambor de percussão. |
| y05_recorte.png | RECORTE | Bola de basquete. |
| y06_recorte.png | RECORTE | Jornal dobrado com texto ilegível. |

### yt_022 — Batalhas de rima: Santa Cruz, Aldeia, Duelo de MCs e o freestyle
- **Quadro:** Quebrada que transforma · **Estilo:** igual ao fundo_01 do quadro Quebrada que transforma (muro cinza, foto P&B de bairro, papel rasgado azul #0057FF e laranja #FF7A00).
- **Salvar em:** rapvoz_youtube/yt_022/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Dois microfones frente a frente como espadas, faíscas azuis e laranjas entre eles, roda de pessoas fictícias em silhueta. |
| y01_cena.png | CENA LARGA 1600×900 | Saída de estação de metrô à noite com roda de jovens fictícios de costas. |
| y02_cena.png | CENA LARGA 1600×900 | Praça pequena de cidade com roda de rima e celulares erguidos, pessoas de costas. |
| y03_cena.png | CENA LARGA 1600×900 | Embaixo de viaduto com plateia fictícia em arquibancada improvisada. |
| y04_recorte.png | RECORTE | Cronômetro. |
| y05_recorte.png | RECORTE | Celular gravando (tela abstrata). |
| y06_recorte.png | RECORTE | Troféu cinturão genérico. |

### yt_023 — Saraus e slams: a poesia que nasceu no bar e na praça
- **Quadro:** Quebrada que transforma · **Estilo:** igual ao fundo_01 do quadro Quebrada que transforma (muro cinza, foto P&B de bairro, papel rasgado azul #0057FF e laranja #FF7A00).
- **Salvar em:** rapvoz_youtube/yt_023/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Microfone sobre mesa de bar de periferia, com caderno de poesia aberto e luz de lâmpada pendurada, fundo azul e laranja. |
| y01_cena.png | CENA LARGA 1600×900 | Bar de periferia lotado em noite de sarau, pessoas fictícias de costas. |
| y02_cena.png | CENA LARGA 1600×900 | Praça ao lado de estação de metrô com poeta fictício de costas declamando. |
| y03_cena.png | CENA LARGA 1600×900 | Bicicleta com caixote cheio de livros numa rua de bairro. |
| y04_recorte.png | RECORTE | Bicicleta com caixote de livros. |
| y05_recorte.png | RECORTE | Caderno de poesia. |
| y06_recorte.png | RECORTE | Lâmpada pendurada. |

### yt_024 — LAB Fantasma: como uma camiseta virou empresa
- **Quadro:** Quebrada que transforma · **Estilo:** igual ao fundo_01 do quadro Quebrada que transforma (muro cinza, foto P&B de bairro, papel rasgado azul #0057FF e laranja #FF7A00).
- **Salvar em:** rapvoz_youtube/yt_024/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Camiseta lisa pendurada num varal na laje que se transforma em etiqueta de roupa e disco, fundo azul e laranja. |
| y01_cena.png | CENA LARGA 1600×900 | Ateliê de serigrafia caseiro com telas e tintas. |
| y02_cena.png | CENA LARGA 1600×900 | Passarela de desfile de moda com luzes, modelos fictícios de costas. |
| y03_cena.png | CENA LARGA 1600×900 | Escritório criativo com araras de roupa e discos na parede. |
| y04_recorte.png | RECORTE | Rolo de serigrafia. |
| y05_recorte.png | RECORTE | Caixa de papelão com camisetas dobradas. |
| y06_recorte.png | RECORTE | Arara de roupas. |

### yt_025 — Rap além do eixo: GOG em Brasília e Brô MC's em Dourados
- **Quadro:** Quebrada que transforma · **Estilo:** igual ao fundo_01 do quadro Quebrada que transforma (muro cinza, foto P&B de bairro, papel rasgado azul #0057FF e laranja #FF7A00).
- **Salvar em:** rapvoz_youtube/yt_025/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Mapa do Brasil em papel rasgado com dois pontos acesos (centro e oeste), microfone apoiado sobre ele. |
| y01_cena.png | CENA LARGA 1600×900 | Satélite de Brasília com casas e quadras, céu aberto do cerrado. |
| y02_cena.png | CENA LARGA 1600×900 | Aldeia na reserva de Dourados com casas simples e céu de fim de tarde, sem pessoas identificáveis. |
| y03_cena.png | CENA LARGA 1600×900 | Estúdio de música pequeno com paredes de madeira e microfone. |
| y04_recorte.png | RECORTE | Cocar estilizado como desenho respeitoso (sem pessoa). |
| y05_recorte.png | RECORTE | Microfone de estúdio. |
| y06_recorte.png | RECORTE | Placa de som pequena. |

### yt_026 — Rappers que investiram na quebrada: Nipsey Hussle, Chance the Rapper e Jay-Z
- **Quadro:** Quebrada que transforma · **Estilo:** igual ao fundo_01 do quadro Quebrada que transforma (muro cinza, foto P&B de bairro, papel rasgado azul #0057FF e laranja #FF7A00).
- **Salvar em:** rapvoz_youtube/yt_026/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Três chaves antigas penduradas num chaveiro sobre mapa de bairro desenhado, luz azul e laranja. |
| y01_cena.png | CENA LARGA 1600×900 | Esquina de bairro de Los Angeles com loja e palmeiras. |
| y02_cena.png | CENA LARGA 1600×900 | Escola pública americana com mochilas no corredor. |
| y03_cena.png | CENA LARGA 1600×900 | Formatura com capelos jogados para o alto, pessoas fictícias de costas. |
| y04_recorte.png | RECORTE | Capelo de formatura. |
| y05_recorte.png | RECORTE | Cheque gigante em branco. |
| y06_recorte.png | RECORTE | Kit de robótica. |

### yt_027 — Hip-hop que salva vidas: Hip Hop Public Health e Nas em Harvard
- **Quadro:** Quebrada que transforma · **Estilo:** igual ao fundo_01 do quadro Quebrada que transforma (muro cinza, foto P&B de bairro, papel rasgado azul #0057FF e laranja #FF7A00).
- **Salvar em:** rapvoz_youtube/yt_027/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Estetoscópio enrolado num microfone sobre um livro de universidade, luz azul e laranja. |
| y01_cena.png | CENA LARGA 1600×900 | Sala de aula infantil com crianças fictícias de costas assistindo desenho. |
| y02_cena.png | CENA LARGA 1600×900 | Campus universitário antigo com prédio de tijolos e árvores no outono. |
| y03_cena.png | CENA LARGA 1600×900 | Consultório médico com coração anatômico de modelo sobre a mesa. |
| y04_recorte.png | RECORTE | Coração anatômico estilizado. |
| y05_recorte.png | RECORTE | Estetoscópio. |
| y06_recorte.png | RECORTE | Capelo sobre pilha de livros. |

### yt_028 — 11 de agosto de 1973: a festa que criou o hip-hop
- **Quadro:** Do Bronx pro mundo · **Estilo:** igual ao fundo_01 do quadro Do Bronx pro mundo (preto, vermelho #E53935, foto P&B dura com retícula, papel rasgado).
- **Salvar em:** rapvoz_youtube/yt_028/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Prédio residencial de tijolos do Bronx à noite com uma janela de salão iluminada em vermelho e caixas de som na calçada. |
| y01_cena.png | CENA LARGA 1600×900 | Salão de festas de prédio dos anos 70 com caixas de som e público fictício em silhueta. |
| y02_cena.png | CENA LARGA 1600×900 | Rua do Bronx nos anos 70 com carros antigos e prédios de tijolo. |
| y03_cena.png | CENA LARGA 1600×900 | Bolo de aniversário com toca-discos em cima, 50 velas. |
| y04_recorte.png | RECORTE | Dois toca-discos lado a lado. |
| y05_recorte.png | RECORTE | Convite de festa em cartão (sem texto). |
| y06_recorte.png | RECORTE | Caixa de som grande. |

### yt_029 — Rapper's Delight e Sylvia Robinson: o primeiro hit do rap
- **Quadro:** Do Bronx pro mundo · **Estilo:** igual ao fundo_01 do quadro Do Bronx pro mundo (preto, vermelho #E53935, foto P&B dura com retícula, papel rasgado).
- **Salvar em:** rapvoz_youtube/yt_029/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Disco compacto de vinil girando com rastro vermelho e um telefone antigo de escritório ao lado. |
| y01_cena.png | CENA LARGA 1600×900 | Escritório de gravadora dos anos 70 com discos de ouro genéricos na parede. |
| y02_cena.png | CENA LARGA 1600×900 | Pizzaria de bairro de Nova Jersey nos anos 70, balcão e mesas. |
| y03_cena.png | CENA LARGA 1600×900 | Pista de dança disco com globo espelhado. |
| y04_recorte.png | RECORTE | Telefone antigo de disco. |
| y05_recorte.png | RECORTE | Disco de vinil compacto. |
| y06_recorte.png | RECORTE | Globo espelhado. |

### yt_030 — Grandmaster Flash: The Message e o Hall da Fama do Rock
- **Quadro:** Do Bronx pro mundo · **Estilo:** igual ao fundo_01 do quadro Do Bronx pro mundo (preto, vermelho #E53935, foto P&B dura com retícula, papel rasgado).
- **Salvar em:** rapvoz_youtube/yt_030/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Mãos fictícias sobre dois toca-discos com riscos de luz vermelha, estrela de troféu ao fundo. |
| y01_cena.png | CENA LARGA 1600×900 | Rua degradada do Bronx dos anos 80 com prédios abandonados. |
| y02_cena.png | CENA LARGA 1600×900 | Salão de cerimônia do Hall da Fama com palco e luzes. |
| y03_cena.png | CENA LARGA 1600×900 | Estúdio de gravação dos anos 80 com mesa de som grande. |
| y04_recorte.png | RECORTE | Mixer de DJ antigo. |
| y05_recorte.png | RECORTE | Estrela de troféu genérica. |
| y06_recorte.png | RECORTE | Jornal velho dobrado com texto ilegível. |

### yt_031 — Run-DMC: o dia em que o rap derrubou o muro do rock
- **Quadro:** Do Bronx pro mundo · **Estilo:** igual ao fundo_01 do quadro Do Bronx pro mundo (preto, vermelho #E53935, foto P&B dura com retícula, papel rasgado).
- **Salvar em:** rapvoz_youtube/yt_031/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Parede de tijolos sendo derrubada, com guitarra de um lado e microfone do outro, poeira vermelha. |
| y01_cena.png | CENA LARGA 1600×900 | Estúdio com guitarra elétrica e toca-discos lado a lado. |
| y02_cena.png | CENA LARGA 1600×900 | Arena de show dos anos 80 com plateia fictícia de costas. |
| y03_cena.png | CENA LARGA 1600×900 | Bairro de Queens com casas geminadas. |
| y04_recorte.png | RECORTE | Guitarra elétrica. |
| y05_recorte.png | RECORTE | Corrente grossa dourada. |
| y06_recorte.png | RECORTE | Chapéu fedora preto. |

### yt_032 — Breaking: do papelão no Bronx às Olimpíadas
- **Quadro:** Do Bronx pro mundo · **Estilo:** igual ao fundo_01 do quadro Do Bronx pro mundo (preto, vermelho #E53935, foto P&B dura com retícula, papel rasgado).
- **Salvar em:** rapvoz_youtube/yt_032/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | B-boy fictício em silhueta fazendo freeze sobre papelão, com anéis olímpicos substituídos por cinco discos de vinil coloridos. |
| y01_cena.png | CENA LARGA 1600×900 | Batalha de breaking num ginásio com juízes fictícios de costas. |
| y02_cena.png | CENA LARGA 1600×900 | Calçada do Bronx com papelão no chão e rádio, anos 80. |
| y03_cena.png | CENA LARGA 1600×900 | Arena esportiva moderna com pista central iluminada. |
| y04_recorte.png | RECORTE | Pedaço de papelão. |
| y05_recorte.png | RECORTE | Medalha dourada lisa. |
| y06_recorte.png | RECORTE | Boombox. |

### yt_033 — Os filmes e a TV que espalharam o hip-hop: Wild Style, Beat Street e Yo! MTV Raps
- **Quadro:** Do Bronx pro mundo · **Estilo:** igual ao fundo_01 do quadro Do Bronx pro mundo (preto, vermelho #E53935, foto P&B dura com retícula, papel rasgado).
- **Salvar em:** rapvoz_youtube/yt_033/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Televisor de tubo e projetor de cinema lado a lado, ambos projetando luz vermelha sobre uma parede de tijolos. |
| y01_cena.png | CENA LARGA 1600×900 | Fila de cinema de rua nos anos 80 com pessoas fictícias de costas. |
| y02_cena.png | CENA LARGA 1600×900 | Sala de estar dos anos 80 com família fictícia de costas vendo TV. |
| y03_cena.png | CENA LARGA 1600×900 | Estúdio de TV com câmeras e cenário de grafite abstrato. |
| y04_recorte.png | RECORTE | Fita VHS sem etiqueta. |
| y05_recorte.png | RECORTE | Projetor de cinema antigo. |
| y06_recorte.png | RECORTE | Controle remoto antigo. |

### yt_034 — Super Bowl 2022: o hip-hop no maior palco dos EUA
- **Quadro:** Do Bronx pro mundo · **Estilo:** igual ao fundo_01 do quadro Do Bronx pro mundo (preto, vermelho #E53935, foto P&B dura com retícula, papel rasgado).
- **Salvar em:** rapvoz_youtube/yt_034/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Estádio visto de cima à noite com palco aceso em vermelho no meio do gramado, fogos subindo. |
| y01_cena.png | CENA LARGA 1600×900 | Palco montado como quarteirão de casas brancas no meio do campo. |
| y02_cena.png | CENA LARGA 1600×900 | Bastidores de show com cases de equipamento e cabos. |
| y03_cena.png | CENA LARGA 1600×900 | Cerimônia de premiação de TV com palco e plateia em silhueta. |
| y04_recorte.png | RECORTE | Bola de futebol americano sem marca. |
| y05_recorte.png | RECORTE | Mesa de DJ grande. |
| y06_recorte.png | RECORTE | Fogos de artifício vermelhos. |

### yt_035 — Pioneiras do rap brasileiro: Sharylaine, Dina Di, Nega Gizza e Negra Li
- **Quadro:** Mulheres no mic · **Estilo:** igual ao fundo_01 do quadro Mulheres no mic (roxo #7C3AED, rosa #FF2E88, papel amassado, retícula, luz de palco, giz colorido).
- **Salvar em:** rapvoz_youtube/yt_035/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Quatro microfones de épocas diferentes enfileirados sob luz rosa e roxa, fundo de papel amassado. |
| y01_cena.png | CENA LARGA 1600×900 | Zona leste de São Paulo nos anos 80 com casas e rua de terra. |
| y02_cena.png | CENA LARGA 1600×900 | Palco de rap dos anos 90 com luz roxa e plateia fictícia de costas. |
| y03_cena.png | CENA LARGA 1600×900 | Igreja de bairro na Brasilândia com coral fictício de costas. |
| y04_recorte.png | RECORTE | Microfone antigo cromado. |
| y05_recorte.png | RECORTE | Fita demo cassete. |
| y06_recorte.png | RECORTE | Flores roxas amarradas. |

### yt_036 — Rainhas do rap americano: MC Lyte, Queen Latifah e Salt-N-Pepa
- **Quadro:** Mulheres no mic · **Estilo:** igual ao fundo_01 do quadro Mulheres no mic (roxo #7C3AED, rosa #FF2E88, papel amassado, retícula, luz de palco, giz colorido).
- **Salvar em:** rapvoz_youtube/yt_036/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Coroa dourada sobre um microfone em pedestal, luz rosa, estrelas de giz ao redor. |
| y01_cena.png | CENA LARGA 1600×900 | Rua do Brooklyn dos anos 80 com prédios de tijolo. |
| y02_cena.png | CENA LARGA 1600×900 | Calçada da Fama de Hollywood com estrelas sem nomes. |
| y03_cena.png | CENA LARGA 1600×900 | Estúdio de gravação dos anos 90 com mesa de som e luz roxa. |
| y04_recorte.png | RECORTE | Coroa dourada. |
| y05_recorte.png | RECORTE | Jaqueta colorida dos anos 80. |
| y06_recorte.png | RECORTE | Estrela de calçada sem nome. |

### yt_037 — Lauryn Hill e Missy Elliott: duas mulheres que mudaram o rap
- **Quadro:** Mulheres no mic · **Estilo:** igual ao fundo_01 do quadro Mulheres no mic (roxo #7C3AED, rosa #FF2E88, papel amassado, retícula, luz de palco, giz colorido).
- **Salvar em:** rapvoz_youtube/yt_037/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Cinco troféus genéricos dourados enfileirados sob holofote rosa, com microfone no centro. |
| y01_cena.png | CENA LARGA 1600×900 | Palco de cerimônia com cortina roxa e cinco troféus. |
| y02_cena.png | CENA LARGA 1600×900 | Clipe futurista: corredor com luzes neon roxas e rosa. |
| y03_cena.png | CENA LARGA 1600×900 | Salão do Hall da Fama com palco e público fictício de costas. |
| y04_recorte.png | RECORTE | Troféu genérico dourado. |
| y05_recorte.png | RECORTE | Óculos escuros futuristas. |
| y06_recorte.png | RECORTE | Disco de vinil roxo. |

### yt_038 — Cardi B e Doechii: as mulheres no topo do Grammy de rap
- **Quadro:** Mulheres no mic · **Estilo:** igual ao fundo_01 do quadro Mulheres no mic (roxo #7C3AED, rosa #FF2E88, papel amassado, retícula, luz de palco, giz colorido).
- **Salvar em:** rapvoz_youtube/yt_038/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Sapato de salto brilhante pisando num troféu genérico de estrela, luz rosa e roxa. |
| y01_cena.png | CENA LARGA 1600×900 | Bairro do Bronx com prédios e escadas de incêndio, luz rosa. |
| y02_cena.png | CENA LARGA 1600×900 | Cidade de Tampa à beira da baía com palmeiras ao pôr do sol. |
| y03_cena.png | CENA LARGA 1600×900 | Palco de premiação com plateia em silhueta e luzes roxas. |
| y04_recorte.png | RECORTE | Sapato de salto brilhante. |
| y05_recorte.png | RECORTE | Microfone dourado. |
| y06_recorte.png | RECORTE | Estrelas de giz. |

### yt_039 — Nova geração: Flora Matos, Tássia Reis, Drik Barbosa e Tasha & Tracie
- **Quadro:** Mulheres no mic · **Estilo:** igual ao fundo_01 do quadro Mulheres no mic (roxo #7C3AED, rosa #FF2E88, papel amassado, retícula, luz de palco, giz colorido).
- **Salvar em:** rapvoz_youtube/yt_039/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| y00_capa.png | CAPA 1920×1080 | Quatro microfones modernos cruzados em estrela, luz de palco rosa, papel amassado roxo. |
| y01_cena.png | CENA LARGA 1600×900 | Palco de festival com luzes rosa e público fictício em silhueta. |
| y02_cena.png | CENA LARGA 1600×900 | Zona norte de São Paulo ao entardecer com casas no morro. |
| y03_cena.png | CENA LARGA 1600×900 | Estúdio caseiro com notebook, microfone e luzes de LED roxas. |
| y04_recorte.png | RECORTE | Óculos escuros estilosos. |
| y05_recorte.png | RECORTE | Fone de ouvido moderno. |
| y06_recorte.png | RECORTE | Estrelas de giz. |

---
## 4. Lista de conferência

| Tipo | Quantidade |
|---|---|
| CAPA (1920×1080, sem transparência) | 39 |
| CENA LARGA (1600×900, transparente) | 117 |
| RECORTE (lado maior 1400 px, transparente) | 117 |
| **Total** | **273** |

## 5. Prompt de verificação (mandar ao Codex quando terminar)
```
Confira a entrega contra a seção 4 do rapvoz_youtube_pedido.md:
1. Devem existir 39 pastas em rapvoz_youtube/ (yt_001 a yt_039), cada uma com imagens/ (7 arquivos), manifest.md e preview.png.
2. Toda y00_capa.png com 1920 x 1080 e SEM transparência; toda cena com 1600 x 900 e canal alfa; todo recorte com lado maior de 1400 px e canal alfa.
3. Nenhuma imagem com texto legível, número, logo, marca ou pessoa real identificável.
4. Nas capas, assunto principal na metade direita e metade esquerda mais calma.
5. Gere verificacao_youtube.md com a tabela vídeo | arquivos (de 7) | tamanhos ok | problemas, refaça o que faltar e só então compacte.
```
