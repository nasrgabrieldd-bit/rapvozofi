# Dados das thumbs novas (TA) dos longos antigos do RapVoz.
# Campos: id, pessoa, layout, chamada, linhas, destaque, gatilho, fato, quem, expressao, cena, toque, buscas
I = []
def T(id, pessoa, layout, chamada, linhas, destaque, gatilho, fato, quem, expressao, cena, toque, buscas):
    I.append(dict(id=id, pessoa=pessoa, layout=layout, chamada=chamada, linhas=linhas, destaque=destaque,
                  gatilho=gatilho, fato=fato, quem=quem, expressao=expressao, cena=cena, toque=toque, buscas=buscas))

RAIZ = "amarelo do quadro Raiz (#FFD500)"
FAIXA = "vermelho do quadro Por Trás da Faixa (#E93335)"
VOCE = "verde do quadro Você Sabia (#32E65A)"
QUEB = "azul do quadro Quebrada que Transforma (#0057FF)"
BRONX = "vermelho do quadro Do Bronx pro Mundo (#E53935)"
MULH = "roxo do quadro Mulheres no Mic (#7C3AED), reforçando o roxo da marca"
GTA = "laranja do quadro Rap no GTA (#FF8C1A)"
LINHA = "amarelo da Linha do Rap (#FFC72C)"
MITO = "vermelho do Mito ou Fato (#E63946)"
CADERNO = "verde-água do Caderno do Rap (#2EC4B6)"

# ---------------- PARTE 1: yt_001 a yt_017 ----------------
T("yt_001", "Racionais MC's (Mano Brown, Ice Blue, Edi Rock e KL Jay)", "centro",
  "EM SÓ 9 ANOS", ["DE 2 FAIXAS", "AO PRÓPRIO SELO"], 1, "contraste",
  "Em nove anos, o grupo saiu de duas faixas numa coletânea para um disco lançado pelo próprio selo, que depois chegaria até a lista de leitura de um vestibular.",
  "Os quatro Racionais MC's por volta de 1990 (todos com cerca de 20 anos): Mano Brown na frente, no centro, maior; Ice Blue, Edi Rock e KL Jay logo atrás, um pouco menores, todos com o rosto inteiro visível",
  "olhar firme e sério para a câmera, confiança de quem está começando, sem pose de ameaça",
  "atrás, rua de periferia paulistana no fim da tarde (sobrados de bloco, fios) bem desfocada, e um toca-fitas antigo genérico brilhando no canto de cima à esquerda",
  RAIZ, ["Racionais MC's 1990 foto", "Racionais MC's Holocausto Urbano época grupo jovem", "Mano Brown jovem anos 90"])

T("yt_002", "Mano Brown", "esq",
  "LEITURA OBRIGATÓRIA", ["AO LADO", "DE CAMÕES"], 1, "contraste",
  "Na lista, na categoria poesia, ao lado dos sonetos de Camões, estava Sobrevivendo no Inferno.",
  "Mano Brown em 2002 (32 anos), do peito para cima",
  "olhar sério, concentrado e orgulhoso para a câmera",
  "na frente dele, um pouco abaixo do queixo, um livro grosso aberto com páginas claras iluminadas por uma luz dourada (páginas sem texto legível); atrás, estante de biblioteca desfocada. Nada de presídio, grade ou cela",
  FAIXA, ["Mano Brown 2002", "Mano Brown Nada Como um Dia Após o Outro Dia época", "Mano Brown entrevista anos 2000"])

T("yt_003", "Nelson Triunfo", "esq",
  "POR QUE ALI?", ["O SEGREDO", "ERA O CHÃO"], 1, "pergunta aberta",
  "Encontraram o largo da estação São Bento: um espaço amplo, com chão liso, perfeito para abrir a roda e ligar a caixa de som.",
  "Nelson Triunfo por volta de 1985 (cerca de 31 anos), com o cabelo black power enorme inteiro dentro da imagem",
  "sorriso largo e orgulhoso, olhar para a câmera, energia de dançarino",
  "atrás, o largo de uma estação de metrô dos anos 80 à noite, com chão de piso liso e brilhante refletindo as luzes, um pedaço de papelão no chão e uma caixa de som antiga genérica; dançarinos adultos fictícios desfocados ao fundo. Sem placa nem nome de estação",
  RAIZ, ["Nelson Triunfo anos 80", "Nelson Triunfo Funk e Cia 24 de Maio", "Nelson Triunfo São Bento break"])

T("yt_004", "James Brown", "dir",
  "QUEM TROUXE ELE?", ["JAMES BROWN", "EM SAMPA"], 0, "pergunta aberta",
  "O auge veio em 11 de novembro de 1978, quando a Chic Show levou James Brown ao ginásio do Palmeiras.",
  "James Brown em 1978 (45 anos), do peito para cima, cabelo do fim dos anos 70",
  "cantando com paixão, boca aberta no meio de um grito de palco, olhos quase fechados de emoção",
  "microfone antigo perto do queixo (sem cobrir o rosto); atrás, ginásio esportivo lotado dos anos 70 visto do palco, com público de cabelo black power de costas e braços para cima, bem desfocado. Sem escudo, faixa ou nome de clube",
  RAIZ, ["James Brown 1978 live", "James Brown concert late 1970s", "James Brown São Paulo 1978"])

T("yt_005", "Paulo Freire", "esq",
  "SÃO PAULO, 1989", ["PAULO FREIRE", "E O RAP?"], 1, "pergunta aberta",
  "Entre 1989 e 1991, o educador Paulo Freire foi secretário municipal de Educação de São Paulo, na gestão de Luiza Erundina. Segundo pesquisa da USP, a gestão abriu espaço para o hip-hop nas escolas, com um projeto chamado Rap, pensando a educação.",
  "Paulo Freire por volta de 1990 (68 anos), com a barba branca e os óculos característicos, do peito para cima",
  "olhar curioso e gentil para a câmera, leve sorriso de professor",
  "atrás, uma sala de aula de escola pública à noite com lousa verde vazia (sem nada escrito) e, encostado nela, um rádio toca-fitas antigo genérico e um microfone; luz de palco entrando pela janela",
  RAIZ, ["Paulo Freire 1990", "Paulo Freire secretário de Educação São Paulo 1989", "Paulo Freire retrato"])

