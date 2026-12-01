# RapVoz YouTube · pedido de imagens COMPLEMENTARES (v2)

**Este arquivo substitui o pedido anterior dos longos** (`rapvoz_youtube_pedido.md`, de 273 imagens). Agora cada vídeo usa primeiro as imagens que já existem do Lote 1 e só pede o que falta: a capa da miniatura e as cenas dos fatos novos que o Reel não mostrava. Vídeos com poucas imagens no Lote 1 pedem mais.

**Total: 240 imagens** para 37 vídeos (os 2 primeiros já estão prontos e agendados).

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

---

## 2. Mapa: o que já temos e o que falta

| Data | Vídeo | Tema | Imagens do Lote 1 | Situação | Pedir |
|---|---|---|---|---|---|
| 02/12 | yt_002 | Diário de um Detento e Negro Drama: as histórias por trás de dois clássicos | 19 | pronto | 0 |
| 03/12 | yt_028 | 11 de agosto de 1973: a festa que criou o hip-hop | 19 | pronto | 0 |
| 04/12 | yt_008 | Emicida e AmarElo: Belchior, Ismália e Principia | 18 | roteiro pronto | 4 |
| 05/12 | yt_021 | CUFA e AfroReggae: o hip-hop que transformou o Rio | 24 | roteiro pronto | 4 |
| 06/12 | yt_003 | Estação São Bento: onde o hip-hop paulistano nasceu | 26 | roteiro pronto | 4 |
| 07/12 | yt_001 | Racionais MC's: do Consciência Black ao Sobrevivendo no Inferno | 32 | roteiro pronto | 4 |
| 08/12 | yt_010 | Criolo e Não Existe Amor em SP | 6 | roteiro depois | 10 |
| 09/12 | yt_029 | Rapper's Delight e Sylvia Robinson: o primeiro hit do rap | 12 | roteiro pronto | 7 |
| 10/12 | yt_022 | Batalhas de rima: Santa Cruz, Aldeia, Duelo de MCs e o freestyle | 23 | roteiro depois | 4 |
| 11/12 | yt_035 | Pioneiras do rap brasileiro: Sharylaine, Dina Di, Nega Gizza e Negra Li | 27 | roteiro depois | 4 |
| 12/12 | yt_023 | Saraus e slams: a poesia que nasceu no bar e na praça | 19 | roteiro depois | 4 |
| 13/12 | yt_016 | Rap, MC, hip-hop: de onde vêm essas palavras | 19 | roteiro depois | 4 |
| 14/12 | yt_009 | Emicida antes de AmarElo: Passarinhos, Boa Esperança e Mandume | 18 | roteiro depois | 4 |
| 15/12 | yt_011 | Gabriel o Pensador: o rap que fez perguntas ao Brasil | 6 | roteiro depois | 10 |
| 16/12 | yt_030 | Grandmaster Flash: The Message e o Hall da Fama do Rock | 12 | roteiro depois | 7 |
| 17/12 | yt_036 | Rainhas do rap americano: MC Lyte, Queen Latifah e Salt-N-Pepa | 18 | roteiro depois | 4 |
| 18/12 | yt_024 | LAB Fantasma: como uma camiseta virou empresa | 6 | roteiro depois | 10 |
| 19/12 | yt_017 | Os elementos do hip-hop e a Zulu Nation | 6 | roteiro depois | 10 |
| 20/12 | yt_004 | Antes do rap nacional: bailes black, rádio e o primeiro disco | 19 | roteiro depois | 4 |
| 21/12 | yt_012 | Baco Exu do Blues: Bluesman e o prêmio em Cannes | 6 | roteiro depois | 10 |
| 22/12 | yt_031 | Run-DMC: o dia em que o rap derrubou o muro do rock | 6 | roteiro depois | 10 |
| 23/12 | yt_037 | Lauryn Hill e Missy Elliott: duas mulheres que mudaram o rap | 12 | roteiro depois | 7 |
| 24/12 | yt_025 | Rap além do eixo: GOG em Brasília e Brô MC's em Dourados | 18 | roteiro depois | 4 |
| 25/12 | yt_018 | Como nasce uma batida: sample, scratch, beatbox, boom bap e trap | 24 | roteiro depois | 4 |
| 26/12 | yt_005 | As posses e a Casa do Hip Hop: quando o hip-hop virou escola | 12 | roteiro depois | 7 |
| 27/12 | yt_013 | Dear Mama e Juicy: dois clássicos dos anos 90 | 11 | roteiro depois | 8 |
| 28/12 | yt_032 | Breaking: do papelão no Bronx às Olimpíadas | 18 | roteiro depois | 4 |
| 29/12 | yt_038 | Cardi B e Doechii: as mulheres no topo do Grammy de rap | 12 | roteiro depois | 7 |
| 30/12 | yt_026 | Rappers que investiram na quebrada: Nipsey Hussle, Chance the Rapper e Jay-Z | 17 | roteiro depois | 4 |
| 31/12 | yt_019 | Rap no Grammy: do boicote de 1989 aos recordes | 6 | roteiro depois | 10 |
| 01/01 | yt_006 | Sabotage: o rap que entrou no cinema | 6 | roteiro depois | 10 |
| 02/01 | yt_014 | Kendrick Lamar: Alright, DAMN. e o Pulitzer | 11 | roteiro depois | 8 |
| 03/01 | yt_033 | Os filmes e a TV que espalharam o hip-hop: Wild Style, Beat Street e Yo! MTV Raps | 18 | roteiro depois | 4 |
| 04/01 | yt_039 | Nova geração: Flora Matos, Tássia Reis, Drik Barbosa e Tasha & Tracie | 24 | roteiro depois | 4 |
| 05/01 | yt_027 | Hip-hop que salva vidas: Hip Hop Public Health e Nas em Harvard | 12 | roteiro depois | 7 |
| 06/01 | yt_020 | O rap ganhou os palcos: Broadway, Kennedy Center e o Hall da Fama dos Compositores | 17 | roteiro depois | 4 |
| 07/01 | yt_007 | Rappin' Hood e o samba no rap | 6 | roteiro depois | 10 |
| 08/01 | yt_015 | Lose Yourself: como o rap chegou ao Oscar | 6 | roteiro depois | 10 |
| 09/01 | yt_034 | Super Bowl 2022: o hip-hop no maior palco dos EUA | 6 | roteiro depois | 10 |

