# Lote 7: três quadros novos (Trap ou Rap?, Nova Escola, Era a Era), 6 Shorts cada
Q={
 'rapvoz_trap':('Trap ou Rap?','TRAP OU RAP?','ciano-neon #00C2FF','rosa-neon #FF2E88','estúdio caseiro à noite, ondas de grave, luz de monitor e neon; o trap explicado por dentro: batida, flow, produção'),
 'rapvoz_nova':('Nova Escola','NOVA ESCOLA','coral #FF5A4E','azul-céu #4CC9F0','cena atual: celular, streaming, palco de festival, quebrada de hoje; energia de agora, nada de nostalgia'),
 'rapvoz_era':('Era a Era','ERA A ERA','cobre #D2691E','azul-petróleo #1B6E7F','linha do tempo: fita cassete, VHS, CD, pen drive e celular; cada vídeo é uma década do rap brasileiro'),
}
D=[]
def V(q,vid,tema,abertura,imgs): D.append((q,vid,tema,abertura,imgs))
P='PESSOA';C='CENA';R='RECORTE'
# ---------- TRAP OU RAP? (sem pessoas reais: é um quadro de conceitos)
V('rapvoz_trap','rv_trap_001','Por que o estilo se chama trap (Atlanta, anos 2000)',
 'Porta de uma casa simples de periferia americana à noite, luz fria saindo pela fresta, grave visível como ondas no ar, sem pessoas.',
 [('c01_casa',C,'Rua residencial do sul dos EUA à noite, casas baixas de madeira, postes com luz alaranjada, sem pessoas e sem placas.'),
  ('c02_mapa',R,'Mapa estilizado do sul dos Estados Unidos com um alfinete vermelho, sem nomes legíveis.'),
  ('c03_cena',C,'Pequeno estúdio caseiro improvisado num quarto: teclado MIDI, caixas de som e um notebook com tela só de ondas, luz ciano.'),
  ('c04_cd',R,'CD prateado sem rótulo saindo de uma capinha transparente.'),
  ('c05_cena',C,'Plateia de show de trap vista de trás, braços para cima, fumaça e luz rosa e ciano, sem rostos nítidos.')])
V('rapvoz_trap','rv_trap_002','O chimbal acelerado: a marca registrada da batida de trap',
 'Prato de chimbal de bateria em close extremo, vibrando, com rastros de luz ciano e rosa mostrando o movimento rápido.',
 [('c01_chimbal',R,'Chimbal de bateria (dois pratos no pedestal), sem marca.'),
  ('c02_cena',C,'Tela de programa de música com uma grade de quadradinhos iluminados (sem letras nem números), vista de perto, luz ciano.'),
  ('c03_pads',R,'Controlador de batidas com 16 pads quadrados acesos em rosa e ciano, sem marca e sem letras.'),
  ('c04_cena',C,'Mão de um produtor sobre os pads de um controlador, luz de monitor no rosto fora de quadro, só mão e equipamento.'),
  ('c05_ondas',R,'Forma de onda de áudio desenhada em neon, como figurinha.')])
V('rapvoz_trap','rv_trap_003','O flow em três: o jeito de rimar em tercinas que dominou o trap',
 'Três microfones de mão enfileirados em diagonal, iluminados por três feixes de luz (ciano, rosa e branco), fundo escuro.',
 [('c01_mic',R,'Microfone de mão moderno preto com fio enrolado.'),
  ('c02_cena',C,'Cabine de gravação vocal com espuma acústica, microfone condensador com tela anti-pop, luz rosa, sem pessoas.'),
  ('c03_metronomo',R,'Metrônomo de pêndulo clássico, madeira escura.'),
  ('c04_cena',C,'Fones de estúdio pendurados no pedestal do microfone, partitura em branco sobre a mesa, luz ciano.'),
  ('c05_tres',R,'Três círculos de neon sobrepostos (ciano, rosa, branco), como figurinha.')])