T("yt_006", "Sabotage", "esq",
  "E VIROU ATOR", ["DA FAVELA", "A SUNDANCE"], 1, "contraste",
  "Foi criado pela mãe na Favela do Canão, no bairro do Brooklin [...] O Invasor estreou nos cinemas em abril de 2002 [...] e o filme foi premiado no Festival de Sundance como melhor filme latino-americano.",
  "Sabotage em 2002 (29 anos), do peito para cima",
  "sorriso confiante e leve, olhar direto para a câmera, expressão de quem está vivendo um momento bom",
  "atrás, à esquerda, um refletor de set de cinema aceso e uma claquete genérica sem nada escrito; ao fundo, bem desfocadas, as luzes de uma favela à noite. Sem pôster de filme real",
  RAIZ, ["Sabotage rapper 2002", "Sabotage O Invasor bastidores", "Sabotage Maestro do Canão"])

T("yt_007", "Rappin' Hood e Leci Brandão", "centro",
  "O 1º SHOW JUNTOS", ["DEPOIS DE", "QUASE 30 ANOS"], 1, "número",
  "Em 2026, uma sambista e um rapper dividiram um show inteiro pela primeira vez, depois de quase trinta anos de parceria.",
  "Rappin' Hood (2026, 54 anos) e Leci Brandão (2026, 81 anos) lado a lado, do peito para cima, os dois rostos inteiros e do mesmo tamanho, no centro; Rappin' Hood com o vitiligo fiel à referência",
  "os dois sorrindo de verdade, emocionados, olhando um para o outro ou para a câmera",
  "ele com um microfone, ela com um pandeiro genérico na mão (sem desenho); atrás, palco de festival à noite com luzes quentes e um cavaquinho desfocado no fundo",
  RAIZ, ["Leci Brandão Rappin' Hood Doce Maravilha 2026", "Rappin' Hood 2025", "Leci Brandão 2025 show"])

T("yt_008", "Emicida", "dir",
  "A VOZ DO POEMA", ["ATÉ FERNANDA", "MONTENEGRO"], 1, "contradição",
  "Na faixa, a cantora baiana Larissa Luz divide a música com Emicida, e a atriz Fernanda Montenegro declama o poema original. A voz de uma das maiores atrizes do país dentro de um rap.",
  "Emicida em 2019 (34 anos), do peito para cima",
  "olhar sereno e emocionado para a câmera, um sorriso contido",
  "atrás, à esquerda e bem desfocado, um palco de teatro antigo com cortinas e luz dourada; girassóis ilustrados espalhados no escuro ao redor dos ombros. Sem fachada real de teatro e sem capa do disco",
  FAIXA, ["Emicida 2019", "Emicida AmarElo show Theatro Municipal", "Emicida retrato 2019"])

T("yt_009", "Emicida", "esq",
  "O QUE INSPIROU?", ["UMA VIAGEM", "À ÁFRICA"], 1, "pergunta aberta",
  "O passo seguinte nasceu de uma viagem. Emicida foi a Angola e Cabo Verde, e muitas faixas do disco seguinte trazem essa conexão com o continente africano.",
  "Emicida em 2015 (30 anos), do peito para cima, um pouco mais jovem que no vídeo do AmarElo",
  "olhar pensativo e forte, de lado para a câmera",
  "atrás, à direita e desfocado, um pôr do sol largo sobre o mar e uma paisagem africana de litoral (sem bandeira nem monumento real); pássaros ilustrados voando no céu escuro",
  FAIXA, ["Emicida 2015", "Emicida Sobre Crianças Quadris Pesadelos época", "Emicida Angola viagem"])

T("yt_010", "Criolo", "dir",
  "O DISCO DA VIRADA", ["FOI LIBERADO", "DE GRAÇA"], 1, "contradição",
  "Em 2011 veio o disco que mudou tudo: Nó na Orelha, liberado de graça na internet.",
  "Criolo em 2011 (36 anos), do peito para cima",
  "sorriso largo e surpreso, olhar para a câmera",
  "atrás, à esquerda, a luz azulada de uma tela de computador antiga com uma barra de download genérica (sem texto, sem número, sem logo); ao fundo, a cidade de São Paulo à noite bem desfocada",
  FAIXA, ["Criolo 2011", "Criolo Nó na Orelha época", "Criolo VMB 2011"])

T("yt_011", "Gabriel o Pensador", "dir",
  "30 ANOS DEPOIS", ["QUAL MÚSICA", "DEU O PRÊMIO?"], 1, "pergunta aberta",
  "que música levou esse carioca, mais de trinta anos depois, ao Grammy Latino? [...] E a resposta da pergunta do começo: Cachimbo da Paz 2, premiada em 2024.",
  "Gabriel o Pensador em 2024 (50 anos), do peito para cima",
  "sorriso de orgulho, olhar para a câmera",
  "atrás, à esquerda, uma fita cassete antiga genérica flutuando com brilho (lembrança de 1992) e, do outro lado, um brilho dourado abstrato de premiação (sem troféu real); palco escuro",
  FAIXA, ["Gabriel o Pensador 2024", "Gabriel o Pensador Grammy Latino 2024", "Gabriel o Pensador show 2024"])