Regra: um longo de 5 minutos usa umas 18 imagens diferentes. Com 17 ou mais do Lote 1, peço só a capa e 3 cenas dos fatos novos. Com 11 ou 12, peço também 3 recortes (e 1 cena extra quando são 11). Com só 6, peço 9 imagens novas além da capa.

---

## 3. Pedidos por vídeo (na ordem em que vão ao ar)

### yt_008 · 04/12 · Emicida e AmarElo: Belchior, Ismália e Principia
Quadro: faixa · já temos 18 imagens do Lote 1 · **pedir 4**

- `y00_capa.png` (CAPA): Disco de vinil com rótulo amarelo liso quebrado em duas partes, de uma saem flores e da outra notas musicais desenhadas, fundo vermelho.
- `y01_cena.png` (CENA LARGA): Igreja simples de bairro com coral fictício de costas, luz entrando pela janela.
- `y02_cena.png` (CENA LARGA): Torre de farol à beira-mar à noite com lua cheia, clima de poema.
- `y03_cena.png` (CENA LARGA): Estúdio de gravação com piano, toca-discos e flores sobre o piano.

### yt_021 · 05/12 · CUFA e AfroReggae: o hip-hop que transformou o Rio
Quadro: quebrada · já temos 24 imagens do Lote 1 · **pedir 4**

- `y00_capa.png` (CAPA): Tambor de percussão no alto de uma laje de favela carioca, com a cidade ao fundo, luz azul e laranja.
- `y01_cena.png` (CENA LARGA): Quadra de favela com oficina de percussão, crianças fictícias de costas.
- `y02_cena.png` (CENA LARGA): Vista do alto de favela do Rio ao entardecer, casas coloridas.
- `y03_cena.png` (CENA LARGA): Sala de jornal comunitário com máquina de escrever e papéis.

### yt_003 · 06/12 · Estação São Bento: onde o hip-hop paulistano nasceu
Quadro: raiz · já temos 26 imagens do Lote 1 · **pedir 4**

- `y00_capa.png` (CAPA): Escadaria de saída de metrô vista de baixo, b-boy fictício em silhueta no topo em movimento de dança, luz amarela forte.
- `y01_cena.png` (CENA LARGA): Largo do centro de São Paulo nos anos 80, roda de dançarinos fictícios de costas, prédios antigos ao fundo.
- `y02_cena.png` (CENA LARGA): Corredor de galeria comercial antiga com vitrines de discos e roupas, sem letreiros.
- `y03_cena.png` (CENA LARGA): Grafite abstrato (só formas e cores) num muro do centro, com rádio boombox no chão.

### yt_001 · 07/12 · Racionais MC's: do Consciência Black ao Sobrevivendo no Inferno
Quadro: raiz · já temos 32 imagens do Lote 1 · **pedir 4**

- `y00_capa.png` (CAPA): Quatro discos de vinil em leque sobre um muro de periferia ao entardecer, luz amarela vindo de trás, sem capas reais (rótulos lisos).
- `y01_cena.png` (CENA LARGA): Rua de periferia paulistana no fim dos anos 80, sobrados de bloco, fios, jovens fictícios de costas andando.
- `y02_cena.png` (CENA LARGA): Pequeno escritório de gravadora independente dos anos 90 com caixas de discos empilhadas e telefone antigo.
- `y03_cena.png` (CENA LARGA): Sala de aula de cursinho com alunos fictícios de costas e um livro grosso sobre a mesa, luz de janela.

### yt_010 · 08/12 · Criolo e Não Existe Amor em SP
Quadro: faixa · já temos 6 imagens do Lote 1 · **pedir 10**