V('rapvoz_trap','rv_trap_004','Ad-libs: as vozes de fundo que viraram assinatura no trap',
 'Microfone condensador com ondas sonoras saindo em balões de quadrinho vazios (sem letras), luz rosa e ciano.',
 [('c01_balao',R,'Balão de fala de quadrinho vazio, sem letras, bordas grossas.'),
  ('c02_cena',C,'Mesa de som de estúdio com faders e um monitor com várias trilhas de áudio coloridas (sem letras).'),
  ('c03_fone',R,'Fone de ouvido grande de estúdio, sem marca.'),
  ('c04_cena',C,'Palco pequeno de casa de shows com dois microfones no pedestal, luz de fundo rosa, sem pessoas.'),
  ('c05_eco',R,'Ondas sonoras em arcos concêntricos em neon, como figurinha.')])
V('rapvoz_trap','rv_trap_005','A tag do produtor: a assinatura de som no começo da música',
 'Carimbo antigo de madeira pressionando um papel e soltando ondas sonoras em vez de tinta, luz ciano e rosa.',
 [('c01_carimbo',R,'Carimbo de madeira com a base lisa, sem letras.'),
  ('c02_cena',C,'Quarto-estúdio de produtor com notebook, controlador e luz de LED na parede, sem pessoas.'),
  ('c03_assinatura',R,'Rabisco de assinatura abstrato em neon, sem letras legíveis.'),
  ('c04_cena',C,'Fila de fones e cabos pendurados num gancho de estúdio, luz roxa e ciano.'),
  ('c05_pendrive',R,'Pen drive genérico sem marca.')])
V('rapvoz_trap','rv_trap_006','O produtor que levou o piano da igreja para o trap',
 'Piano vertical antigo de igreja num quarto escuro, teclas iluminadas em ciano, com cabos ligando o piano a um notebook.',
 [('c01_zaytoven',P,'Produtor musical americano de uns 40 anos, óculos, boné, sentado a um teclado, expressão concentrada. Referência: Zaytoven por volta de 2018.'),
  ('c02_cena',C,'Interior de igreja pequena de bairro com bancos de madeira e um piano ao lado do altar, luz quente, sem pessoas.'),
  ('c03_teclado',R,'Teclado eletrônico de 61 teclas, sem marca.'),
  ('c04_cena',C,'Estúdio caseiro com teclado, caixas de som e luz ciano e rosa, sem pessoas.'),
  ('c05_notas',R,'Notas musicais soltas em neon, sem pauta com letras.')])
# ---------- NOVA ESCOLA (artistas atuais, desenhados)
V('rapvoz_nova','rv_nova_001','Fabio Brazza',
 'Caderno aberto sobre a mesa com um microfone ao lado, luz coral vindo de uma janela, rimas ilegíveis rabiscadas.',
 [('c01_brazza',P,'Rapper paulistano de uns 35 anos, barba, sorriso tranquilo, segurando um livro e um microfone. Referência: Fabio Brazza por volta de 2023.'),
  ('c02_cena',C,'Biblioteca de bairro com estantes cheias de livros sem títulos legíveis e uma mesa de leitura, luz quente.'),
  ('c03_livro',R,'Livro antigo aberto, páginas com texto ilegível.'),
  ('c04_cena',C,'Palco de teatro pequeno com um banquinho e um microfone no pedestal, luz coral.'),
  ('c05_caneta',R,'Caneta-tinteiro clássica, sem marca.')])
V('rapvoz_nova','rv_nova_002','Kayblack',
 'Topo de prédio de conjunto habitacional em São Paulo ao anoitecer, antena e caixa-d\'água, luz coral e azul no céu.',
 [('c01_kayblack',P,'Rapper paulistano de uns 25 anos, boné, corrente fina, olhar firme. Referência: Kayblack por volta de 2023.'),
  ('c02_cena',C,'Rua de bairro da zona leste de São Paulo à noite, prédios e postes, sem placas.'),
  ('c03_celular',R,'Celular com a tela mostrando só barras de áudio coloridas, sem ícones.'),
  ('c04_cena',C,'Festival ao ar livre visto do fundo, mar de gente com braços para cima, luzes coral e azul, sem rostos nítidos.'),
  ('c05_corrente',R,'Corrente fina dourada com pingente liso, sem logo.')])