T("yt_012", "Baco Exu do Blues", "dir",
  "SÓ 2 GANHARAM", ["UM BAIANO", "E GAMBINO"], 0, "número",
  "o júri de música entrega dois grandes prêmios. Um vai para This Is America, de Childish Gambino. O outro, para um rapper de Salvador.",
  "Baco Exu do Blues em 2019 (cerca de 22 anos), do peito para cima",
  "olhar intenso e sério para a câmera, queixo levantado",
  "atrás, à esquerda, luz azul de blues e um saxofone genérico desfocado; brilho dourado abstrato no alto. Sem leão de Cannes, sem troféu e sem capa do Bluesman",
  FAIXA, ["Baco Exu do Blues 2019", "Baco Exu do Blues Bluesman época", "Baco Exu do Blues retrato"])

T("yt_013", "Tupac Shakur e The Notorious B.I.G.", "centro",
  "QUAL CHEGOU ANTES?", ["14 ANOS", "DE DIFERENÇA"], 0, "número",
  "Respondendo à pergunta do começo: Dear Mama entrou em 2010, e Ready to Die, o disco de Juicy, catorze anos depois.",
  "Tupac (1995, 24 anos) à esquerda e Biggie (1994, 22 anos) à direita, lado a lado no centro, do peito para cima, os dois rostos inteiros e do mesmo tamanho, olhando na mesma direção (para a câmera), SEM clima de rivalidade ou confronto",
  "expressões serenas e pensativas, respeitosas",
  "atrás, estantes altas de um arquivo de biblioteca com discos de vinil guardados (lombadas lisas, sem texto), luz quente de arquivo; nada de arma, polícia ou cena de violência",
  FAIXA, ["Tupac 1995 portrait", "Notorious B.I.G. 1994 portrait", "Biggie Smalls Ready to Die era photo"])

T("yt_014", "Kendrick Lamar", "dir",
  "SÓ CLÁSSICO E JAZZ", ["75 ANOS", "SEM RAP"], 1, "número",
  "Pela primeira vez em 75 anos, não é uma obra clássica nem de jazz. É um disco de rap.",
  "Kendrick Lamar em 2018 (30 anos), do peito para cima",
  "olhar sério e concentrado para a câmera",
  "atrás, à esquerda, uma sala de concerto clássica vazia desfocada (poltronas e um piano de cauda) iluminada de rosa e roxo, contrastando com ele. Sem medalha nem troféu real",
  FAIXA, ["Kendrick Lamar 2018", "Kendrick Lamar DAMN era", "Kendrick Lamar Pulitzer 2018"])

T("yt_015", "Eminem", "dir",
  "ELE NEM FOI", ["QUEM SUBIU", "NO LUGAR?"], 1, "pergunta aberta",
  "Eminem não acreditava que um rap pudesse ganhar e nem foi à cerimônia. Quem subiu ao palco para receber foi Luis Resto.",
  "Eminem em 2002 (30 anos), do peito para cima, cabelo curto loiro da época",
  "expressão de surpresa, sobrancelhas levantadas, olhar para a câmera",
  "atrás, à esquerda, um palco de premiação vazio e desfocado com um holofote sobre um microfone sem ninguém; cortina vermelha e brilho dourado abstrato (sem estatueta do Oscar)",
  FAIXA, ["Eminem 2002", "Eminem 8 Mile era photo", "Eminem 2003 portrait"])

T("yt_016", None, "esq",
  "UM GESTO SÓ", ["NA PAREDE", "E NO DISCO"], 1, "contradição",
  "Repara no detalhe: grafite vem do italiano para arranhar, e scratch é arranhar em inglês. Dois elementos do hip-hop, um na parede e outro no disco, carregam no nome o mesmo gesto.",
  "SEM PESSOA (só mãos adultas). Na metade esquerda: em cima, uma mão segurando uma lata de spray genérica (sem rótulo) soltando tinta rosa numa parede de tijolos; embaixo, outra mão sobre um disco de vinil girando num toca-discos genérico, com riscos de luz rosa saindo do disco",
  "—",
  "as duas ações ligadas por um mesmo risco de luz roxa em forma de arranhão; fundo escuro, spray e poeira de tinta no ar. Sem grafite de artista real, sem letras na parede",
  VOCE, ["toca-discos scratch mão close ilustração", "lata de spray grafite parede tijolo noite", "vinil toca-discos luz neon"])

T("yt_017", None, "dir",
  "FALTA UM", ["QUAL É", "O QUINTO?"], 1, "pergunta aberta",
  "Mas quem juntou esses elementos numa ideia só? E de onde veio o quinto, o conhecimento? [...] A ideia nasceu dentro da própria Zulu Nation.",
  "SEM PESSOA. Na metade direita, cinco pedestais de palco em semicírculo: quatro com objetos iluminados (um toca-discos genérico, um microfone, um tênis de b-boy sem marca, uma lata de spray sem rótulo) e o quinto, no meio, mais alto, com um brilho misterioso vazio, só luz",
  "—",
  "fundo de palco escuro com fumaça e feixes de luz de cima; o quinto pedestal é o ponto mais claro da imagem",
  VOCE, ["palco pedestais iluminados objetos ilustração", "toca-discos microfone spray tênis ilustração hip-hop", "feixe de luz palco vazio fumaça"])

# ---------------- PARTE 2: yt_018 a yt_034 ----------------
T("yt_018", None, "centro",
  "E VIROU ASSINATURA", ["UM FRACASSO", "DE VENDAS"], 0, "contradição",
  "Em 1980, a Roland lançou a bateria eletrônica TR-808. Foi um fracasso de vendas [...] Mas, vendida barato em lojas de usados, a 808 caiu nas mãos de produtores. [...] O grave longo da 808 virou assinatura de um som inteiro.",
  "SEM PESSOA. No centro, um pouco acima do meio, uma bateria eletrônica vintage dos anos 80 genérica (botões coloridos em fila, SEM marca, SEM nome, SEM números), vista de cima em ângulo",
  "—",
  "ondas de grave saindo dela em anéis de luz rosa e roxa; ao redor, bem desfocada, uma loja de usados com prateleiras e etiquetas sem texto. O terço de baixo fica escuro",
  VOCE, ["vintage drum machine 1980s illustration", "bateria eletrônica anos 80 botões coloridos", "loja de usados eletrônicos antigos"])