- `y00_capa.png` (CAPA): Coração de papel vermelho rasgado ao meio sobre a avenida Paulista à noite em preto e branco, luzes de carros borradas.
- `y01_cena.png` (CENA LARGA): Largo urbano de São Paulo à noite com bar e mesas na calçada, pessoas fictícias de costas.
- `y02_cena.png` (CENA LARGA): Viaduto de concreto com chuva e luz de poste, cidade cinza.
- `y03_cena.png` (CENA LARGA): Palco de premiação de TV com dois microfones e luz vermelha.
- `y04_recorte.png` (RECORTE): Guarda-chuva preto fechado.
- `y05_recorte.png` (RECORTE): Coração de papel costurado.
- `y06_recorte.png` (RECORTE): Fone de ouvido antigo.
- `y07_cena.png` (CENA LARGA): Trem metropolitano passando por bairro de periferia ao entardecer.
- `y08_cena.png` (CENA LARGA): Roda de batalha de rima num bar, MCs fictícios de costas, luz amarela.
- `y09_cena.png` (CENA LARGA): Muro com grafite abstrato (só formas) molhado de chuva.

### yt_029 · 09/12 · Rapper's Delight e Sylvia Robinson: o primeiro hit do rap
Quadro: bronx · já temos 12 imagens do Lote 1 · **pedir 7**

- `y00_capa.png` (CAPA): Disco compacto de vinil girando com rastro vermelho e um telefone antigo de escritório ao lado.
- `y01_cena.png` (CENA LARGA): Escritório de gravadora dos anos 70 com discos de ouro genéricos na parede.
- `y02_cena.png` (CENA LARGA): Pizzaria de bairro de Nova Jersey nos anos 70, balcão e mesas.
- `y03_cena.png` (CENA LARGA): Pista de dança disco com globo espelhado.
- `y04_recorte.png` (RECORTE): Telefone antigo de disco.
- `y05_recorte.png` (RECORTE): Disco de vinil compacto.
- `y06_recorte.png` (RECORTE): Globo espelhado.

### yt_022 · 10/12 · Batalhas de rima: Santa Cruz, Aldeia, Duelo de MCs e o freestyle
Quadro: quebrada · já temos 23 imagens do Lote 1 · **pedir 4**

- `y00_capa.png` (CAPA): Dois microfones frente a frente como espadas, faíscas azuis e laranjas entre eles, roda de pessoas fictícias em silhueta.
- `y01_cena.png` (CENA LARGA): Saída de estação de metrô à noite com roda de jovens fictícios de costas.
- `y02_cena.png` (CENA LARGA): Praça pequena de cidade com roda de rima e celulares erguidos, pessoas de costas.
- `y03_cena.png` (CENA LARGA): Embaixo de viaduto com plateia fictícia em arquibancada improvisada.

### yt_035 · 11/12 · Pioneiras do rap brasileiro: Sharylaine, Dina Di, Nega Gizza e Negra Li
Quadro: mulheres · já temos 27 imagens do Lote 1 · **pedir 4**

- `y00_capa.png` (CAPA): Quatro microfones de épocas diferentes enfileirados sob luz rosa e roxa, fundo de papel amassado.
- `y01_cena.png` (CENA LARGA): Zona leste de São Paulo nos anos 80 com casas e rua de terra.
- `y02_cena.png` (CENA LARGA): Palco de rap dos anos 90 com luz roxa e plateia fictícia de costas.
- `y03_cena.png` (CENA LARGA): Igreja de bairro na Brasilândia com coral fictício de costas.

### yt_023 · 12/12 · Saraus e slams: a poesia que nasceu no bar e na praça
Quadro: quebrada · já temos 19 imagens do Lote 1 · **pedir 4**

- `y00_capa.png` (CAPA): Microfone sobre mesa de bar de periferia, com caderno de poesia aberto e luz de lâmpada pendurada, fundo azul e laranja.
- `y01_cena.png` (CENA LARGA): Bar de periferia lotado em noite de sarau, pessoas fictícias de costas.
- `y02_cena.png` (CENA LARGA): Praça ao lado de estação de metrô com poeta fictício de costas declamando.
- `y03_cena.png` (CENA LARGA): Bicicleta com caixote cheio de livros numa rua de bairro.

### yt_016 · 13/12 · Rap, MC, hip-hop: de onde vêm essas palavras
Quadro: sabia · já temos 19 imagens do Lote 1 · **pedir 4**

- `y00_capa.png` (CAPA): Dicionário antigo aberto com letras ilegíveis e um microfone saindo de dentro das páginas, luz verde.
- `y01_cena.png` (CENA LARGA): Festa de rua no Bronx dos anos 70 com MC fictício de costas e caixas de som.
- `y02_cena.png` (CENA LARGA): Biblioteca antiga com escada de madeira e livros, clima de pesquisa.
- `y03_cena.png` (CENA LARGA): Mapa-múndi antigo com setas desenhadas à mão entre continentes (sem nomes).

### yt_009 · 14/12 · Emicida antes de AmarElo: Passarinhos, Boa Esperança e Mandume
Quadro: faixa · já temos 18 imagens do Lote 1 · **pedir 4**

- `y00_capa.png` (CAPA): Pássaro de papel vermelho voando para fora de uma gaiola aberta, fundo de prédios de São Paulo em preto e branco.
- `y01_cena.png` (CENA LARGA): Cozinha de apartamento de luxo com avental pendurado e louça, sem pessoas.
- `y02_cena.png` (CENA LARGA): Mapa antigo do sul da África desenhado à mão, com coroa simples sobre ele.
- `y03_cena.png` (CENA LARGA): Revoada de pássaros sobre prédios de São Paulo ao pôr do sol.