V('rapvoz_nova','rv_nova_003','L7nnon',
 'Calçada carioca de pedras portuguesas em ondas, com um microfone caído iluminado por luz azul do anoitecer.',
 [('c01_l7nnon',P,'Rapper carioca de uns 30 anos, barba curta, boné, sorriso de canto. Referência: L7nnon por volta de 2023.'),
  ('c02_cena',C,'Vista de um morro do Rio com casas coloridas ao entardecer e o mar ao fundo, sem placas.'),
  ('c03_bola',R,'Bola de futebol de rua gasta.'),
  ('c04_cena',C,'Estúdio de gravação moderno com sofá, mesa de som e luz azul, sem pessoas.'),
  ('c05_bone',R,'Boné de aba curva, sem logo.')])
V('rapvoz_nova','rv_nova_004','Hungria Hip Hop',
 'Avenida larga de Brasília ao entardecer com o céu enorme em coral e azul, linhas modernas de concreto, sem placas.',
 [('c01_hungria',P,'Rapper brasiliense de uns 35 anos, cabelo curto, barba feita, camiseta, sorriso largo. Referência: Hungria Hip Hop por volta de 2022.'),
  ('c02_cena',C,'Rua de cidade-satélite do Distrito Federal com casas baixas e muros coloridos, de dia, sem pessoas e sem placas.'),
  ('c03_carro',R,'Carro popular antigo genérico, sem marca, como figurinha.'),
  ('c04_cena',C,'Estádio lotado à noite visto do fundo, luzes coral e azul, sem rostos nítidos.'),
  ('c05_disco',R,'Disco de ouro abstrato numa moldura lisa, sem letras.')])
V('rapvoz_nova','rv_nova_005','Yago Oproprio',
 'Esquina de rua da zona sul de São Paulo à noite com um orelhão antigo iluminado em coral, sem placas.',
 [('c01_yago',P,'Rapper paulistano de uns 25 anos, cabelo crespo curto, camisa social aberta, olhar sereno. Referência: Yago Oproprio por volta de 2024.'),
  ('c02_cena',C,'Bar de bairro simples com mesas de plástico na calçada à noite, luz quente, sem pessoas e sem letreiros.'),
  ('c03_vinil',R,'Disco de vinil com selo liso.'),
  ('c04_cena',C,'Sala de show pequena com plateia de costas, luz coral, sem rostos nítidos.'),
  ('c05_radio',R,'Rádio portátil antigo genérico, sem marca.')])
V('rapvoz_nova','rv_nova_006','Froid',
 'Superquadra de Brasília à noite com prédios sobre pilotis e luz azul, uma escada de concreto em primeiro plano, sem placas.',
 [('c01_froid',P,'Rapper brasiliense de uns 30 anos, cabelo raspado, barba, olhar pensativo. Referência: Froid por volta de 2023.'),
  ('c02_cena',C,'Quarto com caderno, notebook e microfone sobre a escrivaninha, luz de abajur coral.'),
  ('c03_caderno',R,'Caderno espiral aberto com rabiscos ilegíveis.'),
  ('c04_cena',C,'Palco de festival visto de lado com refletores azuis e coral, sem pessoas.'),
  ('c05_fones',R,'Fones de ouvido sem fio genéricos, sem marca.')])
# ---------- ERA A ERA (uma década por vídeo)
V('rapvoz_era','rv_era_001','Anos 90: o grupo DMN',
 'Pilha de fitas cassete com etiquetas em branco sobre um toca-fitas duplo, luz cobre, fundo de São Paulo noturno desfocado.',
 [('c01_dmn',R,'Toca-fitas duplo dos anos 90, sem marca.'),
  ('c02_cena',C,'Rua de bairro da zona norte de São Paulo nos anos 90, muros pichados sem letras legíveis, postes, sem pessoas.'),
  ('c03_fita',R,'Fita cassete com etiqueta em branco.'),
  ('c04_cena',C,'Salão de baile dos anos 90 com caixas de som empilhadas e globo de luz, vazio.'),
  ('c05_walkman',R,'Toca-fitas portátil com fone de espuma, sem marca.')])