T("yt_019", "DJ Jazzy Jeff e The Fresh Prince (Will Smith)", "dir",
  "O 1º PRÊMIO DE RAP", ["PRA CADEIRAS", "VAZIAS"], 1, "contradição",
  "O primeiro Grammy de rap da história foi entregue para cadeiras vazias.",
  "DJ Jazzy Jeff (24 anos) e The Fresh Prince, Will Smith (20 anos), em 1989, lado a lado na metade direita, do peito para cima, os dois rostos inteiros",
  "expressão séria e firme, braços cruzados, olhando para a câmera (clima de protesto calmo, sem raiva)",
  "na metade esquerda, escura, uma plateia de cerimônia com fileiras de cadeiras vazias sob um holofote; roupas coloridas do fim dos anos 80 sem marca. Sem gramofone nem troféu real",
  VOCE, ["DJ Jazzy Jeff and The Fresh Prince 1989", "Will Smith Fresh Prince 1988", "DJ Jazzy Jeff 1989"])

T("yt_020", "Lin-Manuel Miranda", "esq",
  "CASA BRANCA, 2009", ["RIRAM DA", "IDEIA DELE"], 1, "contradição",
  "Casa Branca, 2009, num evento de poesia. Um compositor anuncia que vai apresentar um rap sobre um dos fundadores dos Estados Unidos. A plateia ri. Seis anos depois, essa ideia estava na Broadway.",
  "Lin-Manuel Miranda em 2009 (29 anos), do peito para cima, diante de um microfone",
  "sorriso confiante e um pouco tímido, olhar para a câmera",
  "atrás, à direita e desfocado, um salão formal com lustres e colunas claras genéricas (não a Casa Branca real) e, mais ao fundo, as luzes de um letreiro de teatro sem letras. Sem logo do musical",
  VOCE, ["Lin-Manuel Miranda 2009 White House poetry", "Lin-Manuel Miranda 2009", "Lin-Manuel Miranda young"])

T("yt_021", "MV Bill", "dir",
  "COM 3 COISAS", ["E UMA BOLA", "DE BASQUETE"], 1, "revelação parcial",
  "Um tambor, um microfone e uma bola de basquete. Com essas três coisas, dois grupos nascidos nas favelas do Rio criaram alguns dos projetos sociais mais conhecidos do Brasil.",
  "MV Bill por volta de 2002 (28 anos), do peito para cima, segurando uma bola de basquete lisa (sem marca) na altura do peito",
  "olhar firme e confiante para a câmera",
  "atrás, quadra de basquete de rua à noite, com tabela e aro iluminados, e um tambor de percussão desfocado à esquerda; favela iluminada ao fundo",
  QUEB, ["MV Bill 2002", "MV Bill CUFA basquete", "MV Bill retrato anos 2000"])

T("yt_022", None, "centro",
  "SEM JURADO", ["QUEM DECIDE", "É O GRITO"], 1, "contradição",
  "Dois MCs, uma batida e nenhum verso ensaiado. Quem decide quem ganhou é o grito da plateia.",
  "SEM PESSOA REAL. No centro, na parte de cima, dois MCs adultos fictícios frente a frente de perfil, cada um com um microfone, no meio de uma roda",
  "os dois concentrados, um rimando com gesto de mão, o outro ouvindo sério",
  "em volta, a plateia de jovens adultos de costas e de lado, braços levantados gritando; cenário de viaduto à noite com luzes de rua; o terço de baixo escuro (cabeças da plateia em silhueta)",
  QUEB, ["batalha de rima roda plateia noite", "batalha de MCs viaduto", "rap battle crowd illustration"])

T("yt_023", "Sérgio Vaz", "esq",
  "QUARTA À NOITE", ["POR QUE", "NINGUÉM FALA?"], 1, "pergunta aberta",
  "Imagine um bar de periferia lotado numa quarta-feira à noite. De repente, ninguém fala. Não é briga, nem jogo na TV. É alguém lendo um poema no microfone.",
  "Sérgio Vaz nos anos 2000 (por volta de 40 anos), do peito para cima, diante de um microfone",
  "olhar intenso, lendo com emoção, boca entreaberta no meio de um verso",
  "atrás, à direita e desfocado, um bar de periferia lotado com gente adulta em silêncio, olhando para ele; lâmpadas penduradas, mesas de plástico, um caderno aberto na mão dele (sem texto legível). Sem marca de cerveja",
  QUEB, ["Sérgio Vaz Cooperifa", "Sérgio Vaz poeta sarau", "Sarau da Cooperifa Zé Batidão"])

T("yt_024", "Emicida e Evandro Fióti", "centro",
  "FEITO EM CASA", ["DE R$ 2", "À PASSARELA"], 1, "contraste",
  "Os CDs eram gravados em casa e vendidos de mão em mão, a um preço simbólico de cerca de dois reais nos shows [...] Em 2016, veio a estreia da marca LAB na São Paulo Fashion Week.",
  "Emicida (2016, 31 anos) e o irmão Evandro Fióti (2016, adulto), lado a lado no centro, do peito para cima, os dois rostos inteiros",
  "os dois sorrindo com orgulho, olhando para a câmera",
  "atrás, uma passarela de desfile iluminada que some no fundo, com modelos adultos desfocados; em primeiro plano, embaixo, um CD gravado em casa numa capinha lisa. Roupas sem marca nem logo",
  QUEB, ["Emicida Evandro Fióti 2016", "Evandro Fióti", "LAB São Paulo Fashion Week 2016 Emicida"])