### yt_011 · 15/12 · Gabriel o Pensador: o rap que fez perguntas ao Brasil
Quadro: faixa · já temos 6 imagens do Lote 1 · **pedir 10**

- `y00_capa.png` (CAPA): Ponto de interrogação gigante feito de papel recortado vermelho sobre uma praia carioca em preto e branco.
- `y01_cena.png` (CENA LARGA): Calçadão de praia do Rio com prédios ao fundo, pessoas fictícias de costas.
- `y02_cena.png` (CENA LARGA): Rádio FM dos anos 90 com dial aceso numa estante.
- `y03_cena.png` (CENA LARGA): Sala de aula com quadro-negro cheio de pontos de interrogação desenhados (sem letras).
- `y04_recorte.png` (RECORTE): Relógio de parede antigo.
- `y05_recorte.png` (RECORTE): Rádio portátil dos anos 90.
- `y06_recorte.png` (RECORTE): Ponto de interrogação de papel.
- `y07_cena.png` (CENA LARGA): Estúdio de TV dos anos 90 com câmeras e plateia fictícia de costas.
- `y08_cena.png` (CENA LARGA): Ladeira do Rio com casarões e bonde amarelo ao fundo.
- `y09_cena.png` (CENA LARGA): Biblioteca escolar com estantes e mesa de estudo.

### yt_030 · 16/12 · Grandmaster Flash: The Message e o Hall da Fama do Rock
Quadro: bronx · já temos 12 imagens do Lote 1 · **pedir 7**

- `y00_capa.png` (CAPA): Mãos fictícias sobre dois toca-discos com riscos de luz vermelha, estrela de troféu ao fundo.
- `y01_cena.png` (CENA LARGA): Rua degradada do Bronx dos anos 80 com prédios abandonados.
- `y02_cena.png` (CENA LARGA): Salão de cerimônia do Hall da Fama com palco e luzes.
- `y03_cena.png` (CENA LARGA): Estúdio de gravação dos anos 80 com mesa de som grande.
- `y04_recorte.png` (RECORTE): Mixer de DJ antigo.
- `y05_recorte.png` (RECORTE): Estrela de troféu genérica.
- `y06_recorte.png` (RECORTE): Jornal velho dobrado com texto ilegível.

### yt_036 · 17/12 · Rainhas do rap americano: MC Lyte, Queen Latifah e Salt-N-Pepa
Quadro: mulheres · já temos 18 imagens do Lote 1 · **pedir 4**

- `y00_capa.png` (CAPA): Coroa dourada sobre um microfone em pedestal, luz rosa, estrelas de giz ao redor.
- `y01_cena.png` (CENA LARGA): Rua do Brooklyn dos anos 80 com prédios de tijolo.
- `y02_cena.png` (CENA LARGA): Calçada da Fama de Hollywood com estrelas sem nomes.
- `y03_cena.png` (CENA LARGA): Estúdio de gravação dos anos 90 com mesa de som e luz roxa.

### yt_024 · 18/12 · LAB Fantasma: como uma camiseta virou empresa
Quadro: quebrada · já temos 6 imagens do Lote 1 · **pedir 10**

- `y00_capa.png` (CAPA): Camiseta lisa pendurada num varal na laje que se transforma em etiqueta de roupa e disco, fundo azul e laranja.
- `y01_cena.png` (CENA LARGA): Ateliê de serigrafia caseiro com telas e tintas.
- `y02_cena.png` (CENA LARGA): Passarela de desfile de moda com luzes, modelos fictícios de costas.
- `y03_cena.png` (CENA LARGA): Escritório criativo com araras de roupa e discos na parede.
- `y04_recorte.png` (RECORTE): Rolo de serigrafia.
- `y05_recorte.png` (RECORTE): Caixa de papelão com camisetas dobradas.
- `y06_recorte.png` (RECORTE): Arara de roupas.
- `y07_cena.png` (CENA LARGA): Loja de rua com camisetas na vitrine, sem letreiro legível.
- `y08_cena.png` (CENA LARGA): Escritório com computador e caixas de envio empilhadas.
- `y09_cena.png` (CENA LARGA): Show com público fictício de costas e palco iluminado.

### yt_017 · 19/12 · Os elementos do hip-hop e a Zulu Nation
Quadro: sabia · já temos 6 imagens do Lote 1 · **pedir 10**

- `y00_capa.png` (CAPA): Quatro objetos em cruz sobre fundo preto com luz verde: toca-discos, microfone, lata de spray e tênis de dança.
- `y01_cena.png` (CENA LARGA): Muro de grafite abstrato (só formas e cores) com artista fictício de costas.
- `y02_cena.png` (CENA LARGA): Roda de breaking com dançarino fictício girando de cabeça para baixo, plateia de costas.
- `y03_cena.png` (CENA LARGA): DJ fictício de costas em festa de quadra com dois toca-discos.
- `y04_recorte.png` (RECORTE): Lata de spray sem marca.
- `y05_recorte.png` (RECORTE): Toca-discos.
- `y06_recorte.png` (RECORTE): Livro aberto com luz saindo (conhecimento).
- `y07_cena.png` (CENA LARGA): Festa de quadra no Bronx dos anos 70 com caixas de som, público fictício de costas.
- `y08_cena.png` (CENA LARGA): Oficina com jovens fictícios de costas aprendendo em toca-discos.
- `y09_cena.png` (CENA LARGA): Vagão de metrô com grafite abstrato (só formas) parado na estação.

