# RapVoz TikTok — Lote 3 (vídeos 181 a 270): pedido de imagens no formato 2.0

Arquivo único para o Codex. Traz o texto **"Meu pedido"**, as **instruções de imagem** (com a **ABERTURA** em tela cheia), o **calendário** dos dias 61 a 90 e os **pedidos de imagem dos 90 vídeos novos**. No fim, a **lista de conferência** com a contagem exata e o **prompt de verificação**.

**Total deste lote: 540 imagens novas** (90 vídeos × 6).

Os roteiros, a checagem de 3 fontes e a narração eu faço antes da montagem; o Codex não precisa deles para gerar as imagens. A frase-gancho de cada vídeo aparece aqui só para orientar a composição da abertura: **ela não vai escrita na imagem**, eu coloco o texto na edição.

---

## 0. Meu pedido (colar no Codex)

```
Este pedido é meu. Quero que você execute as instruções do arquivo anexo "rapvoz_lote3_pedido.md".

1. Siga a seção "1. Instruções de imagem". Os arquivos fundo_01.png de cada quadro, que estou anexando, continuam sendo a referência de estilo. Mantenha o mesmo acabamento, recorte e transparência do lote anterior.
2. Como no lote 2, cada vídeo tem uma ABERTURA (g00_abertura.png), em tela cheia 1080 x 1920, sem transparência. Leia com atenção as regras dela na seção 1.
3. Gere a seção 3: os 90 vídeos novos, na ordem em que aparecem (do rv_faixa_031 ao rv_mulheres_045). Cada um tem exatamente 6 imagens: g00_abertura + c01 a c05.
4. Use exatamente os nomes de arquivo e os tamanhos pedidos e salve em rapvoz_videos/<id_do_video>/imagens/. Ao terminar cada vídeo, crie rapvoz_videos/<id_do_video>/manifest.md e um preview.png (prancha com as 6 imagens).
5. Pessoas reais (artistas): ilustração com traço desenhado visível (lápis, nanquim ou giz), nunca com aparência de fotografia. Isso é obrigatório. Nenhum texto legível em nenhuma imagem.
5b. Se um retrato de pessoa real for bloqueado (moderação de figura pública), não tente de novo com o mesmo pedido: gere no lugar, com o MESMO nome de arquivo, um RECORTE de microfone de mão com um objeto ligado ao tema do vídeo, nas cores do quadro, e anote a troca no manifest.md e no relatório de verificação.
6. Não precisa me mostrar cada vídeo antes de seguir: gere tudo em sequência. No fim, compacte a pasta rapvoz_videos inteira num único zip chamado rapvoz_lote3.zip.
7. Se precisar dividir, entregue em partes por dia de calendário: dias 61 a 70, 71 a 80 e 81 a 90. Não pule nenhum arquivo e não mude nomes.
8. Se não conseguir salvar direto numa pasta do meu computador, me diga exatamente quais arquivos baixar, com que nome e em qual pasta salvar.
```

---

## 1. Instruções de imagem

**Estilo.** O mesmo do lote anterior: colagem editorial de papel rasgado, recortes de jornal e revista, retícula, textura de papel, fita adesiva, contornos brancos de recorte. Use a paleta do quadro e o `fundo_01.png` do quadro como referência.

| Quadro | Cores |
|---|---|
| Raiz | amarelo #FFD500 + preto |
| Por trás da faixa | vermelho #E93335 + preto |
| Você sabia? | verde #32E65A + preto |
| Quebrada que transforma | azul #0057FF + laranja #FF7A00 |
| Do Bronx pro mundo | vermelho #E53935 + preto |
| Mulheres no mic | roxo #7C3AED + rosa #FF2E88 |

### ABERTURA (g00_abertura.png)

É o primeiro quadro do vídeo. A análise dos primeiros vídeos mostrou que a maioria das pessoas sai **no primeiro segundo**, então essa imagem precisa fazer o dedo parar de rolar.

- **Formato:** PNG **1080 × 1920 px**, tela cheia, **sem transparência** (fundo preenchido até as bordas).
- **Um assunto só, grande e forte:** o objeto ou a cena descrita ocupa o centro e a parte de baixo, de **y ≈ 700 até y ≈ 1500**. Close, ângulo dramático (de baixo, de cima ou macro), contraste alto, cor do quadro bem saturada.
- **Faixa de cima mais calma:** de **y ≈ 260 até y ≈ 700**, deixe uma área mais lisa e escura (papel rasgado escuro, céu, parede, sombra), sem detalhe importante. É ali que eu coloco a frase-gancho em letras grandes.
- **Bordas:** os **250 px de cima**, os **420 px de baixo** e os **150 px da direita** ficam cobertos pelos botões do TikTok. Só textura e fundo ali, nada importante.
- **Sem texto, sem números, sem logos**, como todas as outras.
- **Com pessoa real:** pode ser retrato desenhado em close, sempre com traço visível (lápis, nanquim, giz), nunca aparência de foto.

### Tipos que continuam iguais

- **CENA**: PNG 1000 × 1250 px, fundo transparente, a cena dentro de uma folha de papel rasgado (bordas irregulares).
- **RECORTE**: PNG com fundo transparente, lado maior 1400 px, objeto recortado com borda branca de uns 12 px, como figurinha de papel.
- **RECORTE (pessoa real)**: mesmo formato do recorte, sempre desenho com traço visível (lápis, nanquim ou giz), nunca aparência de foto, respeitoso.

### Regras que valem para todas as imagens

1. Nenhum texto legível: nada de letras, números, placas, logos ou títulos. Onde houver papel escrito, use rabiscos ilegíveis.
2. Nenhuma marca registrada: sem gramofone do Grammy, sem logos de festival, gravadora, rede social, jogo ou marca de roupa e tênis (nem as três listras), sem capas de disco reais e sem reproduzir obras de grafiteiros reais.
3. Pessoas reais: só ilustração com traço desenhado visível. A ideia é o público reconhecer quem é, não fazer retrato fiel. Não copie fotos conhecidas. Sempre representar como adulto.
4. Pessoas privadas (público, crianças, familiares) aparecem só como silhueta, de costas ou de longe.
5. Transparência real (canal alfa) em CENA e RECORTE. Não use fundo branco ou xadrez desenhado.
6. Não precisa desenhar setas, círculos, coroas ou textos: isso entra na edição.
7. Retrato bloqueado por figura pública: troque por um recorte de objeto com o mesmo nome de arquivo (veja o item 5b do pedido) e siga em frente.

**Onde salvar.** `rapvoz_videos/<id_do_video>/imagens/<nome_do_arquivo>.png` + `rapvoz_videos/<id_do_video>/manifest.md` + `rapvoz_videos/<id_do_video>/preview.png`.

---

## 2. Calendário (dias 61 a 90)

Três vídeos por dia, sempre de quadros diferentes. Os Lotes 1 e 2 ocupam os dias 1 a 60; os dias 61 a 90 são dos 90 vídeos novos. As datas reais eu acerto na hora de agendar.