T("yt_025", "Brô MC's", "centro",
  "O 1º DO PAÍS?", ["UM ESTÚDIO", "NA ALDEIA"], 1, "contraste",
  "Com apoio do Instituto Alok, o grupo construiu o que, segundo os próprios integrantes, é o primeiro estúdio de música numa reserva indígena do país.",
  "Os integrantes adultos do Brô MC's (Guarani Kaiowá), por volta de 2025, no centro, do peito para cima, rostos inteiros; roupas e adereços fiéis à referência, sem estereótipo",
  "olhar orgulhoso e sereno para a câmera",
  "atrás, um pequeno estúdio de madeira com a janela acesa, um microfone de estúdio e fones, no meio da paisagem da aldeia ao entardecer, com vegetação e céu roxo",
  QUEB, ["Brô MC's 2025", "Brô MC's Retomada Alok", "Brô MC's Rock in Rio 2022"])

T("yt_026", "Chance the Rapper", "centro",
  "PRA ESCOLA PÚBLICA", ["US$ 1 MILHÃO", "DO BOLSO"], 0, "número",
  "Em 6 de março de 2017, numa escola do bairro de Auburn Gresham, Chance anunciou a doação de um milhão de dólares do próprio bolso.",
  "Chance the Rapper em 2017 (23 anos), do peito para cima, boné liso sem logo",
  "sorriso largo e generoso, olhar para a câmera",
  "atrás, o corredor de uma escola pública com armários e janelas, luz de fim de tarde, bem desfocado; no alto, um brilho dourado abstrato. Sem cheque gigante com números",
  QUEB, ["Chance the Rapper 2017", "Chance the Rapper Chicago schools 2017", "Chance the Rapper Coloring Book era"])

T("yt_027", "Olajide Williams e Doug E. Fresh", "dir",
  "7 QUARTEIRÕES A PÉ", ["UM MÉDICO", "E UM BEATBOX"], 1, "contraste",
  "Nova York, 2005. Todo fim de tarde, um neurologista termina o plantão num hospital do Harlem e anda sete quarteirões até o estúdio de uma lenda do hip-hop.",
  "Na metade direita, lado a lado, do peito para cima: o neurologista Olajide Williams (2005, 36 anos) de jaleco branco com estetoscópio, e Doug E. Fresh (2005, 38 anos) com um microfone perto da boca; os dois rostos inteiros",
  "os dois sorrindo, parceria alegre, olhando para a câmera",
  "na metade esquerda, escura, um estúdio de gravação desfocado com painéis e luzes de equipamento; fachada de hospital genérica à noite bem ao fundo",
  QUEB, ["Olajide Williams neurologist", "Doug E. Fresh 2005", "Hip Hop Public Health Doug E. Fresh Olajide Williams"])

T("yt_028", "Kool Herc (Clive Campbell)", "centro",
  "A ENTRADA CUSTAVA", ["SÓ 50", "CENTAVOS"], 1, "número",
  "A entrada custava 25 centavos para as meninas e 50 centavos para os meninos.",
  "Kool Herc em 1973 (18 anos), no centro, do peito para cima, alto e forte, atrás de dois toca-discos genéricos",
  "sorriso confiante, olhar para a câmera, mão sobre um disco",
  "atrás, a sala de recreação de um prédio residencial dos anos 70 com paredões de caixas de som e jovens adultos dançando desfocados; um cartão de convite escrito à mão (rabiscos ilegíveis) e algumas moedas brilhando na mesa",
  BRONX, ["Kool Herc 1970s", "DJ Kool Herc young photo", "1520 Sedgwick Avenue party 1973"])

T("yt_029", "Sylvia Robinson", "esq",
  "ELA MONTOU O GRUPO", ["TESTE NUMA", "PIZZARIA"], 1, "revelação parcial",
  "Segundo a enciclopédia Britannica e o site History, os testes aconteceram numa pizzaria de Englewood, onde trabalhava Henry Jackson, que viraria Big Bank Hank. [...] Sylvia escolheu os três e batizou o grupo de Sugarhill Gang.",
  "Sylvia Robinson em 1979 (cerca de 43 anos), do peito para cima, elegante, no estilo do fim dos anos 70",
  "olhar decidido e confiante de produtora, leve sorriso",
  "atrás, à direita e desfocado, o balcão de uma pizzaria de bairro dos anos 70 com luz quente e um forno aceso; fones de estúdio pendurados no pescoço dela. Sem letreiro nem marca",
  BRONX, ["Sylvia Robinson 1979", "Sylvia Robinson Sugar Hill Records", "Sylvia Robinson 1970s portrait"])

T("yt_030", "Grandmaster Flash", "dir",
  "DO BRONX A ESTOCOLMO", ["DAS MÃOS", "DO REI"], 1, "contraste",
  "Esse garoto do Bronx transformou o toca-discos num instrumento musical e, décadas depois, recebeu um prêmio das mãos do rei da Suécia.",
  "Grandmaster Flash em 2019 (61 anos), do peito para cima, de terno de gala",
  "sorriso orgulhoso, olhar para a câmera",
  "na frente dele, embaixo, um toca-discos genérico com as mãos dele no disco; atrás, salão de gala com lustres e luz dourada, misturado com brilho rosa e roxo. Sem coroa, sem rei desenhado e sem medalha real",
  BRONX, ["Grandmaster Flash Polar Prize 2019", "Grandmaster Flash 2019", "Grandmaster Flash portrait"])