### yt_004 · 20/12 · Antes do rap nacional: bailes black, rádio e o primeiro disco
Quadro: raiz · já temos 19 imagens do Lote 1 · **pedir 4**

- `y00_capa.png` (CAPA): Globo espelhado de baile pendurado sobre pista escura, reflexos amarelos, silhuetas de dançarinos fictícios com cabelo black power.
- `y01_cena.png` (CENA LARGA): Salão de baile black dos anos 70 com equipe de som e caixas empilhadas, público fictício em silhueta.
- `y02_cena.png` (CENA LARGA): Locutor fictício de costas num estúdio de rádio AM antigo, mesa de som e microfone.
- `y03_cena.png` (CENA LARGA): Prensagem de discos: prateleiras com vinis em fábrica antiga, sem marcas.

### yt_012 · 21/12 · Baco Exu do Blues: Bluesman e o prêmio em Cannes
Quadro: faixa · já temos 6 imagens do Lote 1 · **pedir 10**

- `y00_capa.png` (CAPA): Moldura dourada de museu vazia pendurada num muro de Salvador, luz vermelha, sombra de um homem fictício olhando para ela.
- `y01_cena.png` (CENA LARGA): Pelourinho de Salvador com casarões coloridos em preto e branco, ladeira de pedra.
- `y02_cena.png` (CENA LARGA): Galeria de arte com quadros abstratos e público fictício de costas.
- `y03_cena.png` (CENA LARGA): Festival de publicidade à beira-mar com palco e telão (imagem abstrata), sem logos.
- `y04_recorte.png` (RECORTE): Moldura dourada vazia.
- `y05_recorte.png` (RECORTE): Troféu genérico em forma de leão estilizado, sem texto.
- `y06_recorte.png` (RECORTE): Violão de blues antigo.
- `y07_cena.png` (CENA LARGA): Estúdio de gravação escuro com luz azul e piano.
- `y08_cena.png` (CENA LARGA): Salvador vista da Cidade Baixa, com o elevador antigo ao fundo.
- `y09_cena.png` (CENA LARGA): Palco de festival com luzes azuis e plateia fictícia de costas.

### yt_031 · 22/12 · Run-DMC: o dia em que o rap derrubou o muro do rock
Quadro: bronx · já temos 6 imagens do Lote 1 · **pedir 10**

- `y00_capa.png` (CAPA): Parede de tijolos sendo derrubada, com guitarra de um lado e microfone do outro, poeira vermelha.
- `y01_cena.png` (CENA LARGA): Estúdio com guitarra elétrica e toca-discos lado a lado.
- `y02_cena.png` (CENA LARGA): Arena de show dos anos 80 com plateia fictícia de costas.
- `y03_cena.png` (CENA LARGA): Bairro de Queens com casas geminadas.
- `y04_recorte.png` (RECORTE): Guitarra elétrica.
- `y05_recorte.png` (RECORTE): Corrente grossa dourada.
- `y06_recorte.png` (RECORTE): Chapéu fedora preto.
- `y07_cena.png` (CENA LARGA): Rua de Queens com trem elevado ao fundo, anos 80.
- `y08_cena.png` (CENA LARGA): Estúdio de programa musical de TV dos anos 80 com luzes e câmeras.
- `y09_cena.png` (CENA LARGA): Loja de tênis dos anos 80 com prateleiras (sem marcas).

### yt_037 · 23/12 · Lauryn Hill e Missy Elliott: duas mulheres que mudaram o rap
Quadro: mulheres · já temos 12 imagens do Lote 1 · **pedir 7**

- `y00_capa.png` (CAPA): Cinco troféus genéricos dourados enfileirados sob holofote rosa, com microfone no centro.
- `y01_cena.png` (CENA LARGA): Palco de cerimônia com cortina roxa e cinco troféus.
- `y02_cena.png` (CENA LARGA): Clipe futurista: corredor com luzes neon roxas e rosa.
- `y03_cena.png` (CENA LARGA): Salão do Hall da Fama com palco e público fictício de costas.
- `y04_recorte.png` (RECORTE): Troféu genérico dourado.
- `y05_recorte.png` (RECORTE): Óculos escuros futuristas.
- `y06_recorte.png` (RECORTE): Disco de vinil roxo.

### yt_025 · 24/12 · Rap além do eixo: GOG em Brasília e Brô MC's em Dourados
Quadro: quebrada · já temos 18 imagens do Lote 1 · **pedir 4**

- `y00_capa.png` (CAPA): Mapa do Brasil em papel rasgado com dois pontos acesos (centro e oeste), microfone apoiado sobre ele.
- `y01_cena.png` (CENA LARGA): Satélite de Brasília com casas e quadras, céu aberto do cerrado.
- `y02_cena.png` (CENA LARGA): Aldeia na reserva de Dourados com casas simples e céu de fim de tarde, sem pessoas identificáveis.
- `y03_cena.png` (CENA LARGA): Estúdio de música pequeno com paredes de madeira e microfone.