| Dia | Hora | ID | Quadro | Tema |
|---|---|---|---|---|
| 61 | 13h | rv_faixa_031 | Por trás da faixa | Fim de Semana no Parque (Racionais, 1993) |
| 61 | 15h | rv_quebrada_031 | Quebrada que transforma | Instituto Favela da Paz (Jardim Ângela, SP) |
| 61 | 18h | rv_bronx_031 | Do Bronx pro mundo | Mas Que Nada (Black Eyed Peas e Sérgio Mendes, 2006) |
| 62 | 13h | rv_raiz_031 | Raiz | RZO e a zona oeste de São Paulo |
| 62 | 15h | rv_sabia_031 | Você sabia? | O que é BPM e por que o rap tem um andamento próprio |
| 62 | 18h | rv_mulheres_031 | Mulheres no mic | Negra Li: da RZO ao cinema |
| 63 | 13h | rv_faixa_032 | Por trás da faixa | Ainda Há Tempo (Criolo, 2006) |
| 63 | 15h | rv_quebrada_032 | Quebrada que transforma | Agência Solano Trindade (Campo Limpo, SP) |
| 63 | 18h | rv_bronx_032 | Do Bronx pro mundo | Beautiful (Snoop Dogg e Pharrell, 2003) |
| 64 | 13h | rv_raiz_032 | Raiz | Nelson Triunfo, o homem-árvore |
| 64 | 15h | rv_sabia_032 | Você sabia? | O que é refrão (hook) e por que ele gruda |
| 64 | 18h | rv_mulheres_032 | Mulheres no mic | Stefanie |
| 65 | 13h | rv_faixa_033 | Por trás da faixa | Folhas (BK’, 2017) |
| 65 | 15h | rv_quebrada_033 | Quebrada que transforma | Ação Educativa e o hip-hop |
| 65 | 18h | rv_bronx_033 | Do Bronx pro mundo | Wavin' Flag (K'naan, Copa de 2010) |
| 66 | 13h | rv_raiz_033 | Raiz | Dexter e o 509-E |
| 66 | 15h | rv_sabia_033 | Você sabia? | O que é feat (participação especial) |
| 66 | 18h | rv_mulheres_033 | Mulheres no mic | Ebony |
| 67 | 13h | rv_faixa_034 | Por trás da faixa | Capítulo 4, Versículo 3 (Racionais, 1997) |
| 67 | 15h | rv_quebrada_034 | Quebrada que transforma | Museu de Favela (Pavão-Pavãozinho, Rio) |
| 67 | 18h | rv_bronx_034 | Do Bronx pro mundo | Straight Outta Compton (N.W.A, 1988) |
| 68 | 13h | rv_raiz_034 | Raiz | Câmbio Negro e o rap de Ceilândia |
| 68 | 15h | rv_sabia_034 | Você sabia? | O que é a cappella no rap |
| 68 | 18h | rv_mulheres_034 | Mulheres no mic | Duquesa |
| 69 | 13h | rv_faixa_035 | Por trás da faixa | Hoje Cedo (Emicida e Pitty, 2013) |
| 69 | 15h | rv_quebrada_035 | Quebrada que transforma | Taça das Favelas (CUFA) |
| 69 | 18h | rv_bronx_035 | Do Bronx pro mundo | Paid in Full (Eric B. & Rakim, 1987) |
| 70 | 13h | rv_raiz_035 | Raiz | Manos e Minas, o programa da TV Cultura |
| 70 | 15h | rv_sabia_035 | Você sabia? | O que é drill |
| 70 | 18h | rv_mulheres_035 | Mulheres no mic | Budah |
| 71 | 13h | rv_faixa_036 | Por trás da faixa | Convoque Seu Buda (Criolo, 2014) |
| 71 | 15h | rv_quebrada_036 | Quebrada que transforma | Fábricas de Cultura (SP) |
| 71 | 18h | rv_bronx_036 | Do Bronx pro mundo | Enter the Wu-Tang (36 Chambers) (1993) |
| 72 | 13h | rv_raiz_036 | Raiz | Revista Pode Crê! (1993) |
| 72 | 15h | rv_sabia_036 | Você sabia? | O que é grime |
| 72 | 18h | rv_mulheres_036 | Mulheres no mic | Clara Lima |
| 73 | 13h | rv_faixa_037 | Por trás da faixa | Olho de Tigre (Djonga, 2017) |
| 73 | 15h | rv_quebrada_037 | Quebrada que transforma | Nós do Morro (Vidigal, Rio) |
| 73 | 18h | rv_bronx_037 | Do Bronx pro mundo | The Chronic (Dr. Dre, 1992) |
| 74 | 13h | rv_raiz_037 | Raiz | Mano Brown e o Boogie Naipe (2016) |
| 74 | 15h | rv_sabia_037 | Você sabia? | O que é lo-fi hip-hop |
| 74 | 18h | rv_mulheres_037 | Mulheres no mic | Cynthia Luz |
| 75 | 13h | rv_faixa_038 | Por trás da faixa | Jesus Chorou (Racionais, 2002) |
| 75 | 15h | rv_quebrada_038 | Quebrada que transforma | Casa de Cultura Hip Hop de Esteio (RS) |
| 75 | 18h | rv_bronx_038 | Do Bronx pro mundo | It Takes a Nation of Millions to Hold Us Back (Public Enemy, 1988) |
| 76 | 13h | rv_raiz_038 | Raiz | Cores & Valores (Racionais, 2014) |
| 76 | 15h | rv_sabia_038 | Você sabia? | Por que um sample precisa de autorização |
| 76 | 18h | rv_mulheres_038 | Mulheres no mic | Kmila CDD |
| 77 | 13h | rv_faixa_039 | Por trás da faixa | Um Bom Lugar (Sabotage) |
| 77 | 15h | rv_quebrada_039 | Quebrada que transforma | O pedido para o hip-hop virar patrimônio cultural |
| 77 | 18h | rv_bronx_039 | Do Bronx pro mundo | Please Hammer, Don't Hurt 'Em (MC Hammer, 1990) |
| 78 | 13h | rv_raiz_039 | Raiz | Castelos & Ruínas (BK, 2016) |
| 78 | 15h | rv_sabia_039 | Você sabia? | O que é métrica no rap |
| 78 | 18h | rv_mulheres_039 | Mulheres no mic | Atitude Feminina (Brasília) |
| 79 | 13h | rv_faixa_040 | Por trás da faixa | Da Ponte pra Cá (Racionais, 2002) |
| 79 | 15h | rv_quebrada_040 | Quebrada que transforma | Biblioteca Caminhos da Leitura (Parelheiros, SP) |
| 79 | 18h | rv_bronx_040 | Do Bronx pro mundo | Kool Moe Dee contra Busy Bee (1981) |
| 80 | 13h | rv_raiz_040 | Raiz | Esú (Baco Exu do Blues, 2017) |
| 80 | 15h | rv_sabia_040 | Você sabia? | Batalha de sangue e batalha de conhecimento |
| 80 | 18h | rv_mulheres_040 | Mulheres no mic | Lívia Cruz |
| 81 | 13h | rv_faixa_041 | Por trás da faixa | Brasil com P (GOG) |
| 81 | 15h | rv_quebrada_041 | Quebrada que transforma | Sarau-Vá (Ceilândia, DF) |
| 81 | 18h | rv_bronx_041 | Do Bronx pro mundo | The College Dropout (Kanye West, 2004) |
| 82 | 13h | rv_raiz_041 | Raiz | Ladrão (Djonga, 2019) |
| 82 | 15h | rv_sabia_041 | Você sabia? | EP, LP e single: qual a diferença |
| 82 | 18h | rv_mulheres_041 | Mulheres no mic | Ajuliacosta |
| 83 | 13h | rv_faixa_042 | Por trás da faixa | Não É Sério (Charlie Brown Jr. e Negra Li, 2000) |
| 83 | 15h | rv_quebrada_042 | Quebrada que transforma | G10 Favelas (Paraisópolis) |
| 83 | 18h | rv_bronx_042 | Do Bronx pro mundo | Gasolina (Daddy Yankee, 2004) e o rap em espanhol |
| 84 | 13h | rv_raiz_042 | Raiz | SNJ (Somos Nós a Justiça) |
| 84 | 15h | rv_sabia_042 | Você sabia? | O que é rima interna |
| 84 | 18h | rv_mulheres_042 | Mulheres no mic | Hard Core (Lil' Kim, 1996) |
| 85 | 13h | rv_faixa_043 | Por trás da faixa | Triunfo (Emicida, 2008) |
| 85 | 15h | rv_quebrada_043 | Quebrada que transforma | Centro Cultural da Juventude (Vila Nova Cachoeirinha, SP) |
| 85 | 18h | rv_bronx_043 | Do Bronx pro mundo | Killing Me Softly (Fugees, 1996) |
| 86 | 13h | rv_raiz_043 | Raiz | Kamau e o rap dos anos 2000 |
| 86 | 15h | rv_sabia_043 | Você sabia? | O que é turntablism |
| 86 | 18h | rv_mulheres_043 | Mulheres no mic | Pink Friday (Nicki Minaj, 2010) |
| 87 | 13h | rv_faixa_044 | Por trás da faixa | Rap da Felicidade (Cidinho e Doca, 1995) |
| 87 | 15h | rv_quebrada_044 | Quebrada que transforma | Redes da Maré (Rio) |
| 87 | 18h | rv_bronx_044 | Do Bronx pro mundo | Donuts (J Dilla, 2006) |
| 88 | 13h | rv_raiz_044 | Raiz | Da Guedes e o rap de Porto Alegre |
| 88 | 15h | rv_sabia_044 | Você sabia? | O que é ad-lib |
| 88 | 18h | rv_mulheres_044 | Mulheres no mic | Ms. Dynamite e o Mercury Prize (2002) |
| 89 | 13h | rv_faixa_045 | Por trás da faixa | Vida Loka, Parte I (Racionais, 2002) |
| 89 | 15h | rv_quebrada_045 | Quebrada que transforma | Casa de Cultura Hip Hop Curitiba |
| 89 | 18h | rv_bronx_045 | Do Bronx pro mundo | Get Rich or Die Tryin' (50 Cent, 2003) |
| 90 | 13h | rv_raiz_045 | Raiz | Criolo e Emicida ao vivo (2013) |
| 90 | 15h | rv_sabia_045 | Você sabia? | O que é rap consciente |
| 90 | 18h | rv_mulheres_045 | Mulheres no mic | Laila's Wisdom (Rapsody, 2017) |

---

## 3. Pedidos de imagem (90 vídeos novos)

### rv_faixa_031 — Fim de Semana no Parque (Racionais, 1993)

- **Quadro:** Por trás da faixa · **Dia 61, 13h**
- **Estilo:** igual ao fundo_01 do quadro Por trás da faixa (caderno creme, vermelho #E93335, foto P&B, equipamento analógico de estúdio, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "Um domingo na quebrada virou clássico"
- **Salvar em:** rapvoz_videos/rv_faixa_031/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Balanço de parquinho vazio em close, corrente enferrujada, luz vermelha de fim de tarde, céu escuro de papel rasgado, poeira no ar. |
| c01_brown.png | RECORTE (pessoa real) | Rapper paulistano dos anos 90 de boné e jaqueta, olhar sério para o lado, braços cruzados. Referência: Mano Brown nos anos 90. |
| c02_cena.png | CENA | Praça de bairro da periferia de São Paulo num domingo ensolarado, crianças fictícias de longe jogando bola, casas sem reboco ao fundo. |
| c03_bola.png | RECORTE | Bola de futebol de couro gasta, costuras aparentes. |
| c04_cena.png | CENA | Muro alto com grade separando um clube com piscina de uma rua de terra, vista de fora, sem pessoas. |
| c05_radio.png | RECORTE | Rádio portátil de pilha dos anos 90, antena levantada, sem marca. |

### rv_quebrada_031 — Instituto Favela da Paz (Jardim Ângela, SP)

- **Quadro:** Quebrada que transforma · **Dia 61, 15h**
- **Estilo:** igual ao fundo_01 do quadro Quebrada que transforma (muro cinza, foto P&B de bairro, papel rasgado azul #0057FF e laranja #FF7A00).
- **Gancho (só referência, não escrever na imagem):** "Um estúdio de música no meio da quebrada"
- **Salvar em:** rapvoz_videos/rv_quebrada_031/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Bateria de instrumentos reciclados em close, baldes e latas pintados de azul e laranja, luz quente, fundo de muro cinza. |
| c01_cena.png | CENA | Rua do Jardim Ângela, zona sul de São Paulo, casas subindo o morro, fim de tarde. |
| c02_cena.png | CENA | Pequeno estúdio comunitário com instrumentos e jovens fictícios de costas tocando. |
| c03_painel.png | RECORTE | Placa solar pequena sobre um telhado de laje. |
| c04_tambor.png | RECORTE | Tambor feito de balde azul com baquetas. |
| c05_cena.png | CENA | Horta comunitária num terraço com a cidade ao fundo. |

### rv_bronx_031 — Mas Que Nada (Black Eyed Peas e Sérgio Mendes, 2006)

- **Quadro:** Do Bronx pro mundo · **Dia 61, 18h**
- **Estilo:** igual ao fundo_01 do quadro Do Bronx pro mundo (preto, vermelho #E53935, foto P&B dura com retícula, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "Um clássico brasileiro virou hit de hip-hop"
- **Salvar em:** rapvoz_videos/rv_bronx_031/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Pandeiro e toca-discos lado a lado em close, luz vermelha forte, fundo preto com retícula e papel rasgado verde e amarelo discreto. |
| c01_sergio.png | RECORTE (pessoa real) | Pianista brasileiro mais velho de cabelo grisalho e óculos, sorrindo ao piano. Referência: Sérgio Mendes. |
| c02_grupo.png | RECORTE (pessoa real) | Grupo de hip-hop americano com quatro integrantes de roupas coloridas dos anos 2000, posando juntos. Referência: Black Eyed Peas por volta de 2006. |
| c03_cena.png | CENA | Calçadão de Copacabana com ondas desenhadas no chão, visto de cima. |
| c04_piano.png | RECORTE | Piano de cauda preto visto de lado. |
| c05_vinil.png | RECORTE | LP de vinil com selo vermelho liso. |

### rv_raiz_031 — RZO e a zona oeste de São Paulo

- **Quadro:** Raiz · **Dia 62, 13h**
- **Estilo:** igual ao fundo_01 do quadro Raiz (preto, papel de jornal, amarelo #FFD500, foto P&B com retícula, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "Da zona oeste de SP pro Brasil"
- **Salvar em:** rapvoz_videos/rv_raiz_031/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Trilhos de trem em perspectiva de baixo, convergindo para o horizonte, luz amarela forte de um poste, fundo preto com retícula. |
| c01_rzo.png | RECORTE (pessoa real) | Grupo de rap paulistano dos anos 90, três jovens de boné e roupas largas, de pé numa estação. Referência: RZO (Rapaziada da Zona Oeste). |
| c02_cena.png | CENA | Estação de trem de subúrbio na zona oeste de São Paulo, plataforma, pessoas fictícias de costas. |
| c03_cena.png | CENA | Rua de Pirituba com casas de muro baixo e morro ao fundo, fim de tarde. |
| c04_vinil.png | RECORTE | LP de vinil com selo amarelo liso. |
| c05_bone.png | RECORTE | Boné preto liso dos anos 90, aba curva. |

### rv_sabia_031 — O que é BPM e por que o rap tem um andamento próprio

- **Quadro:** Você sabia? · **Dia 62, 15h**
- **Estilo:** igual ao fundo_01 do quadro Você sabia? (preto, verde #32E65A, foto P&B com retícula forte, papel rasgado, clima de revista de curiosidades).
- **Gancho (só referência, não escrever na imagem):** "Por que tanto rap tem o mesmo ritmo?"
- **Salvar em:** rapvoz_videos/rv_sabia_031/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Metrônomo antigo de madeira em close com o pêndulo em movimento borrado, luz verde forte lateral, fundo preto com retícula. |
| c01_metronomo.png | RECORTE | Metrônomo de madeira com pêndulo de metal. |
| c02_cena.png | CENA | Produtor fictício de costas mexendo num sampler com luzes verdes, estúdio escuro. |
| c03_coracao.png | RECORTE | Coração anatômico desenhado em estilo de gravura, com linhas de batimento ao redor (sem números). |
| c04_cena.png | CENA | Pista de dança com pessoas fictícias balançando a cabeça no mesmo ritmo, luz verde. |
| c05_bumbo.png | RECORTE | Bumbo de bateria visto de frente, pele lisa sem logo. |

### rv_mulheres_031 — Negra Li: da RZO ao cinema

- **Quadro:** Mulheres no mic · **Dia 62, 18h**
- **Estilo:** igual ao fundo_01 do quadro Mulheres no mic (roxo #7C3AED, rosa #FF2E88, papel amassado, retícula, luz de palco, giz colorido).
- **Gancho (só referência, não escrever na imagem):** "Ela começou no grupo e chegou às telas"
- **Salvar em:** rapvoz_videos/rv_mulheres_031/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Claquete de cinema aberta em close com um microfone apoiado nela, luz rosa e roxa, fundo escuro com retícula. |
| c01_negrali.png | RECORTE (pessoa real) | Cantora e rapper paulistana de cabelo trançado, sorriso aberto, microfone na mão. Referência: Negra Li. |
| c02_cena.png | CENA | Brasilândia, zona norte de São Paulo, ladeira com casas ao entardecer. |
| c03_claquete.png | RECORTE | Claquete de cinema aberta, sem texto. |
| c04_cena.png | CENA | Set de filmagem com câmera e luzes, equipe fictícia de costas. |
| c05_microfone.png | RECORTE | Microfone de mão com cabo rosa. |

### rv_faixa_032 — Ainda Há Tempo (Criolo, 2006)

- **Quadro:** Por trás da faixa · **Dia 63, 13h**
- **Estilo:** igual ao fundo_01 do quadro Por trás da faixa (caderno creme, vermelho #E93335, foto P&B, equipamento analógico de estúdio, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "A música que deu nome ao primeiro disco"
- **Salvar em:** rapvoz_videos/rv_faixa_032/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Relógio de bolso aberto em close, ponteiros parados, corrente caindo para baixo, luz vermelha lateral, fundo preto. |
| c01_criolo.png | RECORTE (pessoa real) | Rapper paulistano de barba, gorro e camiseta larga, olhar calmo, segurando um microfone junto ao peito. Referência: Criolo no começo da carreira. |
| c02_cena.png | CENA | Rua do Grajaú, zona sul de São Paulo, ao entardecer, morro com casas e fios, sem placas. |
| c03_relogio.png | RECORTE | Despertador de corda antigo, de metal, com dois sininhos em cima. |
| c04_cena.png | CENA | Pequeno palco de bar com luz vermelha e um microfone no pedestal, plateia fictícia de costas. |
| c05_caderno.png | RECORTE | Caderno de rimas aberto com escrita ilegível e uma caneta azul. |

### rv_quebrada_032 — Agência Solano Trindade (Campo Limpo, SP)

- **Quadro:** Quebrada que transforma · **Dia 63, 15h**
- **Estilo:** igual ao fundo_01 do quadro Quebrada que transforma (muro cinza, foto P&B de bairro, papel rasgado azul #0057FF e laranja #FF7A00).
- **Gancho (só referência, não escrever na imagem):** "Uma agência de cultura feita pela quebrada"
- **Salvar em:** rapvoz_videos/rv_quebrada_032/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Moedas e pequenos ingressos de papel saindo de um cofre de barro quebrado em close, luz laranja, fundo azul escuro rasgado. |
| c01_cena.png | CENA | Casa de cultura colorida numa rua do Campo Limpo, portão aberto, sem placa legível. |
| c02_cena.png | CENA | Feira cultural de rua com barracas e música, pessoas fictícias de costas. |
| c03_cofre.png | RECORTE | Cofre de barro em forma de porquinho, azul. |
| c04_cena.png | CENA | Reunião de coletivo com cadeiras em roda e cartazes sem texto na parede. |
| c05_tambor.png | RECORTE | Tambor de maracatu com cordas laranja. |

### rv_bronx_032 — Beautiful (Snoop Dogg e Pharrell, 2003)

- **Quadro:** Do Bronx pro mundo · **Dia 63, 18h**
- **Estilo:** igual ao fundo_01 do quadro Do Bronx pro mundo (preto, vermelho #E53935, foto P&B dura com retícula, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "O clipe que Snoop Dogg gravou no Brasil"
- **Salvar em:** rapvoz_videos/rv_bronx_032/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Óculos escuros refletindo o Pão de Açúcar ao pôr do sol em close, luz vermelha, fundo preto. |
| c01_snoop.png | RECORTE (pessoa real) | Rapper americano alto e magro de tranças, óculos escuros e camisa larga, sorriso tranquilo. Referência: Snoop Dogg por volta de 2003. |
| c02_pharrell.png | RECORTE (pessoa real) | Cantor e produtor americano de boné e camiseta, sorriso leve. Referência: Pharrell Williams por volta de 2003. |
| c03_cena.png | CENA | Praia do Rio de Janeiro com o Pão de Açúcar ao fundo, fim de tarde. |
| c04_cena.png | CENA | Escadaria colorida do Rio com azulejos sem letras. |
| c05_oculos.png | RECORTE | Óculos escuros grandes, sem marca. |

### rv_raiz_032 — Nelson Triunfo, o homem-árvore

- **Quadro:** Raiz · **Dia 64, 13h**
- **Estilo:** igual ao fundo_01 do quadro Raiz (preto, papel de jornal, amarelo #FFD500, foto P&B com retícula, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "O pernambucano que levou o break pra rua"
- **Salvar em:** rapvoz_videos/rv_raiz_032/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Silhueta de dançarino com um cabelo black enorme em pose de dança, contra uma luz amarela forte, fundo preto com retícula. |
| c01_nelson.png | RECORTE (pessoa real) | Dançarino brasileiro com cabelo black power muito volumoso, roupa dos anos 70, braços abertos dançando. Referência: Nelson Triunfo. |
| c02_cena.png | CENA | Roda de dança na Rua 24 de Maio, centro de São Paulo, anos 80, público fictício em volta. |
| c03_cena.png | CENA | Sertão de Pernambuco com mandacaru e céu aberto, estrada de terra. |
| c04_papelao.png | RECORTE | Pedaço de papelão grande estendido no chão, gasto pelas bordas. |
| c05_radio.png | RECORTE | Rádio gravador grande dos anos 80, sem marca. |

### rv_sabia_032 — O que é refrão (hook) e por que ele gruda

- **Quadro:** Você sabia? · **Dia 64, 15h**
- **Estilo:** igual ao fundo_01 do quadro Você sabia? (preto, verde #32E65A, foto P&B com retícula forte, papel rasgado, clima de revista de curiosidades).
- **Gancho (só referência, não escrever na imagem):** "A parte da música que não sai da cabeça"
- **Salvar em:** rapvoz_videos/rv_sabia_032/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Anzol de pesca grande em close pendurado num fio, luz verde forte, gotas de água, fundo preto. |
| c01_anzol.png | RECORTE | Anzol de pesca de metal com linha enrolada. |
| c02_cena.png | CENA | Show com público fictício de costas cantando junto de braços abertos, luz verde. |
| c03_cerebro.png | RECORTE | Cérebro desenhado em estilo de gravura com notas musicais sem texto ao redor. |
| c04_cena.png | CENA | Pessoa fictícia de fone no ônibus olhando pela janela, vista de trás. |
| c05_disco.png | RECORTE | Disco de vinil girando com marcas de movimento. |

### rv_mulheres_032 — Stefanie

- **Quadro:** Mulheres no mic · **Dia 64, 18h**
- **Estilo:** igual ao fundo_01 do quadro Mulheres no mic (roxo #7C3AED, rosa #FF2E88, papel amassado, retícula, luz de palco, giz colorido).
- **Gancho (só referência, não escrever na imagem):** "Uma voz forte do rap paulistano"
- **Salvar em:** rapvoz_videos/rv_mulheres_032/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Microfone de mão girando no ar em close com rastro de luz rosa, fundo roxo escuro rasgado. |
| c01_stefanie.png | RECORTE (pessoa real) | Rapper paulistana de cabelo cacheado volumoso, brincos grandes, rimando com o braço estendido. Referência: Stefanie (MC Stefanie). |
| c02_cena.png | CENA | Palco de festival à noite com luz roxa, público fictício de costas. |
| c03_cena.png | CENA | Estúdio pequeno com cabine de voz iluminada em rosa. |
| c04_brincos.png | RECORTE | Par de brincos de argola grandes dourados. |
| c05_caderno.png | RECORTE | Caderno de rimas com capa roxa. |

### rv_faixa_033 — Folhas (BK’, 2017)

- **Quadro:** Por trás da faixa · **Dia 65, 13h**
- **Estilo:** igual ao fundo_01 do quadro Por trás da faixa (caderno creme, vermelho #E93335, foto P&B, equipamento analógico de estúdio, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "A faixa de BK que muita gente procura"
- **Salvar em:** rapvoz_videos/rv_faixa_033/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Folhas secas caindo em câmera lenta sobre um microfone de mão deitado no chão, luz vermelha de cima, fundo preto com retícula. |
| c01_bk.png | RECORTE (pessoa real) | Rapper carioca de cabelo curto, corrente fina no pescoço, camiseta preta, olhar firme para frente. Referência: BK (Abebe Bikila). |
| c02_cena.png | CENA | Rua do Rio de Janeiro com uma árvore grande soltando folhas na calçada, prédios baixos ao fundo, sem placas. |
| c03_folha.png | RECORTE | Folha seca grande, amarela e marrom, com nervuras bem marcadas. |
| c04_cena.png | CENA | Estúdio caseiro com luz vermelha, teclado e caixas de som, janela com a cidade à noite. |
| c05_fone.png | RECORTE | Fone de ouvido grande de estúdio, sem marca. |

### rv_quebrada_033 — Ação Educativa e o hip-hop

- **Quadro:** Quebrada que transforma · **Dia 65, 15h**
- **Estilo:** igual ao fundo_01 do quadro Quebrada que transforma (muro cinza, foto P&B de bairro, papel rasgado azul #0057FF e laranja #FF7A00).
- **Gancho (só referência, não escrever na imagem):** "Onde o hip-hop virou sala de aula"
- **Salvar em:** rapvoz_videos/rv_quebrada_033/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Giz de lousa riscando um quadro escuro com formas de toca-discos e microfone em close, poeira de giz, luz laranja, fundo azul. |
| c01_cena.png | CENA | Sala de oficina com jovens fictícios sentados em roda, um toca-discos na mesa, de costas. |
| c02_cena.png | CENA | Prédio de centro cultural no centro de São Paulo, fachada simples sem placa legível. |
| c03_giz.png | RECORTE | Pedaços de giz coloridos azul e laranja. |
| c04_cena.png | CENA | Biblioteca com estantes e almofadas no chão, sem pessoas. |
| c05_caderno.png | RECORTE | Caderno espiral aberto com rabiscos ilegíveis. |

### rv_bronx_033 — Wavin' Flag (K'naan, Copa de 2010)

- **Quadro:** Do Bronx pro mundo · **Dia 65, 18h**
- **Estilo:** igual ao fundo_01 do quadro Do Bronx pro mundo (preto, vermelho #E53935, foto P&B dura com retícula, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "Um rapper somali no hino da Copa"
- **Salvar em:** rapvoz_videos/rv_bronx_033/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Bandeira de pano sem símbolos tremulando contra o vento em close, luz vermelha, bola de futebol desfocada ao fundo, fundo preto. |
| c01_knaan.png | RECORTE (pessoa real) | Rapper de origem somali, magro, cabelo curto, sorriso aberto, braços erguidos. Referência: K’naan. |
| c02_cena.png | CENA | Estádio cheio na África do Sul visto de cima, torcida fictícia colorida. |
| c03_cena.png | CENA | Rua de Mogadíscio desenhada de forma simples, casas brancas e céu azul. |
| c04_bola.png | RECORTE | Bola de futebol branca e preta gasta. |
| c05_vuvuzela.png | RECORTE | Corneta de plástico comprida, sem marca. |

### rv_raiz_033 — Dexter e o 509-E

- **Quadro:** Raiz · **Dia 66, 13h**
- **Estilo:** igual ao fundo_01 do quadro Raiz (preto, papel de jornal, amarelo #FFD500, foto P&B com retícula, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "O rap que nasceu atrás das grades"
- **Salvar em:** rapvoz_videos/rv_raiz_033/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Cadeado aberto pendurado numa grade em close, luz amarela forte entrando de cima, sombras das barras, fundo preto. |
| c01_dexter.png | RECORTE (pessoa real) | Rapper paulistano de cabeça raspada, camiseta branca, olhar firme para frente. Referência: Dexter. |
| c02_cena.png | CENA | Pátio de concreto com muro alto e céu cinza, vista de longe, sem pessoas identificáveis. |
| c03_caderno.png | RECORTE | Caderno de capa dura gasto com folhas de rimas ilegíveis e um lápis curto. |
| c04_cena.png | CENA | Show de rap em praça pública, luz amarela, público fictício de costas. |
| c05_microfone.png | RECORTE | Microfone de mão com cabo amarelo. |

### rv_sabia_033 — O que é feat (participação especial)

- **Quadro:** Você sabia? · **Dia 66, 15h**
- **Estilo:** igual ao fundo_01 do quadro Você sabia? (preto, verde #32E65A, foto P&B com retícula forte, papel rasgado, clima de revista de curiosidades).
- **Gancho (só referência, não escrever na imagem):** "Por que tanta música tem “feat.” no nome?"
- **Salvar em:** rapvoz_videos/rv_sabia_033/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Duas mãos se cumprimentando em close, cada uma segurando um microfone, luz verde forte, fundo preto rasgado. |
| c01_maos.png | RECORTE | Aperto de mãos firme visto de lado. |
| c02_cena.png | CENA | Dois MCs fictícios dividindo o mesmo microfone num palco, de costas para a câmera. |
| c03_cena.png | CENA | Estúdio com duas cabines de voz lado a lado, luz verde. |
| c04_microfones.png | RECORTE | Dois microfones de estúdio lado a lado com filtros. |
| c05_cabos.png | RECORTE | Dois cabos de áudio entrelaçados. |

### rv_mulheres_033 — Ebony

- **Quadro:** Mulheres no mic · **Dia 66, 18h**
- **Estilo:** igual ao fundo_01 do quadro Mulheres no mic (roxo #7C3AED, rosa #FF2E88, papel amassado, retícula, luz de palco, giz colorido).
- **Gancho (só referência, não escrever na imagem):** "A nova geração do rap com flow afiado"
- **Salvar em:** rapvoz_videos/rv_mulheres_033/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Lâmina de tesoura cortando uma fita de seda rosa em close, faíscas, luz roxa, fundo preto. |
| c01_ebony.png | RECORTE (pessoa real) | Rapper brasileira jovem de tranças longas, roupa moderna, olhar confiante. Referência: Ebony (rapper). |
| c02_cena.png | CENA | Show com luz rosa e público fictício de costas com celulares acesos. |
| c03_cena.png | CENA | Quarto com computador e microfone, luz roxa, sem pessoas. |
| c04_tesoura.png | RECORTE | Tesoura dourada aberta. |
| c05_fone.png | RECORTE | Fone de ouvido grande rosa. |

### rv_faixa_034 — Capítulo 4, Versículo 3 (Racionais, 1997)

- **Quadro:** Por trás da faixa · **Dia 67, 13h**
- **Estilo:** igual ao fundo_01 do quadro Por trás da faixa (caderno creme, vermelho #E93335, foto P&B, equipamento analógico de estúdio, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "Ela começa com números sobre a periferia"
- **Salvar em:** rapvoz_videos/rv_faixa_034/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Bíblia antiga de capa preta aberta em close, páginas com escrita ilegível, uma luz vermelha forte cortando de lado, fundo preto. |
| c01_racionais.png | RECORTE (pessoa real) | Quatro rappers paulistanos dos anos 90 lado a lado, bonés e roupas largas, expressões sérias. Referência: Racionais MCs por volta de 1997. |
| c02_cena.png | CENA | Viela da periferia de São Paulo à noite, luz de poste vermelha, muros com textura, sem pichações legíveis. |
| c03_jornal.png | RECORTE | Folha de jornal dobrada com manchetes em rabiscos ilegíveis e um gráfico de barras sem números. |
| c04_cena.png | CENA | Rádio de carro tocando numa rua escura, só a luz do painel acesa, de dentro do carro. |
| c05_vinil.png | RECORTE | Disco de vinil preto com selo vermelho liso, saindo de uma capa lisa preta. |

### rv_quebrada_034 — Museu de Favela (Pavão-Pavãozinho, Rio)

- **Quadro:** Quebrada que transforma · **Dia 67, 15h**
- **Estilo:** igual ao fundo_01 do quadro Quebrada que transforma (muro cinza, foto P&B de bairro, papel rasgado azul #0057FF e laranja #FF7A00).
- **Gancho (só referência, não escrever na imagem):** "Um museu onde as casas são a obra"
- **Salvar em:** rapvoz_videos/rv_quebrada_034/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Parede de casa de favela pintada com um grande painel colorido sem letras, vista de baixo, luz laranja de fim de tarde, céu azul profundo. |
| c01_cena.png | CENA | Favela do Pavão-Pavãozinho vista de cima com o mar de Copacabana ao fundo. |
| c02_cena.png | CENA | Escadaria estreita entre casas com fachadas pintadas, sem letras. |
| c03_pincel.png | RECORTE | Pincel largo sujo de tinta azul e laranja. |
| c04_cena.png | CENA | Mirante no alto do morro com visitantes fictícios de costas. |
| c05_mapa.png | RECORTE | Mapa desenhado à mão com caminhos e casinhas, sem texto. |

### rv_bronx_034 — Straight Outta Compton (N.W.A, 1988)

- **Quadro:** Do Bronx pro mundo · **Dia 67, 18h**
- **Estilo:** igual ao fundo_01 do quadro Do Bronx pro mundo (preto, vermelho #E53935, foto P&B dura com retícula, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "O disco que colocou Compton no mapa"
- **Salvar em:** rapvoz_videos/rv_bronx_034/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Estrada de Los Angeles com palmeiras em perspectiva, céu vermelho de fim de tarde, carro antigo rebaixado em silhueta, fundo preto. |
| c01_grupo.png | RECORTE (pessoa real) | Cinco rappers de Los Angeles do fim dos anos 80, bonés e jaquetas pretas, olhando para baixo para a câmera. Referência: N.W.A por volta de 1988. |
| c02_cena.png | CENA | Rua de Compton com casas baixas e palmeiras, sem placas. |
| c03_carro.png | RECORTE | Carro antigo dos anos 60 rebaixado, sem marca. |
| c04_cena.png | CENA | Show lotado do fim dos anos 80, palco escuro com luz vermelha, público fictício de costas. |
| c05_vinil.png | RECORTE | LP de vinil com selo vermelho liso. |

### rv_raiz_034 — Câmbio Negro e o rap de Ceilândia

- **Quadro:** Raiz · **Dia 68, 13h**
- **Estilo:** igual ao fundo_01 do quadro Raiz (preto, papel de jornal, amarelo #FFD500, foto P&B com retícula, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "O rap de Brasília que gritou primeiro"
- **Salvar em:** rapvoz_videos/rv_raiz_034/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Caixa de som de rua gigante em ângulo de baixo, luz amarela intensa, céu do Planalto escuro, poeira vermelha no ar. |
| c01_grupo.png | RECORTE (pessoa real) | Dupla de rap de Brasília dos anos 90, um MC de boné e um DJ com fones, roupas largas. Referência: Câmbio Negro (X e DJ Jamaika). |
| c02_cena.png | CENA | Ruas largas de Ceilândia com casas baixas e céu enorme, fim de tarde. |
| c03_cena.png | CENA | Festa de rap num ginásio de bairro nos anos 90, luz amarela, público fictício de costas. |
| c04_vinil.png | RECORTE | LP de vinil com selo amarelo liso. |
| c05_fita.png | RECORTE | Fita cassete com etiqueta lisa amarela sem texto. |

### rv_sabia_034 — O que é a cappella no rap

- **Quadro:** Você sabia? · **Dia 68, 15h**
- **Estilo:** igual ao fundo_01 do quadro Você sabia? (preto, verde #32E65A, foto P&B com retícula forte, papel rasgado, clima de revista de curiosidades).
- **Gancho (só referência, não escrever na imagem):** "A voz sozinha, sem nenhuma batida"
- **Salvar em:** rapvoz_videos/rv_sabia_034/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Microfone antigo de estúdio em close, sozinho, luz verde de cima num palco vazio, fundo totalmente preto. |
| c01_microfone.png | RECORTE | Microfone clássico de estúdio, cromado, num suporte aranha. |
| c02_cena.png | CENA | MC fictício rimando sozinho no meio de uma roda, sem caixa de som, de costas. |
| c03_cena.png | CENA | Cabine de gravação vazia com só um microfone e um fone pendurado. |
| c04_ondas.png | RECORTE | Onda sonora desenhada como faixa de papel recortado, sem números. |
| c05_fone.png | RECORTE | Fone de ouvido grande pendurado num gancho. |

### rv_mulheres_034 — Duquesa

- **Quadro:** Mulheres no mic · **Dia 68, 18h**
- **Estilo:** igual ao fundo_01 do quadro Mulheres no mic (roxo #7C3AED, rosa #FF2E88, papel amassado, retícula, luz de palco, giz colorido).
- **Gancho (só referência, não escrever na imagem):** "O rap baiano com coroa na cabeça"
- **Salvar em:** rapvoz_videos/rv_mulheres_034/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Coroa delicada de metal sobre uma almofada de veludo roxo em close, luz rosa, fundo preto com retícula. |
| c01_duquesa.png | RECORTE (pessoa real) | Rapper baiana jovem de cabelo trançado e brincos grandes, olhar firme. Referência: Duquesa (rapper). |
| c02_cena.png | CENA | Feira de Santana ou Salvador à noite, rua com casario, luz roxa. |
| c03_coroa.png | RECORTE | Coroa pequena de metal dourado. |
| c04_cena.png | CENA | Palco de festival com luz rosa, público fictício de costas. |
| c05_microfone.png | RECORTE | Microfone de mão com cabo roxo. |

### rv_faixa_035 — Hoje Cedo (Emicida e Pitty, 2013)

- **Quadro:** Por trás da faixa · **Dia 69, 13h**
- **Estilo:** igual ao fundo_01 do quadro Por trás da faixa (caderno creme, vermelho #E93335, foto P&B, equipamento analógico de estúdio, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "Rap e rock na mesma faixa"
- **Salvar em:** rapvoz_videos/rv_faixa_035/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Guitarra elétrica e microfone de mão cruzados em X em close, luz vermelha forte, fumaça, fundo preto rasgado. |
| c01_emicida.png | RECORTE (pessoa real) | Rapper paulistano de boné e camisa de botão, sorriso leve, microfone na mão. Referência: Emicida por volta de 2013. |
| c02_pitty.png | RECORTE (pessoa real) | Cantora de rock baiana de cabelo escuro curto, roupa preta, olhar intenso. Referência: Pitty por volta de 2013. |
| c03_cena.png | CENA | Quarto de manhã cedo com luz entrando pela janela, cama desarrumada, cidade cinza lá fora. |
| c04_guitarra.png | RECORTE | Guitarra elétrica vermelha e preta, sem marca. |
| c05_xicara.png | RECORTE | Xícara de café fumegando, esmaltada, branca com borda vermelha. |

### rv_quebrada_035 — Taça das Favelas (CUFA)

- **Quadro:** Quebrada que transforma · **Dia 69, 15h**
- **Estilo:** igual ao fundo_01 do quadro Quebrada que transforma (muro cinza, foto P&B de bairro, papel rasgado azul #0057FF e laranja #FF7A00).
- **Gancho (só referência, não escrever na imagem):** "O campeonato que reúne favelas do país"
- **Salvar em:** rapvoz_videos/rv_quebrada_035/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Bola de futebol em campo de terra em close, levantando poeira, luz laranja de refletor, fundo azul escuro. |
| c01_cena.png | CENA | Campo de futebol de várzea no meio de casas, jogadores fictícios de longe. |
| c02_cena.png | CENA | Estádio grande com arquibancada cheia de torcedores fictícios de costas. |
| c03_taca.png | RECORTE | Taça simples de metal sem inscrição. |
| c04_chuteira.png | RECORTE | Par de chuteiras gastas, sem marca. |
| c05_bola.png | RECORTE | Bola de futebol de couro gasta. |

### rv_bronx_035 — Paid in Full (Eric B. & Rakim, 1987)

- **Quadro:** Do Bronx pro mundo · **Dia 69, 18h**
- **Estilo:** igual ao fundo_01 do quadro Do Bronx pro mundo (preto, vermelho #E53935, foto P&B dura com retícula, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "O MC que mudou o jeito de rimar"
- **Salvar em:** rapvoz_videos/rv_bronx_035/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Corrente dourada grossa em close sobre um disco de vinil girando, luz vermelha, fundo preto com retícula. |
| c01_dupla.png | RECORTE (pessoa real) | Dupla de hip-hop nova-iorquina dos anos 80, um DJ e um MC, correntes douradas e jaquetas de couro. Referência: Eric B. & Rakim por volta de 1987. |
| c02_cena.png | CENA | Long Island nos anos 80, rua residencial com casas de madeira. |
| c03_corrente.png | RECORTE | Corrente dourada grossa com pingente redondo liso. |
| c04_toca.png | RECORTE | Toca-discos com disco preto. |
| c05_cena.png | CENA | Estúdio dos anos 80 com mesa de som grande e luz vermelha. |

### rv_raiz_035 — Manos e Minas, o programa da TV Cultura

- **Quadro:** Raiz · **Dia 70, 13h**
- **Estilo:** igual ao fundo_01 do quadro Raiz (preto, papel de jornal, amarelo #FFD500, foto P&B com retícula, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "O hip-hop ganhou programa na TV aberta"
- **Salvar em:** rapvoz_videos/rv_raiz_035/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Câmera de TV de estúdio em close, luz vermelha de gravação acesa, refletores amarelos ao fundo, papel rasgado. |
| c01_cena.png | CENA | Estúdio de TV com palco baixo, DJ, MC e dançarinos fictícios, plateia jovem de costas. |
| c02_tv.png | RECORTE | Televisor de tubo dos anos 2000, tela com chuvisco, sem marca. |
| c03_cena.png | CENA | Dançarino fictício de breaking girando no chão do estúdio, luz amarela. |
| c04_camera.png | RECORTE | Câmera de TV profissional num tripé, sem marca. |
| c05_controle.png | RECORTE | Controle remoto antigo, sem marca. |

### rv_sabia_035 — O que é drill

- **Quadro:** Você sabia? · **Dia 70, 15h**
- **Estilo:** igual ao fundo_01 do quadro Você sabia? (preto, verde #32E65A, foto P&B com retícula forte, papel rasgado, clima de revista de curiosidades).
- **Gancho (só referência, não escrever na imagem):** "Um estilo que nasceu em Chicago e mudou de país"
- **Salvar em:** rapvoz_videos/rv_sabia_035/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Silhueta de prédios de Chicago e Londres misturados numa faixa de papel rasgado, luz verde ácida, céu preto, nevoeiro. |
| c01_cena.png | CENA | Rua de Chicago no inverno, prédios de tijolo e trilhos elevados, sem placas. |
| c02_cena.png | CENA | Conjunto habitacional de Londres visto de baixo num dia cinzento. |
| c03_808.png | RECORTE | Bateria eletrônica genérica com botões coloridos, sem marca nem números. |
| c04_cena.png | CENA | Estúdio escuro com tela de computador mostrando faixas coloridas de música, sem texto. |
| c05_balaclava.png | RECORTE | Gorro de lã preto dobrado, sem logo. |

### rv_mulheres_035 — Budah

- **Quadro:** Mulheres no mic · **Dia 70, 18h**
- **Estilo:** igual ao fundo_01 do quadro Mulheres no mic (roxo #7C3AED, rosa #FF2E88, papel amassado, retícula, luz de palco, giz colorido).
- **Gancho (só referência, não escrever na imagem):** "Do Espírito Santo para os grandes palcos"
- **Salvar em:** rapvoz_videos/rv_mulheres_035/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Onda do mar quebrando em close com espuma rosa e roxa, microfone na areia, fundo escuro. |
| c01_budah.png | RECORTE (pessoa real) | Cantora e rapper capixaba jovem de cabelo cacheado, sorriso calmo, cantando. Referência: Budah. |
| c02_cena.png | CENA | Vitória, Espírito Santo, vista do mar com a ponte e o Convento da Penha ao fundo. |
| c03_cena.png | CENA | Roda de violão e rap num quintal à noite, pessoas fictícias de costas. |
| c04_violao.png | RECORTE | Violão acústico de madeira clara. |
| c05_concha.png | RECORTE | Concha do mar rosa. |

### rv_faixa_036 — Convoque Seu Buda (Criolo, 2014)

- **Quadro:** Por trás da faixa · **Dia 71, 13h**
- **Estilo:** igual ao fundo_01 do quadro Por trás da faixa (caderno creme, vermelho #E93335, foto P&B, equipamento analógico de estúdio, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "O terceiro disco de Criolo e sua faixa-título"
- **Salvar em:** rapvoz_videos/rv_faixa_036/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Pequena estátua de Buda sentada de olhos fechados em close, sobre um caixote de feira, luz vermelha lateral, fumaça de incenso subindo. |
| c01_criolo.png | RECORTE (pessoa real) | Rapper paulistano de barba e cabelo curto, camisa estampada, de olhos fechados cantando. Referência: Criolo por volta de 2014. |
| c02_cena.png | CENA | Show em casa de espetáculos com luz vermelha e público fictício de costas com as mãos para cima. |
| c03_incenso.png | RECORTE | Varetas de incenso acesas num pequeno suporte de barro, fumaça subindo. |
| c04_cena.png | CENA | Rua do centro de São Paulo à noite, prédios antigos e um viaduto, sem placas. |
| c05_vinil.png | RECORTE | LP de vinil com selo vermelho liso, meio fora da capa sem texto. |

### rv_quebrada_036 — Fábricas de Cultura (SP)

- **Quadro:** Quebrada que transforma · **Dia 71, 15h**
- **Estilo:** igual ao fundo_01 do quadro Quebrada que transforma (muro cinza, foto P&B de bairro, papel rasgado azul #0057FF e laranja #FF7A00).
- **Gancho (só referência, não escrever na imagem):** "Fábricas que produzem arte na periferia"
- **Salvar em:** rapvoz_videos/rv_quebrada_036/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Engrenagens de metal em close com um microfone e um pincel encaixados entre os dentes, luz laranja, fundo azul. |
| c01_cena.png | CENA | Prédio de centro cultural moderno na periferia de São Paulo, sem placa legível. |
| c02_cena.png | CENA | Aula de dança com jovens fictícios de costas numa sala espelhada. |
| c03_cena.png | CENA | Estúdio de música com equipamento e jovens fictícios de costas. |
| c04_engrenagem.png | RECORTE | Engrenagem de metal grande. |
| c05_spray.png | RECORTE | Lata de tinta spray azul sem rótulo. |

### rv_bronx_036 — Enter the Wu-Tang (36 Chambers) (1993)

- **Quadro:** Do Bronx pro mundo · **Dia 71, 18h**
- **Estilo:** igual ao fundo_01 do quadro Do Bronx pro mundo (preto, vermelho #E53935, foto P&B dura com retícula, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "Nove MCs, um grupo e um contrato diferente"
- **Salvar em:** rapvoz_videos/rv_bronx_036/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Espada de kung fu antiga cruzada com um microfone em close, luz vermelha, fumaça, fundo preto. |
| c01_cena.png | CENA | Staten Island nos anos 90 vista da balsa, prédios ao fundo. |
| c02_cena.png | CENA | Sala de cinema antigo exibindo filme de artes marciais, plateia fictícia de costas. |
| c03_espada.png | RECORTE | Espada chinesa de lâmina reta com cabo vermelho. |
| c04_cena.png | CENA | Grupo grande de rappers fictícios de costas numa escadaria de prédio. |
| c05_vinil.png | RECORTE | LP de vinil com selo amarelo e preto liso. |

### rv_raiz_036 — Revista Pode Crê! (1993)

- **Quadro:** Raiz · **Dia 72, 13h**
- **Estilo:** igual ao fundo_01 do quadro Raiz (preto, papel de jornal, amarelo #FFD500, foto P&B com retícula, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "A primeira revista de hip-hop do Brasil"
- **Salvar em:** rapvoz_videos/rv_raiz_036/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Pilha de revistas antigas amarradas com barbante em close, capas lisas sem texto, luz amarela de banca de jornal, fundo preto. |
| c01_revista.png | RECORTE | Revista aberta com páginas de fotos em P&B e colunas de texto ilegível. |
| c02_cena.png | CENA | Banca de jornal de esquina em São Paulo nos anos 90, revistas penduradas sem texto legível. |
| c03_cena.png | CENA | Redação pequena com mesas, máquina de escrever e fotos espalhadas, sem pessoas. |
| c04_tesoura.png | RECORTE | Tesoura e tubo de cola sobre recortes de papel. |
| c05_camera.png | RECORTE | Câmera fotográfica analógica dos anos 90, sem marca. |

### rv_sabia_036 — O que é grime

- **Quadro:** Você sabia? · **Dia 72, 15h**
- **Estilo:** igual ao fundo_01 do quadro Você sabia? (preto, verde #32E65A, foto P&B com retícula forte, papel rasgado, clima de revista de curiosidades).
- **Gancho (só referência, não escrever na imagem):** "O rap de Londres com batida acelerada"
- **Salvar em:** rapvoz_videos/rv_sabia_036/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Ônibus vermelho de dois andares de Londres em ângulo de baixo, borrado pela velocidade, luz verde, fundo preto. |
| c01_cena.png | CENA | Rua de Londres com prédios de concreto e um viaduto, céu nublado. |
| c02_radio.png | RECORTE | Rádio antigo com antena alta, sem marca. |
| c03_cena.png | CENA | Rádio pirata improvisado num apartamento, mesa de som e microfones, sem pessoas. |
| c04_onibus.png | RECORTE | Ônibus vermelho de dois andares, sem números nem anúncios. |
| c05_teclado.png | RECORTE | Teclado sintetizador pequeno, sem marca. |

### rv_mulheres_036 — Clara Lima

- **Quadro:** Mulheres no mic · **Dia 72, 18h**
- **Estilo:** igual ao fundo_01 do quadro Mulheres no mic (roxo #7C3AED, rosa #FF2E88, papel amassado, retícula, luz de palco, giz colorido).
- **Gancho (só referência, não escrever na imagem):** "O rap mineiro na voz de uma mulher"
- **Salvar em:** rapvoz_videos/rv_mulheres_036/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Montanhas de Minas em silhueta recortada com um microfone gigante no meio, luz roxa e rosa de amanhecer, fundo escuro. |
| c01_clara.png | RECORTE (pessoa real) | Rapper mineira jovem de cabelo curto e boné, rimando de olhos fechados. Referência: Clara Lima. |
| c02_cena.png | CENA | Belo Horizonte vista da Serra do Curral ao anoitecer. |
| c03_cena.png | CENA | Batalha de rima sob um viaduto, roda de público fictício de costas. |
| c04_bone.png | RECORTE | Boné roxo sem logo. |
| c05_caderno.png | RECORTE | Caderno de rimas com folhas soltas. |

### rv_faixa_037 — Olho de Tigre (Djonga, 2017)

- **Quadro:** Por trás da faixa · **Dia 73, 13h**
- **Estilo:** igual ao fundo_01 do quadro Por trás da faixa (caderno creme, vermelho #E93335, foto P&B, equipamento analógico de estúdio, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "O refrão que virou grito em show"
- **Salvar em:** rapvoz_videos/rv_faixa_037/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Olho de tigre gigante em close, desenhado em retícula com íris laranja e vermelha, fundo preto com papel rasgado. |
| c01_djonga.png | RECORTE (pessoa real) | Rapper mineiro de cabelo black curto, corrente no pescoço, braço levantado no palco. Referência: Djonga. |
| c02_cena.png | CENA | Belo Horizonte à noite vista de um morro, luzes da cidade, casas em primeiro plano. |
| c03_tigre.png | RECORTE | Cabeça de tigre rugindo, desenhada em estilo de gravura com retícula. |
| c04_cena.png | CENA | Público fictício de costas pulando em show lotado, luz vermelha, braços para cima. |
| c05_microfone.png | RECORTE | Microfone de mão com cabo vermelho enrolado. |

### rv_quebrada_037 — Nós do Morro (Vidigal, Rio)

- **Quadro:** Quebrada que transforma · **Dia 73, 15h**
- **Estilo:** igual ao fundo_01 do quadro Quebrada que transforma (muro cinza, foto P&B de bairro, papel rasgado azul #0057FF e laranja #FF7A00).
- **Gancho (só referência, não escrever na imagem):** "Um grupo de teatro que nasceu no morro"
- **Salvar em:** rapvoz_videos/rv_quebrada_037/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Cortina de teatro vermelha se abrindo com o morro do Vidigal ao fundo, luz laranja de palco, fundo azul escuro. |
| c01_cena.png | CENA | Vidigal visto de longe com o mar e o Morro Dois Irmãos ao fundo. |
| c02_cena.png | CENA | Pequeno teatro com palco iluminado e plateia fictícia de costas. |
| c03_mascaras.png | RECORTE | Máscaras de teatro (comédia e tragédia) de papel. |
| c04_cena.png | CENA | Ensaio com atores fictícios de costas em roda num palco vazio. |
| c05_refletor.png | RECORTE | Refletor de palco antigo. |

### rv_bronx_037 — The Chronic (Dr. Dre, 1992)

- **Quadro:** Do Bronx pro mundo · **Dia 73, 18h**
- **Estilo:** igual ao fundo_01 do quadro Do Bronx pro mundo (preto, vermelho #E53935, foto P&B dura com retícula, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "O som que definiu o rap da Costa Oeste"
- **Salvar em:** rapvoz_videos/rv_bronx_037/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Sintetizador analógico em close com cabos e luz vermelha, fundo preto, palmeiras em silhueta recortadas. |
| c01_dre.png | RECORTE (pessoa real) | Produtor e rapper americano de boné e camisa xadrez abotoada até em cima, olhar sério. Referência: Dr. Dre por volta de 1992. |
| c02_cena.png | CENA | Estúdio dos anos 90 com teclados e mesa de som, luz vermelha. |
| c03_sinte.png | RECORTE | Sintetizador analógico com botões, sem marca. |
| c04_cena.png | CENA | Avenida de Los Angeles ao pôr do sol com carros antigos. |
| c05_vinil.png | RECORTE | LP de vinil com selo vermelho liso. |

### rv_raiz_037 — Mano Brown e o Boogie Naipe (2016)

- **Quadro:** Raiz · **Dia 74, 13h**
- **Estilo:** igual ao fundo_01 do quadro Raiz (preto, papel de jornal, amarelo #FFD500, foto P&B com retícula, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "Quando Mano Brown resolveu cantar soul"
- **Salvar em:** rapvoz_videos/rv_raiz_037/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Globo espelhado de discoteca em close refletindo pontos de luz amarela, fundo preto profundo. |
| c01_brown.png | RECORTE (pessoa real) | Cantor paulistano de terno claro e chapéu, sorrindo de olhos fechados, cantando. Referência: Mano Brown por volta de 2016. |
| c02_cena.png | CENA | Salão de baile black dos anos 70 com globo espelhado, casais fictícios dançando de longe. |
| c03_vinil.png | RECORTE | LP de soul com selo amarelo liso, meio fora da capa sem texto. |
| c04_cena.png | CENA | Banda de soul no palco com metais e teclado, luz amarela quente. |
| c05_globo.png | RECORTE | Globo espelhado pendurado por uma corrente. |

### rv_sabia_037 — O que é lo-fi hip-hop

- **Quadro:** Você sabia? · **Dia 74, 15h**
- **Estilo:** igual ao fundo_01 do quadro Você sabia? (preto, verde #32E65A, foto P&B com retícula forte, papel rasgado, clima de revista de curiosidades).
- **Gancho (só referência, não escrever na imagem):** "A batida de fundo para estudar"
- **Salvar em:** rapvoz_videos/rv_sabia_037/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Fita cassete antiga com a fita saindo em espiral em close, luz verde suave, poeira, fundo preto com granulado. |
| c01_fita.png | RECORTE | Fita cassete com etiqueta lisa sem texto. |
| c02_cena.png | CENA | Escrivaninha à noite com caderno, luminária acesa e janela com chuva, sem pessoas. |
| c03_cena.png | CENA | Quarto com toca-discos antigo e pilha de vinis, luz baixa. |
| c04_vinil.png | RECORTE | Disco de vinil arranhado com poeira. |
| c05_xicara.png | RECORTE | Caneca de chá fumegando. |

### rv_mulheres_037 — Cynthia Luz

- **Quadro:** Mulheres no mic · **Dia 74, 18h**
- **Estilo:** igual ao fundo_01 do quadro Mulheres no mic (roxo #7C3AED, rosa #FF2E88, papel amassado, retícula, luz de palco, giz colorido).
- **Gancho (só referência, não escrever na imagem):** "Rap e canto na mesma voz"
- **Salvar em:** rapvoz_videos/rv_mulheres_037/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Lâmpada pendurada acesa em close com luz rosa e roxa, partículas de luz no ar, fundo preto. |
| c01_cynthia.png | RECORTE (pessoa real) | Cantora e rapper paulista jovem de cabelo longo ondulado, sorriso leve, segurando um microfone. Referência: Cynthia Luz. |
| c02_cena.png | CENA | Show intimista com luz roxa e plateia fictícia sentada de costas. |
| c03_cena.png | CENA | Estúdio com piano elétrico e microfone, luz rosa. |
| c04_lampada.png | RECORTE | Lâmpada de filamento acesa. |
| c05_teclado.png | RECORTE | Teclado pequeno sem marca. |

### rv_faixa_038 — Jesus Chorou (Racionais, 2002)

- **Quadro:** Por trás da faixa · **Dia 75, 13h**
- **Estilo:** igual ao fundo_01 do quadro Por trás da faixa (caderno creme, vermelho #E93335, foto P&B, equipamento analógico de estúdio, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "Uma resposta em forma de música"
- **Salvar em:** rapvoz_videos/rv_faixa_038/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Rosto de pedra de uma estátua antiga em close com uma única lágrima escorrendo, luz vermelha lateral, fundo preto. |
| c01_brown.png | RECORTE (pessoa real) | Rapper paulistano de gorro e casaco escuro, olhar baixo e pensativo, sentado. Referência: Mano Brown por volta de 2002. |
| c02_cena.png | CENA | Igreja pequena de bairro vista de fora à noite, porta aberta com luz amarela, rua vazia. |
| c03_lenco.png | RECORTE | Lenço de pano dobrado com uma pequena mancha de água. |
| c04_cena.png | CENA | Estúdio escuro com uma cabine de voz iluminada em vermelho, microfone com filtro. |
| c05_terco.png | RECORTE | Terço de contas de madeira enrolado. |

### rv_quebrada_038 — Casa de Cultura Hip Hop de Esteio (RS)

- **Quadro:** Quebrada que transforma · **Dia 75, 15h**
- **Estilo:** igual ao fundo_01 do quadro Quebrada que transforma (muro cinza, foto P&B de bairro, papel rasgado azul #0057FF e laranja #FF7A00).
- **Gancho (só referência, não escrever na imagem):** "O hip-hop gaúcho ganhou casa própria"
- **Salvar em:** rapvoz_videos/rv_quebrada_038/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Porta de casa de madeira aberta em close com luz laranja saindo e um par de toca-discos lá dentro, fundo azul. |
| c01_cena.png | CENA | Casa térrea com muro grafitado sem letras numa rua de Esteio, região metropolitana de Porto Alegre. |
| c02_cena.png | CENA | Oficina de breaking com jovens fictícios de costas em roda. |
| c03_cena.png | CENA | Oficina de grafite com painéis de madeira coloridos sem letras. |
| c04_chave.png | RECORTE | Chave antiga de casa com chaveiro laranja. |
| c05_toca.png | RECORTE | Toca-discos com disco azul. |

### rv_bronx_038 — It Takes a Nation of Millions to Hold Us Back (Public Enemy, 1988)

- **Quadro:** Do Bronx pro mundo · **Dia 75, 18h**
- **Estilo:** igual ao fundo_01 do quadro Do Bronx pro mundo (preto, vermelho #E53935, foto P&B dura com retícula, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "Um disco que parecia uma sirene"
- **Salvar em:** rapvoz_videos/rv_bronx_038/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Sirene de alerta antiga girando em close com luz vermelha, fundo preto com retícula. |
| c01_grupo.png | RECORTE (pessoa real) | Grupo de rap americano dos anos 80: um MC de boné e um hype man com relógio grande no pescoço. Referência: Public Enemy por volta de 1988. |
| c02_cena.png | CENA | Rua de Nova York à noite com luzes de sirene refletindo, sem pessoas. |
| c03_relogio.png | RECORTE | Relógio de parede grande pendurado numa corda. |
| c04_sirene.png | RECORTE | Sirene giratória vermelha. |
| c05_cena.png | CENA | Estúdio com várias fitas e samplers empilhados, luz vermelha. |

### rv_raiz_038 — Cores & Valores (Racionais, 2014)

- **Quadro:** Raiz · **Dia 76, 13h**
- **Estilo:** igual ao fundo_01 do quadro Raiz (preto, papel de jornal, amarelo #FFD500, foto P&B com retícula, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "O disco curto que dividiu opiniões"
- **Salvar em:** rapvoz_videos/rv_raiz_038/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Quatro latas de tinta abertas vistas de cima em close, cores amarelo, preto, vermelho e branco escorrendo, fundo preto. |
| c01_racionais.png | RECORTE (pessoa real) | Quatro rappers paulistanos maduros lado a lado, roupas escuras modernas, expressões calmas. Referência: Racionais MCs por volta de 2014. |
| c02_cena.png | CENA | São Paulo vista do alto à noite, luzes amarelas da cidade até o horizonte. |
| c03_tinta.png | RECORTE | Pincel largo sujo de tinta amarela. |
| c04_cena.png | CENA | Show em ginásio lotado com luz amarela, público fictício de costas com as mãos para cima. |
| c05_vinil.png | RECORTE | LP de vinil amarelo translúcido, sem selo com texto. |

### rv_sabia_038 — Por que um sample precisa de autorização

- **Quadro:** Você sabia? · **Dia 76, 15h**
- **Estilo:** igual ao fundo_01 do quadro Você sabia? (preto, verde #32E65A, foto P&B com retícula forte, papel rasgado, clima de revista de curiosidades).
- **Gancho (só referência, não escrever na imagem):** "Usar um trecho de música pode dar processo"
- **Salvar em:** rapvoz_videos/rv_sabia_038/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Martelo de juiz batendo sobre um disco de vinil em close, luz verde dura, lascas de papel, fundo preto. |
| c01_martelo.png | RECORTE | Martelo de juiz de madeira com base. |
| c02_cena.png | CENA | Tribunal visto do fundo, bancos de madeira, pessoas fictícias de costas. |
| c03_contrato.png | RECORTE | Contrato de papel com linhas ilegíveis e espaço para assinatura, sem texto legível. |
| c04_sampler.png | RECORTE | Sampler de pads quadrados visto de cima, sem marca. |
| c05_vinil.png | RECORTE | Disco de vinil com um pedaço recortado como fatia de pizza. |

### rv_mulheres_038 — Kmila CDD

- **Quadro:** Mulheres no mic · **Dia 76, 18h**
- **Estilo:** igual ao fundo_01 do quadro Mulheres no mic (roxo #7C3AED, rosa #FF2E88, papel amassado, retícula, luz de palco, giz colorido).
- **Gancho (só referência, não escrever na imagem):** "O rap da Cidade de Deus na voz dela"
- **Salvar em:** rapvoz_videos/rv_mulheres_038/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Portão de ferro de vila aberto em close com luz rosa saindo, fundo roxo escuro com retícula. |
| c01_kmila.png | RECORTE (pessoa real) | Rapper carioca de boné e jaqueta, braço levantado com o microfone. Referência: Kmila CDD. |
| c02_cena.png | CENA | Cidade de Deus, zona oeste do Rio, ruas com casas baixas, fim de tarde. |
| c03_cena.png | CENA | Show em quadra com luz roxa e público fictício de costas. |
| c04_portao.png | RECORTE | Portão de ferro pintado de rosa. |
| c05_microfone.png | RECORTE | Microfone de mão com cabo rosa. |

### rv_faixa_039 — Um Bom Lugar (Sabotage)

- **Quadro:** Por trás da faixa · **Dia 77, 13h**
- **Estilo:** igual ao fundo_01 do quadro Por trás da faixa (caderno creme, vermelho #E93335, foto P&B, equipamento analógico de estúdio, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "O rap do Canão que virou hino"
- **Salvar em:** rapvoz_videos/rv_faixa_039/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Janela de barraco de madeira aberta em close com luz quente saindo de dentro, céu vermelho de fim de tarde ao fundo, papel rasgado. |
| c01_sabotage.png | RECORTE (pessoa real) | Rapper paulistano jovem de boné virado para trás, camiseta larga, sorriso largo, microfone na mão. Referência: Sabotage por volta de 2001. |
| c02_cena.png | CENA | Favela da zona sul de São Paulo ao lado de prédios altos de bairro rico, vista de longe, fim de tarde. |
| c03_cena.png | CENA | Laje de casa da periferia com caixa d’água e varal, cidade ao fundo, sem pessoas. |
| c04_bone.png | RECORTE | Boné aba reta preto, sem logo. |
| c05_vinil.png | RECORTE | Disco de vinil com selo vermelho liso, levemente inclinado. |

### rv_quebrada_039 — O pedido para o hip-hop virar patrimônio cultural

- **Quadro:** Quebrada que transforma · **Dia 77, 15h**
- **Estilo:** igual ao fundo_01 do quadro Quebrada que transforma (muro cinza, foto P&B de bairro, papel rasgado azul #0057FF e laranja #FF7A00).
- **Gancho (só referência, não escrever na imagem):** "O hip-hop pode virar patrimônio do Brasil"
- **Salvar em:** rapvoz_videos/rv_quebrada_039/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Selo de cera laranja sendo carimbado sobre um documento em close, luz quente, fundo azul escuro. |
| c01_documento.png | RECORTE | Documento oficial com linhas ilegíveis e um selo em branco. |
| c02_cena.png | CENA | Prédio público com colunas em Brasília, vista de longe. |
| c03_cena.png | CENA | Encontro de hip-hop numa praça, DJ, dançarinos e público fictícios de costas. |
| c04_carimbo.png | RECORTE | Carimbo de madeira com almofada de tinta. |
| c05_bau.png | RECORTE | Baú de madeira aberto com discos e latas de spray dentro. |

### rv_bronx_039 — Please Hammer, Don't Hurt 'Em (MC Hammer, 1990)

- **Quadro:** Do Bronx pro mundo · **Dia 77, 18h**
- **Estilo:** igual ao fundo_01 do quadro Do Bronx pro mundo (preto, vermelho #E53935, foto P&B dura com retícula, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "O disco de rap que passou dos 10 milhões"
- **Salvar em:** rapvoz_videos/rv_bronx_039/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Calça de tecido larga e brilhante em movimento de dança em close, luz vermelha, fundo preto rasgado. |
| c01_hammer.png | RECORTE (pessoa real) | Rapper americano dançando de calça larga brilhante, braços abertos. Referência: MC Hammer por volta de 1990. |
| c02_cena.png | CENA | Show em estádio nos anos 90 com dançarinos fictícios no palco. |
| c03_calca.png | RECORTE | Calça larga e bufante dourada. |
| c04_disco.png | RECORTE | Disco de diamante estilizado sem texto, brilhando. |
| c05_cena.png | CENA | Oakland vista da baía ao entardecer. |

### rv_raiz_039 — Castelos & Ruínas (BK, 2016)

- **Quadro:** Raiz · **Dia 78, 13h**
- **Estilo:** igual ao fundo_01 do quadro Raiz (preto, papel de jornal, amarelo #FFD500, foto P&B com retícula, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "O disco de estreia de BK"
- **Salvar em:** rapvoz_videos/rv_raiz_039/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Torre de castelo de pedra em ruínas vista de baixo, luz amarela dramática, céu preto com retícula. |
| c01_bk.png | RECORTE (pessoa real) | Rapper carioca jovem de boné, corrente e camiseta lisa, olhar sério. Referência: BK por volta de 2016. |
| c02_cena.png | CENA | Prédios abandonados no centro do Rio ao entardecer, janelas quebradas, sem placas. |
| c03_coroa.png | RECORTE | Coroa de papel dourado amassada. |
| c04_cena.png | CENA | Estúdio caseiro com luz amarela, sampler e caixas de som. |
| c05_tijolos.png | RECORTE | Pedaço de muro de tijolos quebrado. |

### rv_sabia_039 — O que é métrica no rap

- **Quadro:** Você sabia? · **Dia 78, 15h**
- **Estilo:** igual ao fundo_01 do quadro Você sabia? (preto, verde #32E65A, foto P&B com retícula forte, papel rasgado, clima de revista de curiosidades).
- **Gancho (só referência, não escrever na imagem):** "Por que algumas rimas encaixam perfeitamente"
- **Salvar em:** rapvoz_videos/rv_sabia_039/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Régua de madeira antiga encostada num microfone em close, marcações sem números, luz verde lateral, fundo preto. |
| c01_regua.png | RECORTE | Régua de madeira com marcações, sem números. |
| c02_caderno.png | RECORTE | Caderno com linhas de rima ilegíveis e risquinhos marcando as sílabas. |
| c03_cena.png | CENA | MC fictício batendo o ritmo com a mão na perna enquanto escreve, de lado, rosto na sombra. |
| c04_metronomo.png | RECORTE | Metrônomo pequeno de plástico. |
| c05_cena.png | CENA | Sala de aula vazia com quadro-negro cheio de rabiscos ilegíveis. |

### rv_mulheres_039 — Atitude Feminina (Brasília)

- **Quadro:** Mulheres no mic · **Dia 78, 18h**
- **Estilo:** igual ao fundo_01 do quadro Mulheres no mic (roxo #7C3AED, rosa #FF2E88, papel amassado, retícula, luz de palco, giz colorido).
- **Gancho (só referência, não escrever na imagem):** "Um grupo de mulheres no rap do DF"
- **Salvar em:** rapvoz_videos/rv_mulheres_039/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Três microfones de mão em pé lado a lado em close, luz rosa e roxa, fundo escuro do cerrado com retícula. |
| c01_grupo.png | RECORTE (pessoa real) | Grupo de rap de mulheres de Brasília, três jovens lado a lado de boné e camisetas largas. Referência: Atitude Feminina. |
| c02_cena.png | CENA | Cidade-satélite do DF com casas baixas e céu enorme ao entardecer. |
| c03_cena.png | CENA | Show de rap num ginásio com luz roxa, público fictício de costas. |
| c04_microfones.png | RECORTE | Três microfones de mão lado a lado. |
| c05_ipe.png | RECORTE | Galho de ipê roxo florido. |

### rv_faixa_040 — Da Ponte pra Cá (Racionais, 2002)

- **Quadro:** Por trás da faixa · **Dia 79, 13h**
- **Estilo:** igual ao fundo_01 do quadro Por trás da faixa (caderno creme, vermelho #E93335, foto P&B, equipamento analógico de estúdio, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "A ponte que divide a cidade"
- **Salvar em:** rapvoz_videos/rv_faixa_040/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Ponte de concreto vista de baixo em ângulo dramático, luz vermelha, rio escuro refletindo, céu preto com retícula. |
| c01_racionais.png | RECORTE (pessoa real) | Quatro rappers paulistanos lado a lado em roupas escuras dos anos 2000, expressões sérias. Referência: Racionais MCs por volta de 2002. |
| c02_cena.png | CENA | Ponte sobre um rio em São Paulo à noite, de um lado prédios iluminados, do outro casas baixas da periferia. |
| c03_cena.png | CENA | Ponto de ônibus na periferia de madrugada, pessoas fictícias de costas esperando. |
| c04_passe.png | RECORTE | Cartão de transporte genérico de plástico, liso, sem texto. |
| c05_tenis.png | RECORTE | Par de tênis brancos gastos, sem marca. |

### rv_quebrada_040 — Biblioteca Caminhos da Leitura (Parelheiros, SP)

- **Quadro:** Quebrada que transforma · **Dia 79, 15h**
- **Estilo:** igual ao fundo_01 do quadro Quebrada que transforma (muro cinza, foto P&B de bairro, papel rasgado azul #0057FF e laranja #FF7A00).
- **Gancho (só referência, não escrever na imagem):** "Uma biblioteca na antiga casa do coveiro"
- **Salvar em:** rapvoz_videos/rv_quebrada_040/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Livro aberto em close com páginas virando e pequenas folhas verdes brotando delas, luz laranja, fundo azul escuro. |
| c01_cena.png | CENA | Casinha simples dentro de um cemitério arborizado e tranquilo no extremo sul de São Paulo, de dia, sem placa legível. |
| c02_cena.png | CENA | Roda de leitura com jovens fictícios sentados no chão, de costas. |
| c03_livros.png | RECORTE | Pilha de livros com capas lisas azul e laranja. |
| c04_cena.png | CENA | Estrada de terra na zona rural de Parelheiros com mata dos dois lados. |
| c05_mochila.png | RECORTE | Mochila escolar com livros saindo. |

### rv_bronx_040 — Kool Moe Dee contra Busy Bee (1981)

- **Quadro:** Do Bronx pro mundo · **Dia 79, 18h**
- **Estilo:** igual ao fundo_01 do quadro Do Bronx pro mundo (preto, vermelho #E53935, foto P&B dura com retícula, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "A batalha que mudou o rap"
- **Salvar em:** rapvoz_videos/rv_bronx_040/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Dois microfones antigos frente a frente com uma faísca vermelha entre eles em close, fundo preto. |
| c01_cena.png | CENA | Clube pequeno de Nova York em 1981, palco baixo, público fictício de costas. |
| c02_mc1.png | RECORTE (pessoa real) | MC americano dos anos 80 de óculos escuros e roupa de couro, apontando para frente. Referência: Kool Moe Dee. |
| c03_mc2.png | RECORTE (pessoa real) | MC americano dos anos 80 sorridente, roupa colorida, microfone na mão. Referência: Busy Bee. |
| c04_fita.png | RECORTE | Fita cassete com etiqueta lisa vermelha. |
| c05_microfone.png | RECORTE | Microfone de mão antigo com cabo enrolado. |

### rv_raiz_040 — Esú (Baco Exu do Blues, 2017)

- **Quadro:** Raiz · **Dia 80, 13h**
- **Estilo:** igual ao fundo_01 do quadro Raiz (preto, papel de jornal, amarelo #FFD500, foto P&B com retícula, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "A estreia que chamou atenção do país"
- **Salvar em:** rapvoz_videos/rv_raiz_040/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Chave antiga de ferro grande em close sobre tecido vermelho e preto, luz amarela de vela, fundo preto. |
| c01_baco.png | RECORTE (pessoa real) | Rapper baiano jovem de barba, cabelo curto, camisa aberta, olhar intenso. Referência: Baco Exu do Blues por volta de 2017. |
| c02_cena.png | CENA | Pelourinho em Salvador ao anoitecer, ladeira de pedra e casarões coloridos, sem pessoas identificáveis. |
| c03_vela.png | RECORTE | Vela acesa em pires de barro. |
| c04_cena.png | CENA | Mar de Salvador à noite visto do farol, luzes da orla. |
| c05_vinil.png | RECORTE | LP de vinil com selo amarelo liso. |

### rv_sabia_040 — Batalha de sangue e batalha de conhecimento

- **Quadro:** Você sabia? · **Dia 80, 15h**
- **Estilo:** igual ao fundo_01 do quadro Você sabia? (preto, verde #32E65A, foto P&B com retícula forte, papel rasgado, clima de revista de curiosidades).
- **Gancho (só referência, não escrever na imagem):** "Duas batalhas, duas regras diferentes"
- **Salvar em:** rapvoz_videos/rv_sabia_040/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Dois microfones de mão frente a frente em close como numa luta, faíscas verdes entre eles, fundo preto rasgado. |
| c01_cena.png | CENA | Roda de batalha de rima na praça à noite, dois MCs fictícios frente a frente, público em volta de costas. |
| c02_cena.png | CENA | Batalha de rima com um cartaz de tema em branco levantado pelo apresentador, público fictício. |
| c03_luvas.png | RECORTE | Par de luvas de boxe penduradas pelo cordão. |
| c04_livro.png | RECORTE | Livro aberto com páginas ilegíveis e uma lâmpada desenhada saindo dele. |
| c05_microfones.png | RECORTE | Dois microfones de mão cruzados. |

### rv_mulheres_040 — Lívia Cruz

- **Quadro:** Mulheres no mic · **Dia 80, 18h**
- **Estilo:** igual ao fundo_01 do quadro Mulheres no mic (roxo #7C3AED, rosa #FF2E88, papel amassado, retícula, luz de palco, giz colorido).
- **Gancho (só referência, não escrever na imagem):** "Uma voz do rap carioca dos anos 2000"
- **Salvar em:** rapvoz_videos/rv_mulheres_040/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Cruz de luz rosa formada por dois feixes de holofote em close, microfone no centro, fundo roxo escuro. |
| c01_livia.png | RECORTE (pessoa real) | Rapper carioca de cabelo longo e boné, rimando com o braço estendido. Referência: Lívia Cruz. |
| c02_cena.png | CENA | Rua da Lapa, Rio, à noite com casarões e luz roxa. |
| c03_cena.png | CENA | Roda de rap em praça com público fictício de costas. |
| c04_holofote.png | RECORTE | Holofote de palco antigo. |
| c05_fita.png | RECORTE | Fita cassete com etiqueta rosa lisa. |

### rv_faixa_041 — Brasil com P (GOG)

- **Quadro:** Por trás da faixa · **Dia 81, 13h**
- **Estilo:** igual ao fundo_01 do quadro Por trás da faixa (caderno creme, vermelho #E93335, foto P&B, equipamento analógico de estúdio, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "Um rap feito de palavras com P"
- **Salvar em:** rapvoz_videos/rv_faixa_041/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Pilha de pedras de dominó em queda em close, peças pretas com pontos brancos, luz vermelha forte, fundo preto com retícula. |
| c01_gog.png | RECORTE (pessoa real) | Rapper de Brasília de cabelo curto grisalho, óculos, camisa escura, gesto firme com a mão. Referência: GOG (Genival Oliveira Gonçalves). |
| c02_cena.png | CENA | Esplanada de Brasília vista de longe ao entardecer, prédios modernos recortados contra o céu. |
| c03_cena.png | CENA | Rua de Ceilândia, cidade-satélite do DF, casas baixas, céu aberto, sem placas. |
| c04_caderno.png | RECORTE | Folha de caderno com uma lista de palavras em rabiscos ilegíveis, uma letra grande desenhada em círculo sem ser legível. |
| c05_microfone.png | RECORTE | Microfone de mão antigo, prateado, com cabo preto. |

### rv_quebrada_041 — Sarau-Vá (Ceilândia, DF)

- **Quadro:** Quebrada que transforma · **Dia 81, 15h**
- **Estilo:** igual ao fundo_01 do quadro Quebrada que transforma (muro cinza, foto P&B de bairro, papel rasgado azul #0057FF e laranja #FF7A00).
- **Gancho (só referência, não escrever na imagem):** "Poesia e baile na praça de Ceilândia"
- **Salvar em:** rapvoz_videos/rv_quebrada_041/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Microfone de mão no pedestal no meio de uma praça à noite com luz laranja de poste, céu azul profundo do cerrado, papel rasgado. |
| c01_cena.png | CENA | Praça de Ceilândia à noite com palco simples montado e público fictício de costas. |
| c02_cena.png | CENA | Poeta fictício de pé declamando com o braço erguido, plateia sentada no chão, de costas. |
| c03_cena.png | CENA | Baile de rua com DJ numa tenda e pessoas fictícias dançando de longe. |
| c04_caderno.png | RECORTE | Caderno de poesia de capa de papelão amarrado com barbante. |
| c05_microfone.png | RECORTE | Microfone de mão com cabo laranja. |

### rv_bronx_041 — The College Dropout (Kanye West, 2004)

- **Quadro:** Do Bronx pro mundo · **Dia 81, 18h**
- **Estilo:** igual ao fundo_01 do quadro Do Bronx pro mundo (preto, vermelho #E53935, foto P&B dura com retícula, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "O produtor que decidiu rimar"
- **Salvar em:** rapvoz_videos/rv_bronx_041/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Mochila escolar em close com um ursinho de pelúcia pendurado, luz vermelha, fundo preto com retícula. |
| c01_kanye.png | RECORTE (pessoa real) | Rapper e produtor americano jovem de camisa polo, mochila nas costas, sorriso confiante. Referência: Kanye West por volta de 2004. |
| c02_cena.png | CENA | Corredor de faculdade vazio com armários, luz vermelha. |
| c03_urso.png | RECORTE | Urso de pelúcia marrom simples. |
| c04_mochila.png | RECORTE | Mochila escolar sem marca. |
| c05_cena.png | CENA | Estúdio com MPC e teclado, luz vermelha, sem pessoas. |

### rv_raiz_041 — Ladrão (Djonga, 2019)

- **Quadro:** Raiz · **Dia 82, 13h**
- **Estilo:** igual ao fundo_01 do quadro Raiz (preto, papel de jornal, amarelo #FFD500, foto P&B com retícula, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "Um disco que virou assunto em BH"
- **Salvar em:** rapvoz_videos/rv_raiz_041/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Máscara simples de pano preto sobre uma mesa ao lado de um microfone, luz amarela de cima, contraste duro, fundo preto. |
| c01_djonga.png | RECORTE (pessoa real) | Rapper mineiro de cabelo black e camiseta, rindo de lado. Referência: Djonga por volta de 2019. |
| c02_cena.png | CENA | Viaduto Santa Tereza em Belo Horizonte à noite, arcos iluminados. |
| c03_cena.png | CENA | Show lotado com luz amarela e público fictício pulando de costas. |
| c04_saco.png | RECORTE | Saco de pano amarrado, desses de desenho animado, sem símbolo de dinheiro. |
| c05_vinil.png | RECORTE | LP de vinil com selo amarelo liso. |

### rv_sabia_041 — EP, LP e single: qual a diferença

- **Quadro:** Você sabia? · **Dia 82, 15h**
- **Estilo:** igual ao fundo_01 do quadro Você sabia? (preto, verde #32E65A, foto P&B com retícula forte, papel rasgado, clima de revista de curiosidades).
- **Gancho (só referência, não escrever na imagem):** "Três formatos, três tamanhos de lançamento"
- **Salvar em:** rapvoz_videos/rv_sabia_041/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Três discos de vinil de tamanhos diferentes empilhados em degrau em close, luz verde forte, fundo preto com retícula. |
| c01_vinis.png | RECORTE | Disco de vinil grande, médio e pequeno lado a lado, selos lisos verdes. |
| c02_cena.png | CENA | Loja de discos com prateleiras cheias, cliente fictício de costas. |
| c03_cd.png | RECORTE | CD em capinha transparente com encarte liso. |
| c04_celular.png | RECORTE | Celular genérico com tela mostrando capas de disco quadradas sem texto. |
| c05_fita.png | RECORTE | Fita cassete com etiqueta lisa. |

### rv_mulheres_041 — Ajuliacosta

- **Quadro:** Mulheres no mic · **Dia 82, 18h**
- **Estilo:** igual ao fundo_01 do quadro Mulheres no mic (roxo #7C3AED, rosa #FF2E88, papel amassado, retícula, luz de palco, giz colorido).
- **Gancho (só referência, não escrever na imagem):** "Uma das vozes novas do rap nacional"
- **Salvar em:** rapvoz_videos/rv_mulheres_041/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Celular em close com a tela acesa em rosa refletindo no rosto desenhado de uma jovem de perfil, fundo roxo escuro. |
| c01_julia.png | RECORTE (pessoa real) | Rapper paulistana jovem de tranças e roupa colorida, olhar confiante. Referência: Ajuliacosta. |
| c02_cena.png | CENA | Show com luz rosa e público jovem fictício de costas com celulares. |
| c03_celular.png | RECORTE | Celular genérico com tela rosa sem texto. |
| c04_cena.png | CENA | Quarto com ring light e microfone, sem pessoas. |
| c05_tenis.png | RECORTE | Tênis colorido sem marca. |

### rv_faixa_042 — Não É Sério (Charlie Brown Jr. e Negra Li, 2000)

- **Quadro:** Por trás da faixa · **Dia 83, 13h**
- **Estilo:** igual ao fundo_01 do quadro Por trás da faixa (caderno creme, vermelho #E93335, foto P&B, equipamento analógico de estúdio, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "Rock, rap e a voz de Negra Li"
- **Salvar em:** rapvoz_videos/rv_faixa_042/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Skate em close de baixo para cima, rodas girando, fagulhas, luz vermelha, fundo preto rasgado. |
| c01_negrali.png | RECORTE (pessoa real) | Cantora e rapper paulistana jovem, cabelo trançado, olhar confiante, microfone na mão. Referência: Negra Li por volta de 2000. |
| c02_cena.png | CENA | Pista de skate em Santos ao entardecer, mar ao fundo, skatistas fictícios de longe. |
| c03_skate.png | RECORTE | Shape de skate gasto com rodas vermelhas, sem desenhos de marca. |
| c04_cena.png | CENA | Palco de show de rock com guitarra e bateria, luz vermelha, plateia fictícia de costas. |
| c05_cd.png | RECORTE | CD em capinha transparente com encarte liso vermelho, sem texto. |

### rv_quebrada_042 — G10 Favelas (Paraisópolis)

- **Quadro:** Quebrada que transforma · **Dia 83, 15h**
- **Estilo:** igual ao fundo_01 do quadro Quebrada que transforma (muro cinza, foto P&B de bairro, papel rasgado azul #0057FF e laranja #FF7A00).
- **Gancho (só referência, não escrever na imagem):** "Favelas que se juntaram para empreender"
- **Salvar em:** rapvoz_videos/rv_quebrada_042/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Mãos de várias pessoas empilhadas umas sobre as outras em close, pulseiras azuis e laranja, luz quente, fundo azul. |
| c01_cena.png | CENA | Paraisópolis vista de cima ao lado dos prédios do Morumbi, fim de tarde. |
| c02_cena.png | CENA | Rua comercial de Paraisópolis com lojinhas sem placas legíveis e pessoas fictícias de longe. |
| c03_cena.png | CENA | Cozinha comunitária com panelas grandes e voluntários fictícios de costas. |
| c04_maos.png | RECORTE | Várias mãos empilhadas em sinal de união. |
| c05_marmita.png | RECORTE | Marmita de alumínio fechada. |

### rv_bronx_042 — Gasolina (Daddy Yankee, 2004) e o rap em espanhol

- **Quadro:** Do Bronx pro mundo · **Dia 83, 18h**
- **Estilo:** igual ao fundo_01 do quadro Do Bronx pro mundo (preto, vermelho #E53935, foto P&B dura com retícula, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "Quando o reggaeton chegou às paradas"
- **Salvar em:** rapvoz_videos/rv_bronx_042/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Galão de gasolina vermelho em close com uma onda sonora desenhada saindo dele, fundo preto com retícula. |
| c01_dy.png | RECORTE (pessoa real) | Cantor porto-riquenho de boné e óculos escuros, corrente no pescoço. Referência: Daddy Yankee por volta de 2004. |
| c02_cena.png | CENA | Rua de San Juan, Porto Rico, com casas coloridas à noite. |
| c03_cena.png | CENA | Festa lotada com luz vermelha e público fictício dançando de costas. |
| c04_galao.png | RECORTE | Galão de combustível vermelho sem texto. |
| c05_caixa.png | RECORTE | Caixa de som grande preta. |

### rv_raiz_042 — SNJ (Somos Nós a Justiça)

- **Quadro:** Raiz · **Dia 84, 13h**
- **Estilo:** igual ao fundo_01 do quadro Raiz (preto, papel de jornal, amarelo #FFD500, foto P&B com retícula, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "O nome do grupo já era um recado"
- **Salvar em:** rapvoz_videos/rv_raiz_042/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Balança da justiça antiga em close, um prato mais baixo que o outro, luz amarela lateral, fundo preto com retícula. |
| c01_grupo.png | RECORTE (pessoa real) | Grupo de rap paulistano dos anos 90, três jovens de boné, roupas largas, expressões sérias. Referência: SNJ (Somos Nós a Justiça). |
| c02_cena.png | CENA | Rua de periferia paulistana nos anos 90, muros com textura e postes, sem pessoas. |
| c03_balanca.png | RECORTE | Balança de pratos de metal dourado, sem texto. |
| c04_cena.png | CENA | Show de rap em quadra de escola, luz amarela, público fictício de costas. |
| c05_fita.png | RECORTE | Fita cassete com etiqueta lisa sem texto. |

### rv_sabia_042 — O que é rima interna

- **Quadro:** Você sabia? · **Dia 84, 15h**
- **Estilo:** igual ao fundo_01 do quadro Você sabia? (preto, verde #32E65A, foto P&B com retícula forte, papel rasgado, clima de revista de curiosidades).
- **Gancho (só referência, não escrever na imagem):** "Quando a rima aparece no meio do verso"
- **Salvar em:** rapvoz_videos/rv_sabia_042/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Corrente de elos grandes em close, um elo no meio brilhando em verde, luz dura, fundo preto. |
| c01_corrente.png | RECORTE | Corrente de metal com elos grossos. |
| c02_caderno.png | RECORTE | Caderno com versos ilegíveis e palavras no meio circuladas em verde (sem letras legíveis). |
| c03_cena.png | CENA | MC fictício escrevendo à noite num banco de praça, rosto na sombra. |
| c04_cena.png | CENA | Show pequeno com luz verde e público fictício de costas. |
| c05_lapis.png | RECORTE | Lápis verde apontado. |

### rv_mulheres_042 — Hard Core (Lil' Kim, 1996)

- **Quadro:** Mulheres no mic · **Dia 84, 18h**
- **Estilo:** igual ao fundo_01 do quadro Mulheres no mic (roxo #7C3AED, rosa #FF2E88, papel amassado, retícula, luz de palco, giz colorido).
- **Gancho (só referência, não escrever na imagem):** "Uma estreia que mudou o rap feito por mulheres"
- **Salvar em:** rapvoz_videos/rv_mulheres_042/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Taça de cristal com brilho rosa em close ao lado de um microfone dourado, fundo roxo escuro com retícula. |
| c01_kim.png | RECORTE (pessoa real) | Rapper americana de cabelo curto e colorido, roupa brilhante dos anos 90, pose confiante. Referência: Lil' Kim por volta de 1996. |
| c02_cena.png | CENA | Brooklyn, Nova York, nos anos 90, rua com prédios de tijolo. |
| c03_cena.png | CENA | Palco com luz rosa e cortina brilhante, sem pessoas. |
| c04_microfone.png | RECORTE | Microfone dourado brilhante. |
| c05_vinil.png | RECORTE | LP de vinil com selo rosa liso. |

### rv_faixa_043 — Triunfo (Emicida, 2008)

- **Quadro:** Por trás da faixa · **Dia 85, 13h**
- **Estilo:** igual ao fundo_01 do quadro Por trás da faixa (caderno creme, vermelho #E93335, foto P&B, equipamento analógico de estúdio, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "A faixa que apresentou Emicida ao Brasil"
- **Salvar em:** rapvoz_videos/rv_faixa_043/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Punho fechado erguido em close com um microfone na mão, luz vermelha por trás, fundo preto com retícula. |
| c01_emicida.png | RECORTE (pessoa real) | Rapper paulistano jovem de boné, camiseta larga, punho erguido. Referência: Emicida no fim dos anos 2000. |
| c02_cena.png | CENA | Batalha de rima na rua à noite, roda de jovens fictícios de costas, um MC no centro. |
| c03_cena.png | CENA | Quarto pequeno com computador antigo e microfone pendurado, cartazes sem texto na parede. |
| c04_trofeu.png | RECORTE | Troféu simples de metal dourado em forma de microfone, sem inscrição. |
| c05_cds.png | RECORTE | Pilha de CDs em capinhas transparentes com encartes lisos. |

### rv_quebrada_043 — Centro Cultural da Juventude (Vila Nova Cachoeirinha, SP)

- **Quadro:** Quebrada que transforma · **Dia 85, 15h**
- **Estilo:** igual ao fundo_01 do quadro Quebrada que transforma (muro cinza, foto P&B de bairro, papel rasgado azul #0057FF e laranja #FF7A00).
- **Gancho (só referência, não escrever na imagem):** "Um centro cultural feito para a juventude"
- **Salvar em:** rapvoz_videos/rv_quebrada_043/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Escada de concreto subindo em perspectiva com luz laranja no topo e um par de tênis no primeiro degrau, fundo azul. |
| c01_cena.png | CENA | Prédio de concreto amplo de centro cultural na zona norte de São Paulo, sem placa legível. |
| c02_cena.png | CENA | Pista de skate interna com jovens fictícios de longe. |
| c03_cena.png | CENA | Estúdio de gravação comunitário, sem pessoas. |
| c04_skate.png | RECORTE | Skate com rodas laranja, sem desenhos de marca. |
| c05_fone.png | RECORTE | Fone de ouvido grande azul. |

### rv_bronx_043 — Killing Me Softly (Fugees, 1996)

- **Quadro:** Do Bronx pro mundo · **Dia 85, 18h**
- **Estilo:** igual ao fundo_01 do quadro Do Bronx pro mundo (preto, vermelho #E53935, foto P&B dura com retícula, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "Uma regravação que virou o maior hit deles"
- **Salvar em:** rapvoz_videos/rv_bronx_043/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Microfone antigo envolto em luz vermelha suave em close, pétalas caindo, fundo preto. |
| c01_fugees.png | RECORTE (pessoa real) | Trio de hip-hop dos anos 90, uma cantora no centro e dois MCs dos lados, roupas largas. Referência: Fugees por volta de 1996. |
| c02_cena.png | CENA | Rua de Nova Jersey nos anos 90 com casas de tijolo. |
| c03_cena.png | CENA | Estúdio caseiro num porão com instrumentos, luz vermelha. |
| c04_vinil.png | RECORTE | LP de vinil com selo vermelho liso. |
| c05_rosa.png | RECORTE | Rosa vermelha com o caule cortado. |

### rv_raiz_043 — Kamau e o rap dos anos 2000

- **Quadro:** Raiz · **Dia 86, 13h**
- **Estilo:** igual ao fundo_01 do quadro Raiz (preto, papel de jornal, amarelo #FFD500, foto P&B com retícula, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "Rima, técnica e independência"
- **Salvar em:** rapvoz_videos/rv_raiz_043/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Caneta-tinteiro em close escrevendo num papel com traços ilegíveis, gota de tinta, luz amarela de luminária, fundo preto. |
| c01_kamau.png | RECORTE (pessoa real) | Rapper paulistano de barba e boné, camisa xadrez, olhar concentrado. Referência: Kamau. |
| c02_cena.png | CENA | Loja de discos pequena no centro de São Paulo, prateleiras de vinil, sem placas legíveis. |
| c03_caneta.png | RECORTE | Caneta-tinteiro preta com detalhes dourados. |
| c04_cena.png | CENA | Sarau de rap num bar pequeno, luz amarela, plateia fictícia de costas. |
| c05_fone.png | RECORTE | Fone de ouvido grande de estúdio, sem marca. |

### rv_sabia_043 — O que é turntablism

- **Quadro:** Você sabia? · **Dia 86, 15h**
- **Estilo:** igual ao fundo_01 do quadro Você sabia? (preto, verde #32E65A, foto P&B com retícula forte, papel rasgado, clima de revista de curiosidades).
- **Gancho (só referência, não escrever na imagem):** "Quando o toca-discos vira instrumento"
- **Salvar em:** rapvoz_videos/rv_sabia_043/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Mão de DJ sobre um disco de vinil girando em close, borrão de movimento, luz verde forte, fundo preto. |
| c01_toca.png | RECORTE | Toca-discos com braço e agulha, visto de cima, sem marca. |
| c02_cena.png | CENA | Campeonato de DJs com uma mesa iluminada no palco, público fictício de costas. |
| c03_mixer.png | RECORTE | Mixer de DJ com dois canais e crossfader, sem marca. |
| c04_cena.png | CENA | DJ fictício de costas com fones, mexendo em dois toca-discos. |
| c05_agulha.png | RECORTE | Agulha de toca-discos em macro. |

### rv_mulheres_043 — Pink Friday (Nicki Minaj, 2010)

- **Quadro:** Mulheres no mic · **Dia 86, 18h**
- **Estilo:** igual ao fundo_01 do quadro Mulheres no mic (roxo #7C3AED, rosa #FF2E88, papel amassado, retícula, luz de palco, giz colorido).
- **Gancho (só referência, não escrever na imagem):** "A estreia que levou o rap ao rosa"
- **Salvar em:** rapvoz_videos/rv_mulheres_043/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Peruca rosa choque sobre um suporte em close, luz roxa, brilho, fundo preto rasgado. |
| c01_nicki.png | RECORTE (pessoa real) | Rapper de Trinidad e Tobago e Nova York de peruca rosa e roupa extravagante, pose teatral. Referência: Nicki Minaj por volta de 2010. |
| c02_cena.png | CENA | Queens, Nova York, rua com casas e trem elevado. |
| c03_peruca.png | RECORTE | Peruca rosa choque lisa. |
| c04_cena.png | CENA | Show em arena com luz rosa e público fictício de costas. |
| c05_batom.png | RECORTE | Batom rosa aberto. |

### rv_faixa_044 — Rap da Felicidade (Cidinho e Doca, 1995)

- **Quadro:** Por trás da faixa · **Dia 87, 13h**
- **Estilo:** igual ao fundo_01 do quadro Por trás da faixa (caderno creme, vermelho #E93335, foto P&B, equipamento analógico de estúdio, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "O refrão que o Brasil inteiro canta"
- **Salvar em:** rapvoz_videos/rv_faixa_044/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Equipe de som de baile funk em close, paredão de caixas com luzes vermelhas, fumaça, fundo preto. |
| c01_dupla.png | RECORTE (pessoa real) | Dupla de MCs cariocas dos anos 90 lado a lado, bermudas e camisetas largas, sorrindo. Referência: Cidinho e Doca. |
| c02_cena.png | CENA | Morro do Rio de Janeiro à noite visto de baixo, casas iluminadas subindo a encosta. |
| c03_cena.png | CENA | Baile funk em quadra coberta, luz vermelha e fumaça, público fictício de costas dançando. |
| c04_caixa.png | RECORTE | Caixa de som grande de baile, preta, com alto-falantes aparentes. |
| c05_fita.png | RECORTE | Fita cassete com etiqueta lisa sem texto. |

### rv_quebrada_044 — Redes da Maré (Rio)

- **Quadro:** Quebrada que transforma · **Dia 87, 15h**
- **Estilo:** igual ao fundo_01 do quadro Quebrada que transforma (muro cinza, foto P&B de bairro, papel rasgado azul #0057FF e laranja #FF7A00).
- **Gancho (só referência, não escrever na imagem):** "Uma ONG que mede a própria quebrada"
- **Salvar em:** rapvoz_videos/rv_quebrada_044/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Rede de pesca azul e laranja estendida em close com pontos de luz presos nos nós, fundo azul escuro. |
| c01_cena.png | CENA | Complexo da Maré visto de longe com a Linha Vermelha e a Baía de Guanabara. |
| c02_cena.png | CENA | Galpão cultural com apresentação de dança e público fictício de costas. |
| c03_prancheta.png | RECORTE | Prancheta com formulário de pesquisa ilegível e caneta. |
| c04_cena.png | CENA | Rua da Maré com casas coloridas de vários andares, sem placas. |
| c05_rede.png | RECORTE | Rede de pesca dobrada com boias laranja. |

### rv_bronx_044 — Donuts (J Dilla, 2006)

- **Quadro:** Do Bronx pro mundo · **Dia 87, 18h**
- **Estilo:** igual ao fundo_01 do quadro Do Bronx pro mundo (preto, vermelho #E53935, foto P&B dura com retícula, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "Um disco feito num quarto de hospital"
- **Salvar em:** rapvoz_videos/rv_bronx_044/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Rosquinha de confeitaria em cima de um disco de vinil em close, luz vermelha, fundo preto com retícula. |
| c01_dilla.png | RECORTE (pessoa real) | Produtor americano de boné e barba rala, fones no pescoço, olhar concentrado. Referência: J Dilla. |
| c02_cena.png | CENA | Quarto de hospital simples com um sampler sobre a mesa ao lado da cama, sem pessoas. |
| c03_sampler.png | RECORTE | Sampler portátil pequeno com botões, sem marca. |
| c04_donut.png | RECORTE | Rosquinha com cobertura vermelha. |
| c05_cena.png | CENA | Detroit nos anos 90, rua com casas de madeira e neve. |

### rv_raiz_044 — Da Guedes e o rap de Porto Alegre

- **Quadro:** Raiz · **Dia 88, 13h**
- **Estilo:** igual ao fundo_01 do quadro Raiz (preto, papel de jornal, amarelo #FFD500, foto P&B com retícula, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "O rap gaúcho também tem raiz"
- **Salvar em:** rapvoz_videos/rv_raiz_044/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Cuia de chimarrão ao lado de um microfone de mão em close, vapor subindo, luz amarela, fundo preto rasgado. |
| c01_grupo.png | RECORTE (pessoa real) | Grupo de rap gaúcho dos anos 2000, jovens de boné e jaqueta, de pé numa rua. Referência: Da Guedes. |
| c02_cena.png | CENA | Porto Alegre vista do Guaíba ao pôr do sol, silhueta da cidade. |
| c03_cuia.png | RECORTE | Cuia de chimarrão com bomba de metal. |
| c04_cena.png | CENA | Rua da periferia de Porto Alegre num dia frio, casas de madeira e alvenaria. |
| c05_vinil.png | RECORTE | LP de vinil com selo amarelo liso. |

### rv_sabia_044 — O que é ad-lib

- **Quadro:** Você sabia? · **Dia 88, 15h**
- **Estilo:** igual ao fundo_01 do quadro Você sabia? (preto, verde #32E65A, foto P&B com retícula forte, papel rasgado, clima de revista de curiosidades).
- **Gancho (só referência, não escrever na imagem):** "Aquele “yeah” no fundo tem nome"
- **Salvar em:** rapvoz_videos/rv_sabia_044/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Balão de fala de papel rasgado vazio em close saindo de um microfone, luz verde forte, fundo preto com retícula. |
| c01_balao.png | RECORTE | Balão de fala de quadrinho, de papel, vazio. |
| c02_cena.png | CENA | Cabine de gravação com um MC fictício de lado gritando para o microfone, luz verde. |
| c03_cena.png | CENA | Show com o MC fictício no palco e o público respondendo, de costas. |
| c04_microfone.png | RECORTE | Microfone de estúdio com filtro anti-sopro. |
| c05_ondas.png | RECORTE | Pequenas ondas sonoras desenhadas em papel recortado. |

### rv_mulheres_044 — Ms. Dynamite e o Mercury Prize (2002)

- **Quadro:** Mulheres no mic · **Dia 88, 18h**
- **Estilo:** igual ao fundo_01 do quadro Mulheres no mic (roxo #7C3AED, rosa #FF2E88, papel amassado, retícula, luz de palco, giz colorido).
- **Gancho (só referência, não escrever na imagem):** "A rapper britânica que levou o prêmio"
- **Salvar em:** rapvoz_videos/rv_mulheres_044/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Estopim de dinamite aceso em close soltando faíscas rosa, fundo roxo escuro com retícula. |
| c01_dynamite.png | RECORTE (pessoa real) | Rapper e cantora britânica jovem de cabelo preso, sorriso aberto, microfone na mão. Referência: Ms. Dynamite por volta de 2002. |
| c02_cena.png | CENA | Rua de Londres com casas geminadas e céu nublado. |
| c03_trofeu.png | RECORTE | Troféu simples de acrílico sem inscrição. |
| c04_cena.png | CENA | Cerimônia de premiação vista do fundo, mesas e palco iluminado em roxo. |
| c05_faisca.png | RECORTE | Estrela de faíscas como fogos de artifício. |

### rv_faixa_045 — Vida Loka, Parte I (Racionais, 2002)

- **Quadro:** Por trás da faixa · **Dia 89, 13h**
- **Estilo:** igual ao fundo_01 do quadro Por trás da faixa (caderno creme, vermelho #E93335, foto P&B, equipamento analógico de estúdio, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "Antes da Parte II, veio esta"
- **Salvar em:** rapvoz_videos/rv_faixa_045/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Telefone público de rua com o fone pendurado balançando em close, luz vermelha, chuva fina, fundo preto. |
| c01_brown.png | RECORTE (pessoa real) | Rapper paulistano de gorro e óculos escuros, falando ao telefone de rua. Referência: Mano Brown por volta de 2002. |
| c02_cena.png | CENA | Rua da periferia de São Paulo de madrugada, garoa, luz de poste, sem pessoas. |
| c03_orelhao.png | RECORTE | Orelhão (cabine de telefone público) brasileiro, laranja, sem texto. |
| c04_cena.png | CENA | Interior de carro estacionado à noite visto do banco de trás, rádio aceso, rua molhada lá fora. |
| c05_corrente.png | RECORTE | Corrente fina prateada com um pingente simples de cruz. |

### rv_quebrada_045 — Casa de Cultura Hip Hop Curitiba

- **Quadro:** Quebrada que transforma · **Dia 89, 15h**
- **Estilo:** igual ao fundo_01 do quadro Quebrada que transforma (muro cinza, foto P&B de bairro, papel rasgado azul #0057FF e laranja #FF7A00).
- **Gancho (só referência, não escrever na imagem):** "O hip-hop também tem casa no Sul"
- **Salvar em:** rapvoz_videos/rv_quebrada_045/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Pinhão aberto ao lado de um microfone de mão em close, luz laranja, fundo azul com textura de muro. |
| c01_cena.png | CENA | Casa de cultura com fachada grafitada sem letras numa rua de Curitiba, dia nublado. |
| c02_cena.png | CENA | Oficina de DJ com jovens fictícios de costas em volta de uma mesa de som. |
| c03_cena.png | CENA | Batalha de rima numa praça de Curitiba à noite, público fictício de costas. |
| c04_pinha.png | RECORTE | Pinha de araucária com pinhões. |
| c05_spray.png | RECORTE | Lata de spray laranja sem rótulo. |

### rv_bronx_045 — Get Rich or Die Tryin' (50 Cent, 2003)

- **Quadro:** Do Bronx pro mundo · **Dia 89, 18h**
- **Estilo:** igual ao fundo_01 do quadro Do Bronx pro mundo (preto, vermelho #E53935, foto P&B dura com retícula, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "Uma das maiores estreias da história do rap"
- **Salvar em:** rapvoz_videos/rv_bronx_045/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Pilha alta de CDs embalados em close vista de baixo, como uma torre, luz vermelha dura, fundo preto rasgado. |
| c01_50.png | RECORTE (pessoa real) | Rapper americano musculoso de regata branca e boné, olhar sério. Referência: 50 Cent por volta de 2003. |
| c02_cena.png | CENA | Rua do Queens, Nova York, com casas geminadas, sem placas. |
| c03_cena.png | CENA | Fila enorme na porta de uma loja de discos, pessoas fictícias de costas. |
| c04_microfone.png | RECORTE | Microfone de mão preto com cabo vermelho. |
| c05_cd.png | RECORTE | CD em capinha com encarte vermelho liso. |

### rv_raiz_045 — Criolo e Emicida ao vivo (2013)

- **Quadro:** Raiz · **Dia 90, 13h**
- **Estilo:** igual ao fundo_01 do quadro Raiz (preto, papel de jornal, amarelo #FFD500, foto P&B com retícula, papel rasgado).
- **Gancho (só referência, não escrever na imagem):** "Dois nomes do rap no mesmo palco"
- **Salvar em:** rapvoz_videos/rv_raiz_045/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Dois microfones de mão encostados um no outro em close, luz amarela forte de palco, fumaça, fundo preto. |
| c01_dupla.png | RECORTE (pessoa real) | Dois rappers paulistanos lado a lado no palco, um de barba e gorro, outro de boné, os dois sorrindo. Referência: Criolo e Emicida por volta de 2013. |
| c02_cena.png | CENA | Casa de shows lotada vista do fundo, palco iluminado em amarelo, público fictício de costas. |
| c03_ingresso.png | RECORTE | Ingresso de papel picotado, liso, sem texto. |
| c04_cena.png | CENA | Camarim com espelho de lâmpadas, duas cadeiras e roupas penduradas, sem pessoas. |
| c05_microfones.png | RECORTE | Dois microfones de mão cruzados. |

### rv_sabia_045 — O que é rap consciente

- **Quadro:** Você sabia? · **Dia 90, 15h**
- **Estilo:** igual ao fundo_01 do quadro Você sabia? (preto, verde #32E65A, foto P&B com retícula forte, papel rasgado, clima de revista de curiosidades).
- **Gancho (só referência, não escrever na imagem):** "Um rótulo que nasceu no rap nacional"
- **Salvar em:** rapvoz_videos/rv_sabia_045/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Lâmpada acesa dentro de um microfone de mão desenhado em close, luz verde, fundo preto rasgado. |
| c01_lampada.png | RECORTE | Lâmpada incandescente acesa. |
| c02_cena.png | CENA | Roda de conversa num centro cultural, jovens fictícios sentados de costas. |
| c03_livros.png | RECORTE | Pilha de livros gastos sem títulos legíveis. |
| c04_cena.png | CENA | Muro da periferia com mural colorido sem letras, rua vazia. |
| c05_jornal.png | RECORTE | Jornal dobrado com manchetes ilegíveis. |

### rv_mulheres_045 — Laila's Wisdom (Rapsody, 2017)

- **Quadro:** Mulheres no mic · **Dia 90, 18h**
- **Estilo:** igual ao fundo_01 do quadro Mulheres no mic (roxo #7C3AED, rosa #FF2E88, papel amassado, retícula, luz de palco, giz colorido).
- **Gancho (só referência, não escrever na imagem):** "Uma rapper que escreve como professora"
- **Salvar em:** rapvoz_videos/rv_mulheres_045/imagens/

| Arquivo | Tipo | Descrição |
|---|---|---|
| g00_abertura.png | ABERTURA | Mão de avó segurando a mão de uma jovem em close sobre um caderno, luz rosa e roxa suave, fundo escuro. |
| c01_rapsody.png | RECORTE (pessoa real) | Rapper americana de óculos e cabelo preso, sorriso sereno, microfone na mão. Referência: Rapsody. |
| c02_cena.png | CENA | Cidade pequena da Carolina do Norte com casas de madeira e árvores. |
| c03_caderno.png | RECORTE | Caderno antigo aberto com escrita ilegível e uma flor seca. |
| c04_cena.png | CENA | Estúdio com piano e luz roxa, sem pessoas. |
| c05_oculos.png | RECORTE | Óculos de grau de armação redonda. |

---

## 4. Lista de conferência

Imagens novas a gerar:

| Tipo | Quantidade |
|---|---|
| ABERTURA (1080×1920, sem transparência) | 90 |
| CENA (1000×1250, transparente) | 190 |
| RECORTE (objeto) | 199 |
| RECORTE (pessoa real, desenho) | 61 |
| **Total** | **540** |

**Por vídeo:**

| Vídeo | Imagens | Arquivos |
|---|---|---|
| rv_faixa_031 | 6 | g00_abertura.png, c01_brown.png, c02_cena.png, c03_bola.png, c04_cena.png, c05_radio.png |
| rv_quebrada_031 | 6 | g00_abertura.png, c01_cena.png, c02_cena.png, c03_painel.png, c04_tambor.png, c05_cena.png |
| rv_bronx_031 | 6 | g00_abertura.png, c01_sergio.png, c02_grupo.png, c03_cena.png, c04_piano.png, c05_vinil.png |
| rv_raiz_031 | 6 | g00_abertura.png, c01_rzo.png, c02_cena.png, c03_cena.png, c04_vinil.png, c05_bone.png |
| rv_sabia_031 | 6 | g00_abertura.png, c01_metronomo.png, c02_cena.png, c03_coracao.png, c04_cena.png, c05_bumbo.png |
| rv_mulheres_031 | 6 | g00_abertura.png, c01_negrali.png, c02_cena.png, c03_claquete.png, c04_cena.png, c05_microfone.png |
| rv_faixa_032 | 6 | g00_abertura.png, c01_criolo.png, c02_cena.png, c03_relogio.png, c04_cena.png, c05_caderno.png |
| rv_quebrada_032 | 6 | g00_abertura.png, c01_cena.png, c02_cena.png, c03_cofre.png, c04_cena.png, c05_tambor.png |
| rv_bronx_032 | 6 | g00_abertura.png, c01_snoop.png, c02_pharrell.png, c03_cena.png, c04_cena.png, c05_oculos.png |
| rv_raiz_032 | 6 | g00_abertura.png, c01_nelson.png, c02_cena.png, c03_cena.png, c04_papelao.png, c05_radio.png |
| rv_sabia_032 | 6 | g00_abertura.png, c01_anzol.png, c02_cena.png, c03_cerebro.png, c04_cena.png, c05_disco.png |
| rv_mulheres_032 | 6 | g00_abertura.png, c01_stefanie.png, c02_cena.png, c03_cena.png, c04_brincos.png, c05_caderno.png |
| rv_faixa_033 | 6 | g00_abertura.png, c01_bk.png, c02_cena.png, c03_folha.png, c04_cena.png, c05_fone.png |
| rv_quebrada_033 | 6 | g00_abertura.png, c01_cena.png, c02_cena.png, c03_giz.png, c04_cena.png, c05_caderno.png |
| rv_bronx_033 | 6 | g00_abertura.png, c01_knaan.png, c02_cena.png, c03_cena.png, c04_bola.png, c05_vuvuzela.png |
| rv_raiz_033 | 6 | g00_abertura.png, c01_dexter.png, c02_cena.png, c03_caderno.png, c04_cena.png, c05_microfone.png |
| rv_sabia_033 | 6 | g00_abertura.png, c01_maos.png, c02_cena.png, c03_cena.png, c04_microfones.png, c05_cabos.png |
| rv_mulheres_033 | 6 | g00_abertura.png, c01_ebony.png, c02_cena.png, c03_cena.png, c04_tesoura.png, c05_fone.png |
| rv_faixa_034 | 6 | g00_abertura.png, c01_racionais.png, c02_cena.png, c03_jornal.png, c04_cena.png, c05_vinil.png |
| rv_quebrada_034 | 6 | g00_abertura.png, c01_cena.png, c02_cena.png, c03_pincel.png, c04_cena.png, c05_mapa.png |
| rv_bronx_034 | 6 | g00_abertura.png, c01_grupo.png, c02_cena.png, c03_carro.png, c04_cena.png, c05_vinil.png |
| rv_raiz_034 | 6 | g00_abertura.png, c01_grupo.png, c02_cena.png, c03_cena.png, c04_vinil.png, c05_fita.png |
| rv_sabia_034 | 6 | g00_abertura.png, c01_microfone.png, c02_cena.png, c03_cena.png, c04_ondas.png, c05_fone.png |
| rv_mulheres_034 | 6 | g00_abertura.png, c01_duquesa.png, c02_cena.png, c03_coroa.png, c04_cena.png, c05_microfone.png |
| rv_faixa_035 | 6 | g00_abertura.png, c01_emicida.png, c02_pitty.png, c03_cena.png, c04_guitarra.png, c05_xicara.png |
| rv_quebrada_035 | 6 | g00_abertura.png, c01_cena.png, c02_cena.png, c03_taca.png, c04_chuteira.png, c05_bola.png |
| rv_bronx_035 | 6 | g00_abertura.png, c01_dupla.png, c02_cena.png, c03_corrente.png, c04_toca.png, c05_cena.png |
| rv_raiz_035 | 6 | g00_abertura.png, c01_cena.png, c02_tv.png, c03_cena.png, c04_camera.png, c05_controle.png |
| rv_sabia_035 | 6 | g00_abertura.png, c01_cena.png, c02_cena.png, c03_808.png, c04_cena.png, c05_balaclava.png |
| rv_mulheres_035 | 6 | g00_abertura.png, c01_budah.png, c02_cena.png, c03_cena.png, c04_violao.png, c05_concha.png |
| rv_faixa_036 | 6 | g00_abertura.png, c01_criolo.png, c02_cena.png, c03_incenso.png, c04_cena.png, c05_vinil.png |
| rv_quebrada_036 | 6 | g00_abertura.png, c01_cena.png, c02_cena.png, c03_cena.png, c04_engrenagem.png, c05_spray.png |
| rv_bronx_036 | 6 | g00_abertura.png, c01_cena.png, c02_cena.png, c03_espada.png, c04_cena.png, c05_vinil.png |
| rv_raiz_036 | 6 | g00_abertura.png, c01_revista.png, c02_cena.png, c03_cena.png, c04_tesoura.png, c05_camera.png |
| rv_sabia_036 | 6 | g00_abertura.png, c01_cena.png, c02_radio.png, c03_cena.png, c04_onibus.png, c05_teclado.png |
| rv_mulheres_036 | 6 | g00_abertura.png, c01_clara.png, c02_cena.png, c03_cena.png, c04_bone.png, c05_caderno.png |
| rv_faixa_037 | 6 | g00_abertura.png, c01_djonga.png, c02_cena.png, c03_tigre.png, c04_cena.png, c05_microfone.png |
| rv_quebrada_037 | 6 | g00_abertura.png, c01_cena.png, c02_cena.png, c03_mascaras.png, c04_cena.png, c05_refletor.png |
| rv_bronx_037 | 6 | g00_abertura.png, c01_dre.png, c02_cena.png, c03_sinte.png, c04_cena.png, c05_vinil.png |
| rv_raiz_037 | 6 | g00_abertura.png, c01_brown.png, c02_cena.png, c03_vinil.png, c04_cena.png, c05_globo.png |
| rv_sabia_037 | 6 | g00_abertura.png, c01_fita.png, c02_cena.png, c03_cena.png, c04_vinil.png, c05_xicara.png |
| rv_mulheres_037 | 6 | g00_abertura.png, c01_cynthia.png, c02_cena.png, c03_cena.png, c04_lampada.png, c05_teclado.png |
| rv_faixa_038 | 6 | g00_abertura.png, c01_brown.png, c02_cena.png, c03_lenco.png, c04_cena.png, c05_terco.png |
| rv_quebrada_038 | 6 | g00_abertura.png, c01_cena.png, c02_cena.png, c03_cena.png, c04_chave.png, c05_toca.png |
| rv_bronx_038 | 6 | g00_abertura.png, c01_grupo.png, c02_cena.png, c03_relogio.png, c04_sirene.png, c05_cena.png |
| rv_raiz_038 | 6 | g00_abertura.png, c01_racionais.png, c02_cena.png, c03_tinta.png, c04_cena.png, c05_vinil.png |
| rv_sabia_038 | 6 | g00_abertura.png, c01_martelo.png, c02_cena.png, c03_contrato.png, c04_sampler.png, c05_vinil.png |
| rv_mulheres_038 | 6 | g00_abertura.png, c01_kmila.png, c02_cena.png, c03_cena.png, c04_portao.png, c05_microfone.png |
| rv_faixa_039 | 6 | g00_abertura.png, c01_sabotage.png, c02_cena.png, c03_cena.png, c04_bone.png, c05_vinil.png |
| rv_quebrada_039 | 6 | g00_abertura.png, c01_documento.png, c02_cena.png, c03_cena.png, c04_carimbo.png, c05_bau.png |
| rv_bronx_039 | 6 | g00_abertura.png, c01_hammer.png, c02_cena.png, c03_calca.png, c04_disco.png, c05_cena.png |
| rv_raiz_039 | 6 | g00_abertura.png, c01_bk.png, c02_cena.png, c03_coroa.png, c04_cena.png, c05_tijolos.png |
| rv_sabia_039 | 6 | g00_abertura.png, c01_regua.png, c02_caderno.png, c03_cena.png, c04_metronomo.png, c05_cena.png |
| rv_mulheres_039 | 6 | g00_abertura.png, c01_grupo.png, c02_cena.png, c03_cena.png, c04_microfones.png, c05_ipe.png |
| rv_faixa_040 | 6 | g00_abertura.png, c01_racionais.png, c02_cena.png, c03_cena.png, c04_passe.png, c05_tenis.png |
| rv_quebrada_040 | 6 | g00_abertura.png, c01_cena.png, c02_cena.png, c03_livros.png, c04_cena.png, c05_mochila.png |
| rv_bronx_040 | 6 | g00_abertura.png, c01_cena.png, c02_mc1.png, c03_mc2.png, c04_fita.png, c05_microfone.png |
| rv_raiz_040 | 6 | g00_abertura.png, c01_baco.png, c02_cena.png, c03_vela.png, c04_cena.png, c05_vinil.png |
| rv_sabia_040 | 6 | g00_abertura.png, c01_cena.png, c02_cena.png, c03_luvas.png, c04_livro.png, c05_microfones.png |
| rv_mulheres_040 | 6 | g00_abertura.png, c01_livia.png, c02_cena.png, c03_cena.png, c04_holofote.png, c05_fita.png |
| rv_faixa_041 | 6 | g00_abertura.png, c01_gog.png, c02_cena.png, c03_cena.png, c04_caderno.png, c05_microfone.png |
| rv_quebrada_041 | 6 | g00_abertura.png, c01_cena.png, c02_cena.png, c03_cena.png, c04_caderno.png, c05_microfone.png |
| rv_bronx_041 | 6 | g00_abertura.png, c01_kanye.png, c02_cena.png, c03_urso.png, c04_mochila.png, c05_cena.png |
| rv_raiz_041 | 6 | g00_abertura.png, c01_djonga.png, c02_cena.png, c03_cena.png, c04_saco.png, c05_vinil.png |
| rv_sabia_041 | 6 | g00_abertura.png, c01_vinis.png, c02_cena.png, c03_cd.png, c04_celular.png, c05_fita.png |
| rv_mulheres_041 | 6 | g00_abertura.png, c01_julia.png, c02_cena.png, c03_celular.png, c04_cena.png, c05_tenis.png |
| rv_faixa_042 | 6 | g00_abertura.png, c01_negrali.png, c02_cena.png, c03_skate.png, c04_cena.png, c05_cd.png |
| rv_quebrada_042 | 6 | g00_abertura.png, c01_cena.png, c02_cena.png, c03_cena.png, c04_maos.png, c05_marmita.png |
| rv_bronx_042 | 6 | g00_abertura.png, c01_dy.png, c02_cena.png, c03_cena.png, c04_galao.png, c05_caixa.png |
| rv_raiz_042 | 6 | g00_abertura.png, c01_grupo.png, c02_cena.png, c03_balanca.png, c04_cena.png, c05_fita.png |
| rv_sabia_042 | 6 | g00_abertura.png, c01_corrente.png, c02_caderno.png, c03_cena.png, c04_cena.png, c05_lapis.png |
| rv_mulheres_042 | 6 | g00_abertura.png, c01_kim.png, c02_cena.png, c03_cena.png, c04_microfone.png, c05_vinil.png |
| rv_faixa_043 | 6 | g00_abertura.png, c01_emicida.png, c02_cena.png, c03_cena.png, c04_trofeu.png, c05_cds.png |
| rv_quebrada_043 | 6 | g00_abertura.png, c01_cena.png, c02_cena.png, c03_cena.png, c04_skate.png, c05_fone.png |
| rv_bronx_043 | 6 | g00_abertura.png, c01_fugees.png, c02_cena.png, c03_cena.png, c04_vinil.png, c05_rosa.png |
| rv_raiz_043 | 6 | g00_abertura.png, c01_kamau.png, c02_cena.png, c03_caneta.png, c04_cena.png, c05_fone.png |
| rv_sabia_043 | 6 | g00_abertura.png, c01_toca.png, c02_cena.png, c03_mixer.png, c04_cena.png, c05_agulha.png |
| rv_mulheres_043 | 6 | g00_abertura.png, c01_nicki.png, c02_cena.png, c03_peruca.png, c04_cena.png, c05_batom.png |
| rv_faixa_044 | 6 | g00_abertura.png, c01_dupla.png, c02_cena.png, c03_cena.png, c04_caixa.png, c05_fita.png |
| rv_quebrada_044 | 6 | g00_abertura.png, c01_cena.png, c02_cena.png, c03_prancheta.png, c04_cena.png, c05_rede.png |
| rv_bronx_044 | 6 | g00_abertura.png, c01_dilla.png, c02_cena.png, c03_sampler.png, c04_donut.png, c05_cena.png |
| rv_raiz_044 | 6 | g00_abertura.png, c01_grupo.png, c02_cena.png, c03_cuia.png, c04_cena.png, c05_vinil.png |
| rv_sabia_044 | 6 | g00_abertura.png, c01_balao.png, c02_cena.png, c03_cena.png, c04_microfone.png, c05_ondas.png |
| rv_mulheres_044 | 6 | g00_abertura.png, c01_dynamite.png, c02_cena.png, c03_trofeu.png, c04_cena.png, c05_faisca.png |
| rv_faixa_045 | 6 | g00_abertura.png, c01_brown.png, c02_cena.png, c03_orelhao.png, c04_cena.png, c05_corrente.png |
| rv_quebrada_045 | 6 | g00_abertura.png, c01_cena.png, c02_cena.png, c03_cena.png, c04_pinha.png, c05_spray.png |
| rv_bronx_045 | 6 | g00_abertura.png, c01_50.png, c02_cena.png, c03_cena.png, c04_microfone.png, c05_cd.png |
| rv_raiz_045 | 6 | g00_abertura.png, c01_dupla.png, c02_cena.png, c03_ingresso.png, c04_cena.png, c05_microfones.png |
| rv_sabia_045 | 6 | g00_abertura.png, c01_lampada.png, c02_cena.png, c03_livros.png, c04_cena.png, c05_jornal.png |
| rv_mulheres_045 | 6 | g00_abertura.png, c01_rapsody.png, c02_cena.png, c03_caderno.png, c04_cena.png, c05_oculos.png |
| **Total** | **540** | 90 pastas × 6 imagens |

## 5. Prompt de verificação (mandar ao Codex quando ele disser que terminou)

```
Antes de compactar, confira a entrega do Lote 3 da RapVoz contra a seção 4 do arquivo rapvoz_lote3_pedido.md:

1. Devem existir 90 pastas em rapvoz_videos/ (do rv_faixa_031 ao rv_mulheres_045), cada uma com a subpasta imagens/, um manifest.md e um preview.png.
2. Cada pasta deve ter os 6 arquivos da seção 4. Imagens novas esperadas: 540 (90 aberturas, 190 cenas, 199 recortes de objeto e 61 recortes de pessoa real).
3. Todo g00_abertura.png deve ter 1080 x 1920 px e NÃO pode ter transparência. Toda CENA deve ter 1000 x 1250 px com canal alfa. Todo RECORTE deve ter o lado maior com 1400 px e canal alfa.
4. Nenhuma imagem pode ter texto legível, número, logo ou marca. Pessoas reais só em desenho com traço visível, nunca com aparência de foto, e sempre adultas.
5. Nas aberturas, a faixa de y 260 a 700 deve estar mais calma e escura (sem nada importante), e o assunto principal deve ocupar o centro e a parte de baixo.
6. Gere um relatório verificacao_lote3.md com uma tabela: vídeo | arquivos encontrados (de quantos esperados) | tamanhos corretos (sim/não) | problemas. No fim, o total de imagens encontradas, a lista de tudo que faltou ou está fora do padrão e a lista de retratos trocados por objeto por bloqueio de figura pública.
7. Se faltar algo ou houver imagem fora do padrão, gere de novo só esses arquivos, rode a conferência outra vez e só então compacte o rapvoz_lote3.zip.
```

---

## 6. Regras de montagem deste lote (para mim, não é para o Codex)

- **Abertura (0 a 3 s):** g00_abertura em tela cheia com zoom lento; frase-gancho grande no centro da faixa de cima (Anton, até ~9 palavras, legível em menos de 1 s); voz entra em 0,1 s, sem pausa na primeira frase; batida boom bap própria por baixo da voz; transição com scratch para a primeira cena.
- **Legenda:** blocos por sentido (terminam em pontuação, nunca em artigo, preposição ou "que"); no máximo 2 linhas equilibradas; nenhuma viúva; sem separar nome próprio, data ou título entre aspas; caixa centralizada na tela (x = 540), largura até 780 px.
- **Roteiro:** checagem de 3 fontes antes de narrar; se a checagem mudar um fato do gancho, eu ajusto a frase (ela não está na imagem). Vídeos acima de 1 minuto. Sem pedir para seguir e sem tela de fontes (fontes na legenda do post).
- **Depois de 2 semanas no ar:** puxar retenção e fontes de tráfego e ajustar a abertura antes de montar a segunda metade.
- **Capa (modelo C aprovado em 30/11):** faixa na cor do quadro com o nome do quadro, bloco preto com a pergunta-gancho em 3 linhas e a imagem principal do vídeo no centro-baixo. A capa reaproveita as imagens deste pedido; o Codex não precisa gerar nada a mais para ela.
- **Pautas:** a maioria é de rap nacional, seguindo a análise do YouTube (temas brasileiros renderam bem mais). A checagem de 3 fontes vem antes do roteiro; se uma pauta não se sustentar, eu troco o tema e reaproveito as imagens que servirem.