T("yt_031", "Run-DMC (Run, DMC e Jam Master Jay)", "centro",
  "VALEU US$ 1 MILHÃO", ["OS TÊNIS", "PRO ALTO"], 1, "número",
  "Em 19 de julho de 1986, num show no Madison Square Garden, o trio pediu que o público levantasse os tênis [...] Pouco depois, a marca fechou com o Run-DMC um contrato de um milhão de dólares.",
  "Os três do Run-DMC em 1986 (21 e 22 anos), no centro, do peito para cima, rostos inteiros, chapéus e correntes da época",
  "energia de show, Run e DMC com o braço levantado, Jam Master Jay sério atrás",
  "atrás, arena lotada à noite com milhares de braços levantando tênis (tênis brancos LISOS, SEM listras e SEM logo); feixes de luz de palco",
  BRONX, ["Run-DMC 1986", "Run-DMC Raising Hell era", "Run-DMC Madison Square Garden 1986"])

T("yt_032", "Ami (b-girl japonesa)", "esq",
  "A 1ª CAMPEÃ", ["E FORA", "EM 2028?"], 1, "risco",
  "Só que o breaking não está no programa de Los Angeles 2028. Por enquanto, Ami e Phil Wizard seguem como os únicos campeões olímpicos da história da modalidade.",
  "A b-girl Ami em 2024 (25 anos), do peito para cima",
  "olhar determinado e sério para a câmera, cabelo preso, gota de suor",
  "atrás, à direita e desfocado, uma arena de breaking ao ar livre à noite com holofotes; em primeiro plano, um pedaço de papelão gasto no chão. Sem aros olímpicos, sem medalha real e sem bandeira",
  BRONX, ["b-girl Ami Paris 2024", "Ami Yuasa breaking", "Ami breaking Olympics 2024"])

T("yt_033", "Fab 5 Freddy", "esq",
  "COMO SE APRENDIA", ["APERTA PAUSE", "E VOLTA"], 0, "revelação parcial",
  "Antes da internet, aprender um passo de breaking era assim: alugar uma fita, apertar o pause, voltar, assistir de novo.",
  "Fab 5 Freddy em 1988 (29 anos), do peito para cima, boné liso e roupa da época sem marca",
  "olhar animado e curioso para a câmera",
  "atrás, à direita, uma TV de tubo genérica mostrando um dançarino de breaking em silhueta congelado, com uma listra de pause na tela (sem símbolos de texto) e um videocassete genérico embaixo; fitas empilhadas sem etiqueta",
  BRONX, ["Fab 5 Freddy 1988", "Fab 5 Freddy Yo MTV Raps", "Fab 5 Freddy Wild Style 1983"])

T("yt_034", "Snoop Dogg", "esq",
  "NO MEIO DO ESTÁDIO", ["UM BAIRRO", "NO GRAMADO"], 1, "contraste",
  "No meio do campo, um quarteirão inteiro de casas brancas. [...] Era uma forma de levar o bairro para dentro do estádio.",
  "Snoop Dogg em 2022 (50 anos), do peito para cima, com as tranças",
  "sorriso tranquilo e confiante, olhar para a câmera",
  "atrás, à direita, um gramado de estádio à noite com um quarteirão de casinhas brancas no meio, iluminado por refletores, e uma mesa de som gigante em cima de uma das casas; arquibancada lotada desfocada. Sem logo de liga ou de time",
  BRONX, ["Snoop Dogg 2022", "Snoop Dogg halftime 2022", "Super Bowl LVI halftime stage houses"])

# ---------------- PARTE 3: yt_035 a yt_042, especiais e Rauls ----------------
T("yt_035", "Sharylaine", "centro",
  "SEM LETRA PRA ELA", ["REESCREVIA", "NO FEMININO"], 1, "revelação parcial",
  "Para cantar os raps que ouvia nas fitas, uma garota da zona leste de São Paulo trocava as palavras do masculino para o feminino. Era 1986, e quase não existiam letras escritas para a voz de uma mulher.",
  "Sharylaine hoje (veterana com quarenta anos de hip-hop, aparência atual fiel à referência), no centro, do peito para cima",
  "olhar forte e orgulhoso para a câmera, sorriso de quem abriu caminho",
  "atrás, fitas cassete antigas flutuando com a fita solta formando espirais de luz rosa, e um caderno aberto com rabiscos ilegíveis; palco escuro",
  MULH, ["Sharylaine rapper", "Sharylaine Rap Girls", "Sharylaine hip-hop 2025"])

T("yt_036", "Salt-N-Pepa (Cheryl James e Sandra Denton)", "centro",
  "ANTES DO SUCESSO", ["ELAS ERAM DA", "ENFERMAGEM"], 1, "revelação parcial",
  "Em Queens, Cheryl James e Sandra Denton estudavam enfermagem numa faculdade comunitária e trabalhavam juntas numa loja da Sears.",
  "Salt (Cheryl James) e Pepa (Sandra Denton) em 1987 (23 e 21 anos), lado a lado no centro, do peito para cima, rostos inteiros; NÃO incluir a DJ Spinderella (entrou no grupo aos 16 anos)",
  "sorrisos largos e confiantes, olhando para a câmera",
  "as duas com as jaquetas coloridas do fim dos anos 80 (sem marca); atrás, palco escuro com brilho rosa e roxo e, desfocado no fundo, um estetoscópio e um livro de enfermagem em cima de uma mesa",
  MULH, ["Salt-N-Pepa 1987", "Salt-N-Pepa Push It era", "Salt-N-Pepa Cheryl James Sandra Denton 1988"])

T("yt_037", "Missy Elliott", "dir",
  "UMA FAIXA DE 1997", ["ENVIADA", "PRO ESPAÇO"], 1, "revelação parcial",
  "Doze de julho de 2024. Uma antena da NASA transmite uma música em direção a Vênus. É The Rain, de Missy Elliott, a primeira música de hip-hop enviada ao espaço pela rede de antenas da agência.",
  "Missy Elliott em 2024 (53 anos), do peito para cima",
  "sorriso largo e maravilhado, olhar para o alto",
  "atrás, à esquerda, uma grande antena parabólica genérica à noite lançando um feixe de luz rosa para um planeta brilhante no céu estrelado. Sem logo de agência espacial",
  MULH, ["Missy Elliott 2024", "Missy Elliott Out of This World tour 2024", "Missy Elliott portrait 2023"])