### yt_018 · 25/12 · Como nasce uma batida: sample, scratch, beatbox, boom bap e trap
Quadro: sabia · já temos 24 imagens do Lote 1 · **pedir 4**

- `y00_capa.png` (CAPA): Mão fictícia sobre disco de vinil girando com rastros de luz verde, ao lado de uma MPC com botões acesos.
- `y01_cena.png` (CENA LARGA): Quarto de produtor com computador, teclado e caixas de som, luz verde.
- `y02_cena.png` (CENA LARGA): Loja de discos usados com caixotes cheios de vinis.
- `y03_cena.png` (CENA LARGA): Rapaz fictício de costas fazendo beatbox num palco pequeno com microfone.

### yt_005 · 26/12 · As posses e a Casa do Hip Hop: quando o hip-hop virou escola
Quadro: raiz · já temos 12 imagens do Lote 1 · **pedir 7**

- `y00_capa.png` (CAPA): Mãos de várias pessoas fictícias empilhadas umas sobre as outras em círculo, visto de cima, sobre chão de concreto pintado de amarelo.
- `y01_cena.png` (CENA LARGA): Centro cultural de bairro com oficina de grafite, jovens fictícios de costas pintando um muro abstrato.
- `y02_cena.png` (CENA LARGA): Reunião de coletivo numa garagem: cadeiras em roda, cartazes sem texto, luz de lâmpada.
- `y03_cena.png` (CENA LARGA): Sala de aula de escola pública com toca-discos sobre a mesa do professor.
- `y04_recorte.png` (RECORTE): Fanzine grampeado com rabiscos ilegíveis.
- `y05_recorte.png` (RECORTE): Megafone.
- `y06_recorte.png` (RECORTE): Pilha de livros amarrados com barbante.

### yt_013 · 27/12 · Dear Mama e Juicy: dois clássicos dos anos 90
Quadro: faixa · já temos 11 imagens do Lote 1 · **pedir 8**

- `y00_capa.png` (CAPA): Dois discos de vinil lado a lado com rótulos lisos, um com uma rosa vermelha e outro com uma coroa, sobre mesa de madeira.
- `y01_cena.png` (CENA LARGA): Sala de biblioteca grande e antiga com estantes altas e mesas de leitura.
- `y02_cena.png` (CENA LARGA): Rua de Brooklyn com prédios de tijolo e escadas de incêndio, anos 90.
- `y03_cena.png` (CENA LARGA): Banca de revistas antiga de esquina com revistas de capa sem texto.
- `y04_recorte.png` (RECORTE): Rosa vermelha.
- `y05_recorte.png` (RECORTE): Coroa dourada simples.
- `y06_recorte.png` (RECORTE): Envelope de carta aberto com letra ilegível.
- `y07_cena.png` (CENA LARGA): Estúdio de rádio dos anos 90 com toca-fitas e microfone, sem pessoas.

### yt_032 · 28/12 · Breaking: do papelão no Bronx às Olimpíadas
Quadro: bronx · já temos 18 imagens do Lote 1 · **pedir 4**

- `y00_capa.png` (CAPA): B-boy fictício em silhueta fazendo freeze sobre papelão, com anéis olímpicos substituídos por cinco discos de vinil coloridos.
- `y01_cena.png` (CENA LARGA): Batalha de breaking num ginásio com juízes fictícios de costas.
- `y02_cena.png` (CENA LARGA): Calçada do Bronx com papelão no chão e rádio, anos 80.
- `y03_cena.png` (CENA LARGA): Arena esportiva moderna com pista central iluminada.

### yt_038 · 29/12 · Cardi B e Doechii: as mulheres no topo do Grammy de rap
Quadro: mulheres · já temos 12 imagens do Lote 1 · **pedir 7**

- `y00_capa.png` (CAPA): Sapato de salto brilhante pisando num troféu genérico de estrela, luz rosa e roxa.
- `y01_cena.png` (CENA LARGA): Bairro do Bronx com prédios e escadas de incêndio, luz rosa.
- `y02_cena.png` (CENA LARGA): Cidade de Tampa à beira da baía com palmeiras ao pôr do sol.
- `y03_cena.png` (CENA LARGA): Palco de premiação com plateia em silhueta e luzes roxas.
- `y04_recorte.png` (RECORTE): Sapato de salto brilhante.
- `y05_recorte.png` (RECORTE): Microfone dourado.
- `y06_recorte.png` (RECORTE): Estrelas de giz.

### yt_026 · 30/12 · Rappers que investiram na quebrada: Nipsey Hussle, Chance the Rapper e Jay-Z
Quadro: quebrada · já temos 17 imagens do Lote 1 · **pedir 4**

- `y00_capa.png` (CAPA): Três chaves antigas penduradas num chaveiro sobre mapa de bairro desenhado, luz azul e laranja.
- `y01_cena.png` (CENA LARGA): Esquina de bairro de Los Angeles com loja e palmeiras.
- `y02_cena.png` (CENA LARGA): Escola pública americana com mochilas no corredor.
- `y03_cena.png` (CENA LARGA): Formatura com capelos jogados para o alto, pessoas fictícias de costas.

### yt_019 · 31/12 · Rap no Grammy: do boicote de 1989 aos recordes
Quadro: sabia · já temos 6 imagens do Lote 1 · **pedir 10**