V('rapvoz_era','rv_era_002','Anos 2000: o grupo Pentágono',
 'CD prateado girando sobre um aparelho de som dos anos 2000, luz cobre e azul-petróleo, fundo escuro.',
 [('c01_cd',R,'CD prateado sem rótulo.'),
  ('c02_cena',C,'Lan house dos anos 2000 com computadores de tubo e cadeiras, vazia, luz azulada.'),
  ('c03_mp3',R,'Tocador de MP3 pequeno dos anos 2000 com fone branco, sem marca.'),
  ('c04_cena',C,'Palco de evento de rap de rua com lona e caixas de som, sem pessoas.'),
  ('c05_bone',R,'Boné de aba reta dos anos 2000, sem logo.')])
V('rapvoz_era','rv_era_003','Anos 2010: Haikaiss',
 'Vista do alto de uma laje com três microfones em pedestal ao pôr do sol, cidade de São Paulo ao fundo, luz cobre.',
 [('c01_mics',R,'Três microfones de mão cruzados, como figurinha.'),
  ('c02_cena',C,'Laje de casa com vista para a cidade ao entardecer, cadeiras de plástico, sem pessoas.'),
  ('c03_camera',R,'Câmera DSLR genérica dos anos 2010, sem marca.'),
  ('c04_cena',C,'Casa de show lotada vista do fundo, luz azul-petróleo, sem rostos nítidos.'),
  ('c05_celular',R,'Smartphone dos anos 2010 com tela só de play, sem ícones.')])
V('rapvoz_era','rv_era_004','Anos 2010: Costa Gold',
 'Praia ao anoitecer com uma caixa de som portátil na areia e luz cobre no céu, sem pessoas.',
 [('c01_caixa',R,'Caixa de som portátil genérica, sem marca.'),
  ('c02_cena',C,'Rua de bairro paulistano com bicicletas encostadas num muro colorido, de dia, sem pessoas.'),
  ('c03_cordao',R,'Cordão dourado grosso genérico, sem pingente com letras.'),
  ('c04_cena',C,'Estúdio pequeno com dois microfones e luz azul-petróleo, sem pessoas.'),
  ('c05_tenis',R,'Tênis de cano alto genérico, sem logo.')])
V('rapvoz_era','rv_era_005','2016: o Favela Vive',
 'Escadaria de favela à noite com um microfone em pedestal no topo, iluminado por um único refletor cobre.',
 [('c01_mic',R,'Microfone em pedestal com luz de refletor, como figurinha.'),
  ('c02_cena',C,'Vista de uma favela do Rio à noite com luzes das casas, sem pessoas em destaque.'),
  ('c03_claquete',R,'Claquete de vídeo sem escrita.'),
  ('c04_cena',C,'Beco estreito com paredes coloridas e um refletor de filmagem montado, sem pessoas.'),
  ('c05_tela',R,'Celular deitado com a tela mostrando só uma onda de áudio cobre, sem ícones.')])
V('rapvoz_era','rv_era_006','Anos 2020: a era dos cyphers no YouTube',
 'Roda de cadeiras vazias num estúdio com câmeras em tripé apontando para o centro, luz cobre e azul-petróleo.',
 [('c01_roda',R,'Vários microfones em pedestal formando um círculo, visto de cima.'),
  ('c02_cena',C,'Estúdio amplo de gravação de vídeo com fundo infinito escuro e refletores, sem pessoas.'),
  ('c03_celular',R,'Smartphone moderno com tela só de barras de áudio, sem ícones.'),
  ('c04_cena',C,'Quarto de jovem com computador mostrando ondas de áudio e luz LED, sem pessoas.'),
  ('c05_fone',R,'Fone de ouvido grande moderno, sem marca.')])
assert len(D)==18