T("yt_038", "Cardi B e Doechii", "centro",
  "QUEM ENTREGOU?", ["A ÚLTIMA", "CAMPEÃ"], 1, "revelação parcial",
  "Quem entrega o prêmio de melhor álbum de rap é Cardi B, a última mulher a ter vencido. E quem sobe para buscar é outra mulher: Doechii.",
  "Cardi B (2025, 32 anos) e Doechii (2025, 26 anos) lado a lado no centro, do peito para cima, rostos inteiros, roupa de gala",
  "as duas emocionadas e felizes, Doechii com lágrima de alegria, Cardi B sorrindo para ela",
  "atrás, palco de premiação com luz dourada abstrata e brilho rosa e roxo; as mãos das duas se encontrando embaixo, sem troféu (nada de gramofone)",
  MULH, ["Cardi B Doechii Grammy 2025", "Doechii Grammy 2025", "Cardi B 2025 Grammy"])

T("yt_039", "Tasha & Tracie", "centro",
  "SÃO PAULO, 2023", ["QUEM ABRIU", "O FESTIVAL?"], 1, "pergunta aberta",
  "Em 2023, fizeram o primeiro show da história do festival The Town, em São Paulo.",
  "As gêmeas Tasha e Tracie Okereke em 2023 (adultas), lado a lado no centro, do peito para cima, rostos inteiros, visual de moda marcante fiel à referência",
  "olhares confiantes e fortes para a câmera",
  "atrás, um palco gigante de festival ainda vazio ao entardecer com as primeiras luzes acendendo e a plateia chegando, desfocada. Sem logo do festival",
  MULH, ["Tasha e Tracie The Town 2023", "Tasha & Tracie 2023", "Tasha e Tracie Okereke"])

T("yt_040", "Dr. Dre", "esq",
  "SÓ NO JOGO", ["6 INÉDITAS", "DO DR. DRE"], 0, "número",
  "Seis músicas inéditas do Dr. Dre estreiam num lugar onde ninguém procurava: dentro de um videogame. [...] No lançamento, só dava para ouvir jogando.",
  "Dr. Dre em 2021 (56 anos), do peito para cima",
  "olhar sério e confiante, leve sorriso de canto",
  "atrás, à direita, a tela de um celular flutuando com uma onda sonora rosa (sem texto, sem ícones de app) e, ao fundo, uma cidade de palmeiras à noite vista de dentro de um carro, com o rádio do painel aceso. Nada de personagem, logo ou tela de jogo real",
  GTA, ["Dr. Dre 2021", "Dr. Dre portrait 2021", "Dr. Dre 2022 Super Bowl"])

T("yt_041", "DJ Premier", "dir",
  "QUE LENDA É ESSA?", ["UMA RÁDIO", "NAS MÃOS DELE"], 1, "revelação parcial",
  "A outra rádio era só de clássicos do rap dos anos oitenta e noventa: a The Classics 104.1. E quem comandava era a resposta da nossa pergunta: o DJ Premier, produtor do Gang Starr.",
  "DJ Premier em 2008 (42 anos), do peito para cima, fones de DJ no pescoço",
  "olhar concentrado e orgulhoso para a câmera",
  "atrás, à esquerda, um estúdio de rádio à noite com microfone de locutor e luz de NO AR acesa (só a luz, sem letras); pela janela, prédios de uma cidade parecida com Nova York desfocados. Sem logo de jogo ou de rádio",
  GTA, ["DJ Premier 2008", "DJ Premier portrait", "DJ Premier studio"])

T("yt_042", "Danny Brown", "dir",
  "DIRETO DE DETROIT", ["6 ANOS", "MAIS TARDE"], 0, "número",
  "em 12 de dezembro de 2019, seis anos depois do lançamento, chegou a iFruit Radio [...] O apresentador é o rapper Danny Brown, de Detroit.",
  "Danny Brown em 2019 (38 anos), do peito para cima",
  "sorriso largo e divertido, olhar para a câmera",
  "atrás, à esquerda, um estúdio de rádio com microfone e luz de NO AR acesa (sem letras) e, pela janela, uma cidade litorânea com palmeiras ao pôr do sol. Sem logo de jogo, de rádio ou de celular",
  GTA, ["Danny Brown 2019", "Danny Brown uknowhatimsayin era", "Danny Brown portrait"])

T("esp_01", None, "esq",
  "O 1º RAP GRAVADO?", ["UM APRESENTADOR", "DE TV"], 0, "contradição",
  "Primeira estação: 1980. O apresentador Miéle grava o Melô do Tagarela, uma versão em português de Rapper's Delight. Muita gente considera essa a primeira gravação de rap no Brasil.",
  "SEM PESSOA. Na metade esquerda, uma linha de metrô estilizada em neon amarelo que sai do fundo e vem para a frente, com 12 bolinhas de estação acesas; a primeira estação, mais perto, brilha mais e tem em cima uma TV de tubo antiga genérica acesa (lembrança do apresentador de TV de 1980), com a tela só de luz",
  "—",
  "a linha passa por cima de uma plataforma de metrô escura; ao longo dela, pequenos ícones ilustrados (toca-discos, microfone, spray, livro) sem texto; nenhuma placa, nome ou número",
  LINHA, ["mapa de metrô neon ilustração", "linha de metrô estilizada estações luz", "plataforma de metrô noite ilustração"])