- `y00_capa.png` (CAPA): Cadeira vazia de cerimônia com reserva sem texto, troféu genérico dourado ao lado, luz verde dramática.
- `y01_cena.png` (CENA LARGA): Tapete de cerimônia de premiação com fotógrafos fictícios de costas.
- `y02_cena.png` (CENA LARGA): Sala de TV dos anos 80 com aparelho de tubo ligado (imagem abstrata).
- `y03_cena.png` (CENA LARGA): Bastidor de premiação com cadeiras e microfone, pessoas fictícias de costas.
- `y04_recorte.png` (RECORTE): Troféu genérico em forma de disco dourado (não é o gramofone).
- `y05_recorte.png` (RECORTE): Envelope de premiação fechado.
- `y06_recorte.png` (RECORTE): Televisor de tubo antigo.
- `y07_cena.png` (CENA LARGA): Plateia de cerimônia em silhueta com holofotes cruzados.
- `y08_cena.png` (CENA LARGA): Estúdio de gravação com troféus genéricos numa prateleira.
- `y09_cena.png` (CENA LARGA): Sala de imprensa com microfones sobre uma mesa.

### yt_006 · 01/01 · Sabotage: o rap que entrou no cinema
Quadro: raiz · já temos 6 imagens do Lote 1 · **pedir 10**

- `y00_capa.png` (CAPA): Claquete de cinema aberta em frente a um morro de São Paulo ao anoitecer, luz amarela de poste.
- `y01_cena.png` (CENA LARGA): Set de filmagem de rua com câmera de cinema e refletor, equipe fictícia de costas.
- `y02_cena.png` (CENA LARGA): Viela de favela paulistana com escadaria e casas de bloco, fim de tarde.
- `y03_cena.png` (CENA LARGA): Sala de cinema com tela acesa (imagem abstrata) e poltronas vazias.
- `y04_recorte.png` (RECORTE): Câmera de cinema antiga em tripé.
- `y05_recorte.png` (RECORTE): Microfone de estúdio com tela anti-sopro.
- `y06_recorte.png` (RECORTE): Rolo de filme 35 mm.
- `y07_cena.png` (CENA LARGA): Estúdio de gravação simples dos anos 90 com mesa de som e microfone, sem pessoas.
- `y08_cena.png` (CENA LARGA): Avenida paulistana à noite com faróis borrados e prédios em silhueta.
- `y09_cena.png` (CENA LARGA): Gravação de cena de filme numa laje de periferia, equipe fictícia de costas.

### yt_014 · 02/01 · Kendrick Lamar: Alright, DAMN. e o Pulitzer
Quadro: faixa · já temos 11 imagens do Lote 1 · **pedir 8**

- `y00_capa.png` (CAPA): Poste de luz numa rua de Compton ao entardecer, com uma silhueta fictícia equilibrada no topo, céu vermelho.
- `y01_cena.png` (CENA LARGA): Passeata pacífica com pessoas fictícias de costas e cartazes sem texto, rua larga.
- `y02_cena.png` (CENA LARGA): Biblioteca universitária com medalha sobre uma mesa de madeira.
- `y03_cena.png` (CENA LARGA): Sala de jazz com saxofone, piano e baixo acústico, sem pessoas.
- `y04_recorte.png` (RECORTE): Saxofone.
- `y05_recorte.png` (RECORTE): Medalha dourada lisa com fita.
- `y06_recorte.png` (RECORTE): Cartaz em branco de protesto.
- `y07_cena.png` (CENA LARGA): Rua de Compton com casas baixas e palmeiras ao entardecer.

### yt_033 · 03/01 · Os filmes e a TV que espalharam o hip-hop: Wild Style, Beat Street e Yo! MTV Raps
Quadro: bronx · já temos 18 imagens do Lote 1 · **pedir 4**

- `y00_capa.png` (CAPA): Televisor de tubo e projetor de cinema lado a lado, ambos projetando luz vermelha sobre uma parede de tijolos.
- `y01_cena.png` (CENA LARGA): Fila de cinema de rua nos anos 80 com pessoas fictícias de costas.
- `y02_cena.png` (CENA LARGA): Sala de estar dos anos 80 com família fictícia de costas vendo TV.
- `y03_cena.png` (CENA LARGA): Estúdio de TV com câmeras e cenário de grafite abstrato.

### yt_039 · 04/01 · Nova geração: Flora Matos, Tássia Reis, Drik Barbosa e Tasha & Tracie
Quadro: mulheres · já temos 24 imagens do Lote 1 · **pedir 4**

- `y00_capa.png` (CAPA): Quatro microfones modernos cruzados em estrela, luz de palco rosa, papel amassado roxo.
- `y01_cena.png` (CENA LARGA): Palco de festival com luzes rosa e público fictício em silhueta.
- `y02_cena.png` (CENA LARGA): Zona norte de São Paulo ao entardecer com casas no morro.
- `y03_cena.png` (CENA LARGA): Estúdio caseiro com notebook, microfone e luzes de LED roxas.

### yt_027 · 05/01 · Hip-hop que salva vidas: Hip Hop Public Health e Nas em Harvard
Quadro: quebrada · já temos 12 imagens do Lote 1 · **pedir 7**

- `y00_capa.png` (CAPA): Estetoscópio enrolado num microfone sobre um livro de universidade, luz azul e laranja.
- `y01_cena.png` (CENA LARGA): Sala de aula infantil com crianças fictícias de costas assistindo desenho.
- `y02_cena.png` (CENA LARGA): Campus universitário antigo com prédio de tijolos e árvores no outono.
- `y03_cena.png` (CENA LARGA): Consultório médico com coração anatômico de modelo sobre a mesa.
- `y04_recorte.png` (RECORTE): Coração anatômico estilizado.
- `y05_recorte.png` (RECORTE): Estetoscópio.
- `y06_recorte.png` (RECORTE): Capelo sobre pilha de livros.

### yt_020 · 06/01 · O rap ganhou os palcos: Broadway, Kennedy Center e o Hall da Fama dos Compositores
Quadro: sabia · já temos 17 imagens do Lote 1 · **pedir 4**

- `y00_capa.png` (CAPA): Cortina vermelha de teatro se abrindo e revelando um microfone de rap sob holofote verde.
- `y01_cena.png` (CENA LARGA): Teatro da Broadway por dentro com plateia fictícia de costas e palco iluminado.
- `y02_cena.png` (CENA LARGA): Salão de gala com lustres e mesas redondas, sem logos.
- `y03_cena.png` (CENA LARGA): Mesa de compositor com folhas de letras ilegíveis, caneta-tinteiro e lâmpada.

### yt_007 · 07/01 · Rappin' Hood e o samba no rap
Quadro: raiz · já temos 6 imagens do Lote 1 · **pedir 10**

- `y00_capa.png` (CAPA): Pandeiro e microfone lado a lado sobre mesa de bar de samba, luz amarela quente, fundo de roda de samba desfocada.
- `y01_cena.png` (CENA LARGA): Roda de samba de fundo de quintal com músicos fictícios de costas, cavaquinho e surdo.
- `y02_cena.png` (CENA LARGA): Bairro de Heliópolis visto do alto, casas de bloco e telhados, entardecer.
- `y03_cena.png` (CENA LARGA): Palco de show com banda de samba e um MC fictício de costas ao centro.
- `y04_recorte.png` (RECORTE): Cavaquinho.
- `y05_recorte.png` (RECORTE): Surdo de samba.
- `y06_recorte.png` (RECORTE): Chapéu panamá.
- `y07_cena.png` (CENA LARGA): Estúdio de gravação com pandeiro e microfone lado a lado.
- `y08_cena.png` (CENA LARGA): Estúdio de rádio com microfone antigo e fones, sem pessoas.
- `y09_cena.png` (CENA LARGA): Quadra de escola de samba com bandeiras lisas e bateria fictícia de costas.

### yt_015 · 08/01 · Lose Yourself: como o rap chegou ao Oscar
Quadro: faixa · já temos 6 imagens do Lote 1 · **pedir 10**

- `y00_capa.png` (CAPA): Troféu dourado genérico em forma de estrela sobre poltrona vazia de cinema, holofote vermelho, fundo escuro.
- `y01_cena.png` (CENA LARGA): Rua de Detroit no inverno com fábricas e casas antigas, neve suja.
- `y02_cena.png` (CENA LARGA): Batalha de rima em casa de show escura, plateia fictícia de costas, luz vermelha.
- `y03_cena.png` (CENA LARGA): Teatro de cerimônia de gala com palco iluminado e poltronas vazias.
- `y04_recorte.png` (RECORTE): Claquete de cinema.
- `y05_recorte.png` (RECORTE): Folha de caderno amassada com letra ilegível.
- `y06_recorte.png` (RECORTE): Moletom com capuz dobrado.
- `y07_cena.png` (CENA LARGA): Fábrica de automóveis antiga de Detroit vista de fora, chaminés e neve.
- `y08_cena.png` (CENA LARGA): Casa móvel num estacionamento no inverno.
- `y09_cena.png` (CENA LARGA): Estúdio de gravação com cabine de voz iluminada.

### yt_034 · 09/01 · Super Bowl 2022: o hip-hop no maior palco dos EUA
Quadro: bronx · já temos 6 imagens do Lote 1 · **pedir 10**

- `y00_capa.png` (CAPA): Estádio visto de cima à noite com palco aceso em vermelho no meio do gramado, fogos subindo.
- `y01_cena.png` (CENA LARGA): Palco montado como quarteirão de casas brancas no meio do campo.
- `y02_cena.png` (CENA LARGA): Bastidores de show com cases de equipamento e cabos.
- `y03_cena.png` (CENA LARGA): Cerimônia de premiação de TV com palco e plateia em silhueta.
- `y04_recorte.png` (RECORTE): Bola de futebol americano sem marca.
- `y05_recorte.png` (RECORTE): Mesa de DJ grande.
- `y06_recorte.png` (RECORTE): Fogos de artifício vermelhos.
- `y07_cena.png` (CENA LARGA): Estádio à noite visto de fora com luzes acesas.
- `y08_cena.png` (CENA LARGA): Palco sendo montado no gramado por equipe fictícia de costas.
- `y09_cena.png` (CENA LARGA): Arquibancada em silhueta com luzes de celular acesas.