T("esp_02", None, "dir",
  "O MAIS FAMOSO", ["NÃO ERA", "PRA DJ"], 1, "contradição",
  "O toca-discos mais famoso do hip-hop não foi feito para DJs.",
  "SEM PESSOA. Na metade direita, um toca-discos prateado clássico genérico (SEM marca, SEM nome, SEM números) em close, com um vinil girando",
  "—",
  "o toca-discos em cima de um móvel de sala antigo de madeira, com um abajur e um sofá dos anos 70 desfocados (aparelho de ouvir em casa), e um carimbo vermelho abstrato sem letras no canto de cima à direita",
  MITO, ["vintage silver turntable illustration", "toca-discos anos 70 sala de estar", "vinil girando close ilustração"])

T("esp_03", "Matuê", "centro",
  "RECORDE NO BRASIL", ["+16 MILHÕES", "NUM DIA"], 0, "número",
  "Setembro de 2024. Matuê lança 333 de forma independente, pelo selo 30PRAUM. São mais de dezesseis milhões de reproduções no primeiro dia, a maior estreia do streaming no Brasil.",
  "Matuê em 2024 (30 anos), no centro, do peito para cima",
  "olhar intenso e confiante para a câmera, mão aberta perto do peito",
  "atrás, palco de arena à noite com muitos feixes de luz e uma onda de telas de celular acesas na plateia (sem interface), brilho rosa e roxo. Sem capa do 333 e sem logo",
  LINHA, ["Matuê 2024", "Matuê 333 Rock in Rio 2024", "Matuê show 2024"])

T("esp_04", "Chico Science", "esq",
  "ANTES DO MANGUEBEAT", ["ELE ERA", "DANÇARINO"], 1, "contraste",
  "Antes de criar o manguebeat, Chico Science dançava break. [...] Primeira anotação: 1984. No bairro de Rio Doce, em Olinda, surge a turma de dança Legião Hip Hop. Entre os dançarinos estavam Chico Science e Jorge du Peixe.",
  "Chico Science por volta de 1994 (28 anos), do peito para cima, chapéu de palha e óculos escuros levantados na testa (rosto e olhos visíveis), como nas fotos da época",
  "sorriso largo e cheio de energia, olhar para a câmera",
  "atrás, à direita, em silhueta roxa, um dançarino adulto fazendo um passo de break no chão; ao fundo, mangue ao entardecer com caranguejos ilustrados discretos",
  CADERNO, ["Chico Science 1994", "Chico Science Nação Zumbi Da Lama ao Caos época", "Chico Science retrato"])

T("esp_05", None, "dir",
  "PINTADO A CONVITE", ["CASTELO DE", "800 ANOS"], 1, "contradição",
  "Brasileiros grafitaram um castelo de oitocentos anos na Escócia, a convite do dono.",
  "SEM PESSOA. Na metade direita, um castelo de pedra escocês antigo com uma torre, com a fachada e a torre cobertas de grafite colorido ABSTRATO e genérico (formas e cores; NÃO copiar o mural real de Kelburn nem o estilo de nenhum artista)",
  "—",
  "céu escuro de fim de tarde, colinas verdes e névoa; latas de spray sem rótulo no gramado em primeiro plano",
  MITO, ["Scottish castle tower illustration", "castelo escocês pedra torre colinas", "castle colorful abstract graffiti illustration"])

T("esp_06", "BK'", "esq",
  "10 ANOS DE UM DISCO", ["1º SOLO", "NUM ESTÁDIO"], 1, "número",
  "E setembro de 2026. Para comemorar dez anos de Castelos e Ruínas, BK' faz em São Paulo o primeiro show solo de um rapper brasileiro num estádio.",
  "BK' em 2026 (cerca de 37 anos), do peito para cima",
  "olhar emocionado e orgulhoso para a câmera, braço levantado",
  "atrás, à direita, um estádio lotado à noite visto do palco, com milhares de luzes de celular e feixes de palco. Sem escudo, nome de estádio ou capa de disco",
  LINHA, ["BK' rapper 2026", "BK' show estádio 2026", "BK' Castelos e Ruínas 10 anos"])

T("esp_07", None, "centro",
  "NA NOITE DO PRÊMIO", ["QUEM FOI", "HOMENAGEADO?"], 1, "pergunta aberta",
  "Título do vídeo (post S&C 15899): \"O rap em 2026: o tributo aos Racionais no Grammy Latino, a batalha no viaduto e o streaming\".",
  "SEM PESSOA. No centro, na parte de cima, quatro microfones antigos em pedestais, lado a lado, num palco de premiação, cada um sob um holofote (clima de homenagem), sem ninguém",
  "—",
  "brilho dourado abstrato de premiação atrás (sem troféu real), confete dourado no ar, um caderno de anotações aberto desfocado em primeiro plano; o terço de baixo escuro",
  CADERNO, ["four vintage microphones stage spotlight illustration", "palco premiação holofote microfones", "microfone antigo pedestal luz dourada"])

T("rauls_longo", "Samuel Naor (protagonista de Rauls)", "esq",
  "ELE DESCONFIOU", ["DE TABOÃO", "AO TOP 1"], 1, "contraste",
  "Samuel Naor, de Taboão da Serra, recebeu o convite para ser protagonista de Rauls, da Netflix, e achou que era golpe. Virou o Biel, protagonista da série de língua não inglesa mais vista do mundo na semana de 7 a 13/12/2026.",
  "Samuel Naor DE COSTAS (idade não confirmada: não mostrar o rosto), na metade esquerda, do ombro para cima, olhando o celular",
  "surpresa no corpo (ombros levantados, mão na nuca)",
  "a tela do celular dele brilha forte (sem texto, sem logo, sem ícones) e acende o contorno do cabelo e da orelha, sem mostrar o rosto; à frente, a rua de um bairro da Grande São Paulo à noite, com casas de bloco e luz de poste. Nada de dinheiro, cartão ou caixa eletrônico",
  None, ["Samuel Naor Rauls", "Samuel Naor ator Taboão da Serra", "Rauls Netflix elenco Samuel Naor"])
