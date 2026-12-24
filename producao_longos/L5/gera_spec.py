"""Gera e valida /home/claude/longos2/L5/spec.json (L5 · Como uma estação de metrô virou a escola do hip-hop brasileiro — São Bento), seguindo SPEC_GUIA_H.md."""
import json, re, math, os

H = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(f'{H}/tempos.json'))
R = json.load(open(f'{H}/roteiro.json'))
BQ = json.load(open(f'{H}/bq.json'))


# ---------- atalhos ----------
def big(t, w, y=180, x='L', size=120, hi=()):
    return {'k': 'big', 't': t, 'w': w, 'x': x, 'y': y, 'size': size, 'hi': list(hi)}
def tag(t, w, y=170, x='L'): return {'k': 'tag', 't': t, 'w': w, 'x': x, 'y': y}
def mono(t, w, y=160, x='L'): return {'k': 'mono', 't': t, 'w': w, 'x': x, 'y': y}
def lower(t, s, w): return {'k': 'lower', 't': t, 's': s, 'w': w, 'x': 120, 'y': 760}
def card(t, s, w, y=240, x='L', size=None):
    e = {'k': 'card', 't': t, 's': s, 'w': w, 'x': x, 'y': y}
    if size: e['size'] = size
    return e
def pills(items, y=240, x='L'): return {'k': 'pills', 'items': [list(i) for i in items], 'x': x, 'y': y}
def num(b, w, y=240, x='L', suf='', pre='', size=None, a=0, fmt=None):
    e = {'k': 'num', 'a': a, 'b': b, 'pre': pre, 'suf': suf, 'w': w, 'x': x, 'y': y}
    if size: e['size'] = size
    if fmt: e['fmt'] = fmt
    return e
def stamp(t, w, x='R', y=540): return {'k': 'stamp', 't': t, 'w': w, 'x': x, 'y': y}
def notif(t, s, w, y=650, x='R'): return {'k': 'notif', 't': t, 's': s, 'w': w, 'x': x, 'y': y}

D = 'dados'
_BQ = {b: i for i, b in BQ}
def B(busca):
    """clipe de banco pela busca da tag [BANCO] (casa com bq.json)"""
    return 'vid:lg_' + _BQ[busca]

# ---------- tabela: (c, p, bg, tr|None, [els]) ----------
# GRÁFICO/FICHA/PRINT → dados; exceção só para nunca ter 3 fundos 'dados' seguidos (PRINT vira tag + card sobre clipe coerente):
EXC = {(10, 4): (B('brasilia congress building'), 'PRINT entre PRINT e GRÁFICO+PRINT: 3º dados seguido → clipe do Congresso')}
# nada de logo/marca, polícia ou letra de música na tela (veículos só como tag de PRINT/crédito)
PROIB = ['POLÍCIA', 'POLICIA', 'LOGO', 'GLOBO', 'RED BULL', 'SESC', 'ELDORADO', 'EPIC', 'CHIC SHOW', 'VAI-VAI', 'VINIL BRASIL', 'IRA!',
         'METRÔ SP', 'METRO SP', 'MICHAEL JACKSON', 'NASI', 'ANDRÉ JUNG', '13.201', '17.896']
TAB = [
 # ===== 0 Abertura =====
 (0, 0, 'img:L5_1', None, [big('UMA ESTAÇÃO|VIROU ESCOLA', 'saída', 170, size=130, hi=['ESCOLA']), mono('SÃO PAULO · ANOS 80', 'paulo', 460), tag('ESCOLA SEM PROFESSOR', 'professor', 530)]),
 (0, 1, D, None, [num(1988, 'mil', 170, suf=' · 1º DISCO', size=130, a=1980, fmt='int'), num(2024, 'dois', 340, suf=' · PATRIMÔNIO', size=130, a=2000, fmt='int'), num(3000, 'peças', 510, pre='+', suf=' PEÇAS', size=130)]),
 (0, 2, B('subway station stairs people walking'), None, [pills([('UM FILME E UMA ESQUINA', 'filme'), ('O 1º DISCO QUASE FOI DE UM GRUPO SÓ', 'disco'), ('QUEM FOI EMBORA E QUEM VOLTOU', 'embora')], 200), mono('E O QUE FALTA EM BRASÍLIA', 'brasília', 560)]),
 (0, 3, D, None, [tag('BILLBOARD BRASIL', 'billboard', 170), card('FIZERAM HIP-HOP SEM SABER', 'Gustavo Pandolfo, metade da dupla OSGEMEOS', 'sem', 250), mono('GUARDA ESSA DATA · 11 DE AGOSTO', 'onze', 560)]),
 (0, 4, 'img:L5_1', None, [big('A TURMA DA|SÃO BENTO', 'turma', 200, size=140, hi=['SÃO', 'BENTO']), mono('SÃO PAULO · 1984', 'mil', 520)]),
 # ===== 1 A fita que atravessou o oceano =====
 (1, 0, B('new york street block party 1970s'), 'iris', [big('A FITA QUE|ATRAVESSOU|O OCEANO', 'antes', 160, size=120, hi=['OCEANO']), mono('BRONX · 11/08/1973', 'onze', 560), lower('DJ KOOL HERC', 'a festa de Cindy Campbell, lembra MC Who', 'kool')]),
 (1, 1, D, None, [big('4 ELEMENTOS', 'quatro', 170, size=130, hi=['4']), pills([('DJ · NOS DISCOS', 'dj'), ('MC · NO MICROFONE', 'mc'), ('BREAK · NA DANÇA', 'break'), ('GRAFITE · NOS MUROS', 'grafite')], 340), stamp('CINEMA', 'cinema', 'R', 620)]),
 (1, 2, 'img:L5_2', None, [mono('CENTRO DE SÃO PAULO · 1984', 'cinemas', 170), card('BEAT STREET', 'filme americano sobre jovens do Bronx que dançam, pintam e rimam', 'beat', 240), stamp('VIRA AULA', 'aula', 'L', 620)]),
 (1, 3, 'img:L5_4', None, [card('LOUCURAS DO RITMO', 'o nome de Beat Street no Brasil', 'loucuras', 170, 'R'), pills([('DANÇA', 'dança'), ('GRAFITE', 'grafite'), ('RAP', 'rap'), ('DJ', 'dj')], 400, 'R'), tag("BEAT STREET E BREAKIN'", 'breakin', 170)]),
 (1, 4, 'img:L5_3', None, [big('PRECISA DE|LUGAR', 'lugar', 170, size=140, hi=['LUGAR']), mono('CENTRO DE SP · ANOS 80', 'centro', 480), tag('PROGRAMA DE FAMÍLIA', 'programa', 550)]),
 (1, 5, B('sao paulo downtown street pedestrians old buildings'), None, [mono('RUA 24 DE MAIO', 'rua', 170), big('JÁ EXISTE|ALGUÉM|DANÇANDO', 'dançando', 240, size=120, hi=['DANÇANDO']), stamp('ANTES DO FILME', 'antes', 'R', 600)]),
 # ===== 2 O homem do cabelo black =====
 (2, 0, 'img:L5_5', 'flash', [big('O HOMEM DO|CABELO BLACK', 'sertão', 170, size=130, hi=['BLACK']), card('NELSON TRIUNFO', 'dançarino pernambucano · chega a São Paulo em 1977', 'nelson', 460), mono('TRIUNFO · SERTÃO DE PERNAMBUCO', 'triunfo', 710)]),
 (2, 1, 'img:L5_6', None, [big('O CABELO', 'cabelo', 170, size=140, hi=['CABELO']), mono('SEM CORTAR DESDE 1973', 'desde', 340), stamp('MESMO ANO DO BRONX', 'mesmo', 'L', 560)]),
 (2, 2, 'img:L5_7', None, [mono('SÃO PAULO · 1984', 'mil', 170, 'R'), card('FUNK E CIA', 'o grupo de Nelson', 'funk', 240, 'R'), lower('DOM JOSÉ DE BARROS × 24 DE MAIO', 'a esquina dos encontros', 'dom')]),
 (2, 3, 'img:L5_8', None, [pills([('QUEM PASSA, PARA', 'passa'), ('QUEM PARA, OLHA', 'olha'), ('QUEM OLHA, ENTRA', 'entra')], 460), big('A CALÇADA|É O PALCO', 'calçada', 170, size=130, hi=['PALCO'])]),
 (2, 4, 'img:L5_9', None, [mono('1984 · NA TELEVISÃO', 'televisão', 170), card('PARTIDO ALTO', 'a abertura da novela, com Nelson e o grupo · dança de rua com samba', 'partido', 240), stamp('NA SALA', 'sala', 'L', 600)]),
 (2, 5, B('street dance circle crowd watching'), None, [big('MUITO MAIS|DO QUE PASSOS', 'mais', 200, size=130, hi=['PASSOS']), tag('A ESQUINA VAI ENSINAR', 'esquina', 500)]),
 # ===== 3 A esquina vira escola =====
 (3, 0, 'img:L5_11', 'whip', [big('A ESQUINA|VIRA ESCOLA', 'escola', 160, size=130, hi=['ESCOLA']), pills([('SEM PRÉDIO', 'prédio'), ('SEM CHAMADA', 'chamada'), ('SEM MENSALIDADE', 'mensalidade')], 450)]),
 (3, 1, B('young man walking city street with folder'), None, [tag('ROLLING STONE', 'rolling', 170), card('DE OFFICE BOY A B-BOY', 'muito office boy parou de trabalhar na 24 de Maio', 'parou', 250), lower('KL JAY', "depois, DJ dos Racionais MC's · foi um deles", 'kl')]),
 (3, 2, 'img:L5_10', None, [card('THAÍDE', 'Altair Gonçalves · b-boy da 24 de Maio e da São Bento', 'altair', 170), mono('VILA MISSIONÁRIA · ZONA SUL', 'vila', 460), mono('NASCIDO EM 1967', 'nascido', 530)]),
 (3, 3, D, None, [big('3 TURMAS', 'três', 170, size=130, hi=['3']), pills([('PANTERAS NEGRAS', 'panteras'), ('DRAGON BREAKERS', 'dragon'), ('BACK SPIN', 'back')], 340), stamp('GUARDA ESSE NOME', 'guarda', 'R', 600)]),
 (3, 4, B('breakdance feet spinning floor close up'), None, [pills([('OS MAIS VELHOS CHEGAM', 'velhos'), ('OS MAIS NOVOS COPIAM', 'copiam'), ('E INVENTAM', 'inventam')], 200), stamp('PASSOS NOVOS', 'passos', 'R', 620)]),
 (3, 5, 'img:L5_8', None, [big('PÁTIO MAIOR', 'pátio', 170, size=140, hi=['MAIOR']), pills([('PISO LISO', 'piso'), ('UM MOSTEIRO DO LADO', 'mosteiro')], 400)]),
 # ===== 4 Próxima parada: São Bento =====
 (4, 0, 'img:L5_12', 'up', [big('PRÓXIMA PARADA:|SÃO BENTO', 'estação', 160, size=120, hi=['SÃO', 'BENTO']), mono('LARGO DE SÃO BENTO · 1985', 'oitenta', 430), stamp('ESTOUROU', 'estourou', 'R', 600)]),
 (4, 1, 'img:L5_13', None, [big('POR QUE LÁ?', 'por', 170, 'R', size=130, hi=['LÁ']), pills([('LOCALIZAÇÃO CENTRAL', 'localização'), ('PISO IDEAL PRO BREAK', 'piso')], 360, 'R'), tag('CHÃO LISO VALE OURO', 'ouro', 620, 'R')]),
 (4, 2, B('concrete plaza teenagers hanging out city'), None, [card('BREAK + PUNK', 'os dançarinos dividem a estação com os punks', 'punks', 200), lower('MC WHO', 'à Agência Brasil: um movimento um pouquinho mais velho', 'who')]),
 (4, 3, 'img:L5_14', None, [big('TODO|SÁBADO', 'sábado', 170, 'R', size=150, hi=['SÁBADO']), stamp('DIA DE BATALHA', 'batalha', 'R', 560), lower('MC WHO', 'Ruberval Marcelo Oliveira', 'ruberval')]),
 (4, 4, D, None, [pills([('BACK SPIN', 'back'), ('NAÇÃO ZULU', 'nação'), ('CRAZY CREW', 'crazy'), ('STREET WARRIORS', 'street')], 170), pills([('FANTASTIC FORCE', 'fantastic')], 170, 'R'), mono('1987 · PONTO DO HIP-HOP NA CIDADE E NO PAÍS', 'mil', 650)]),
 (4, 5, 'img:L5_15', None, [big('4 ELEMENTOS|NO MESMO LUGAR', 'quatro', 170, size=120, hi=['4']), tag('TERRITÓRIO CONQUISTADO', 'território', 450), pills([('RIMAS DE IMPROVISO', 'rimas'), ('DESENHO', 'desenhar')], 530)]),
 (4, 6, B('breakdance dancer spinning on floor'), None, [big('FALTA|UM DISCO', 'disco', 170, size=140, hi=['DISCO']), num(12, 'doze', 480, suf=' ANOS', size=130)]),
 # ===== 5 Os gêmeos da roda =====
 (5, 0, 'img:L5_16', 'cor', [big('OS GÊMEOS|DA RODA', 'gustavo', 160, size=130, hi=['GÊMEOS']), card('OSGEMEOS', 'Gustavo e Otávio Pandolfo · nascidos em 1974, no Cambuci', 'otávio', 440), mono('CAMBUCI · BERÇO DO HIP-HOP', 'cambuci', 700)]),
 (5, 1, 'img:L5_17', None, [mono('1986 · 12 ANOS', 'doze', 170), tag('CONHECEM O GRAFITE', 'grafite', 240), card('FOTO DE 1987', 'os dois na São Bento, com o b-boy Rooneyoyo no meio', 'foto', 330)]),
 (5, 2, D, None, [card('DJ HUM', 'Humberto Martins · DJ e parceiro de Thaíde', 'hum', 170), big('“OS GÊMEOS”', 'primeira', 450, size=130, hi=['GÊMEOS”']), stamp('NOME ARTÍSTICO', 'nome', 'R', 620)]),
 (5, 3, B('graffiti spray cans wall urban'), None, [big('A ESCOLA|FUNCIONANDO', 'escola', 170, size=130, hi=['FUNCIONANDO']), pills([('GIRAR', 'girar'), ('DESENHAR', 'desenhar')], 460), mono('86–87 · TODO MUNDO COMEÇANDO', 'oitenta', 700)]),
 (5, 4, B('art gallery visitors colorful walls'), None, [mono('2020–2022', 'entre', 170), pills([('PINACOTECA DE SÃO PAULO', 'pinacoteca'), ('MON · CURITIBA', 'mon'), ('RIO · QUASE MIL ITENS', 'rio')], 240), stamp('ELES VOLTAM', 'voltam', 'R', 640)]),
 # ===== 6 O disco que quase era de um grupo só =====
 (6, 0, 'img:L5_18', 'glitch', [big('O DISCO QUE|QUASE ERA DE|UM GRUPO SÓ', 'mil', 160, size=110, hi=['DISCO']), tag('RIMA BATENDO EM LATA DE LIXO', 'latas', 560)]),
 (6, 1, 'img:L5_20', None, [card('MC WHO', "Ruberval Marcelo Oliveira · rapper d'O Credo e da Back Spin", 'who', 170), mono('REAL PARQUE · PONTE DO MORUMBI', 'real', 430), tag('OFFICE BOY, COMO KL JAY', 'outra', 500)]),
 (6, 2, 'img:L5_21', None, [tag('JORNAL DA TARDE', 'jornal', 170), card('O CONVITE DA GRAVADORA', 'o diretor pergunta se Who é poeta da rua', 'convite', 250), lower('WAGNER GARCIA', 'diretor da gravadora na época', 'wagner')]),
 (6, 3, D, None, [tag('AGÊNCIA BRASIL', 'agência', 170), card('UMA COLETÂNEA CONTEMPLA TODO MUNDO', 'MC Who, sobre o disco: assim todas as gangues aparecem', 'contempla', 250), pills([('PLANO: SÓ O CREDO', 'plano'), ('SAÍDA: UMA COLETÂNEA', 'surge')], 600, 'R')]),
 (6, 4, 'img:L5_22', None, [card('RAUL DE SOUZA', "o trombonista toca nas faixas d'O Credo", 'raul', 200, 'R'), big('DA LATA|AO ESTÚDIO', 'estúdio', 480, 'R', size=120, hi=['ESTÚDIO'])]),
 (6, 5, 'img:L5_19', None, [tag('GAZETA DE SÃO PAULO', 'gazeta', 170), card('HIP-HOP CULTURA DE RUA', '4 nomes da estação, segundo a Gazeta de São Paulo', 'sai', 170, 'R', size=60), pills([('CÓDIGO 13', 'código'), ('MC JACK', 'jack'), ('O CREDO', 'credo'), ('THAÍDE E DJ HUM', 'thaíde')], 400, 'R')]),
 (6, 6, 'img:L5_23', None, [card('CORPO FECHADO', 'a estreia de Thaíde e DJ Hum em vinil · com Marcos Telésforo', 'corpo', 170), big('A TURMA|DO DISCO', 'turma', 440, size=120, hi=['DISCO'])]),
 (6, 7, D, None, [big('QUANTAS|FAIXAS?', 'quantas', 170, size=130, hi=['FAIXAS']), pills([('GAZETA DE SP · 14 FAIXAS', 'catorze'), ('AGÊNCIA BRASIL · 8 FAIXAS', 'oito')], 470), stamp('AS DUAS', 'duas', 'R', 620)]),
 # ===== 7 Uma semana depois =====
 (7, 0, B('vinyl record store browsing crates'), 'flash', [big('UMA SEMANA|DEPOIS', 'semana', 170, size=140, hi=['SEMANA']), mono('SÃO PAULO · 1988', 'mil', 480), stamp('NÃO FICA SOZINHO', 'sozinho', 'R', 620)]),
 (7, 1, 'img:L5_24', None, [card('HIP-HOP CULTURA DE RUA', 'raríssimo, segundo a Gazeta de São Paulo', 'raridade', 170, size=60), mono('2023 · REPRENSAGEM PREVISTA', 'reprensagem', 440), tag('FAIXAS REMASTERIZADAS', 'remasterizadas', 510)]),
 (7, 2, 'img:L5_25', None, [pills([('1988 · HIP-HOP CULTURA DE RUA', 'novidades'), ('1988 · O SOM DAS RUAS', 'som'), ('1988 · CONSCIÊNCIA BLACK VOL. 1', 'consciência')], 170), stamp('DA RUA PRAS LOJAS', 'lojas', 'R', 640)]),
 (7, 3, B('sao paulo city skyline night'), None, [card("RACIONAIS MC'S", 'estreiam no Consciência Black · formados em 1988', 'estreia', 170), pills([('MANO BROWN', 'mano'), ('KL JAY', 'kl'), ('ICE BLUE', 'ice'), ('EDI ROCK', 'edi')], 170, 'R'), tag('UM ALUNO QUE IA LONGE', 'longe', 480)]),
 (7, 4, 'img:L5_26', None, [card('SHARYLAINE', 'rapper pioneira da zona leste de São Paulo', 'sharylaine', 170, 'R'), card('NOSSOS DIAS', 'a única presença feminina do Consciência Black', 'nossos', 440, 'R')]),
 (7, 5, B('woman singing microphone silhouette stage light'), None, [mono('1986', 'mil', 170), card('RAP GIRLS', 'Sharylaine e a prima City Lee · o 1º grupo de rap só de mulheres, segundo a Alma Preta', 'rap', 240), stamp('E ENSINAVAM', 'ensinavam', 'R', 640)]),
 (7, 6, B('crowded subway station exit people'), None, [big('O PISO|CONTINUA DO|MESMO TAMANHO', 'piso', 180, size=120, hi=['MESMO', 'TAMANHO']), tag('DE SEMANA EM SEMANA', 'semana', 600)]),
 # ===== 8 A estação ficou pequena =====
 (8, 0, 'img:L5_27', 'whip', [big('A ESTAÇÃO|FICOU PEQUENA', 'quem', 170, size=130, hi=['PEQUENA']), tag('JÁ NÃO SUPORTAVA MAIS', 'suportava', 470), lower('MC WHO', 'à Agência Brasil', 'who')]),
 (8, 1, 'img:L5_28', None, [card('PRAÇA ROOSEVELT', 'a ideia de J.R. Brown: uma praça só do rap', 'roosevelt', 170), mono('ACORDA HIP HOP · O LIVRO DE TR', 'acorda', 450), lower('J.R. BROWN', 'o rapper que sugere a mudança', 'jr')]),
 (8, 2, B('night city square young people gathering'), None, [pills([('A DANÇA FICA NA ESTAÇÃO', 'dança'), ('O RAP GANHA A PRAÇA', 'rap')], 170), card('BATALHAS DE RIMA', 'e o Slam Resistência, na mesma praça', 'batalhas', 450), stamp('MAIS UMA SALA', 'sala', 'R', 560)]),
 (8, 3, D, None, [big('A ESCOLA SAI|DO CENTRO', 'escola', 170, size=120, hi=['CENTRO']), pills([('ANOS 90 · POSSES NOS BAIRROS', 'posses'), ('LIBERDADE · GELEDÉS', 'liberdade'), ('VILA BUARQUE · AÇÃO EDUCATIVA', 'vila')], 430)]),
 (8, 4, 'img:L5_30', None, [card('CASA DO HIP HOP', 'Diadema · Grande São Paulo', 'casa', 170), mono('ANOS 1990', 'noventa', 400), big('A ESCOLA GANHA|UM PRÉDIO', 'prédio', 470, size=110, hi=['PRÉDIO'])]),
 (8, 5, 'img:L5_29', None, [mono('FIM DE 2000', 'fim', 170), pills([('THAÍDE · TV', 'thaíde'), ('DJ HUM · RÁDIO AOS SÁBADOS', 'hum')], 240), card('DEZ/2015 · O REENCONTRO', 'os dois voltam a dividir um palco em São Paulo', 'dezembro', 470, size=60)]),
 (8, 6, B('university campus students walking'), None, [big('A UNIVERSIDADE', 'universidade', 200, size=130, hi=['UNIVERSIDADE']), tag('OUTRA ESCOLA', 'outra', 400)]),
 # ===== 9 Da roda para a tese =====
 (9, 0, 'img:L5_31', 'up', [big('DA RODA|PARA A TESE', 'mil', 160, 'R', size=120, hi=['TESE']), card('RAP E EDUCAÇÃO', 'dissertação de Elaine Nunes de Andrade · Faculdade de Educação', 'elaine', 430, 'R'), mono('USP · 1996', 'usp', 730, 'R')]),
 (9, 1, D, None, [num(2, 'duas', 170, suf=' TESES DE DOUTORADO', size=130), pills([('1998 · UNICAMP · O RAP EM SP', 'unicamp'), ('1998 · UFRJ · FUNK E HIP-HOP', 'ufrj')], 400), lower('JOSÉ CARLOS GOMES DA SILVA', 'hoje professor da Unifesp', 'josé')]),
 (9, 2, B('library study desk books'), None, [tag('O CAMINHO AO CONTRÁRIO', 'contrário', 170), big('A RODA VIRA|PESQUISADORA', 'pesquisadora', 260, size=120, hi=['PESQUISADORA']), lower('DANIEL GARNET', 'rapper · doutorado na Faculdade de Educação da USP', 'daniel')]),
 (9, 3, B('microphone close up dark stage'), None, [tag('PESQUISA FAPESP', 'fapesp', 170), card('50 ANOS DE HIP-HOP NA UNICAMP', 'um festival internacional sobre o tema, em 2023', 'festival', 250), pills([('HIP-HOP É CULTURA', 'cultura'), ('MOVIMENTO É ORGANIZAÇÃO POLÍTICA', 'organização')], 590)]),
 (9, 4, 'img:L5_32', None, [big('OS JOGOS|OLÍMPICOS', 'jogos', 170, size=120, hi=['OLÍMPICOS']), mono('PARIS · 2024', 'paris', 440), card('FINAL MASCULINA · 10/08', 'um dia antes do 11 de agosto do Bronx', 'final', 510, size=60)]),
 (9, 5, B('breakdance competition stage spotlight'), None, [pills([('BRASIL: 2 NA SELETIVA, SEM VAGA', 'brasil'), ('FORA DE LOS ANGELES 2028', 'angeles')], 200), big('ABRIU E|FECHOU', 'abriu', 450, size=130, hi=['FECHOU'])]),
 (9, 6, B('brasilia congress building'), None, [big('A PORTA QUE|MAIS INTERESSA', 'porta', 170, size=120, hi=['INTERESSA']), pills([('ASSEMBLEIA DE SP', 'assembleia'), ('CONGRESSO · BRASÍLIA', 'congresso')], 460)]),
 # ===== 10 Da calçada para a lei =====
 (10, 0, D, 'iris', [big('DA CALÇADA|PARA A LEI', 'primeiro', 160, size=130, hi=['LEI']), card('DIA DO RAP NACIONAL', 'lei estadual de São Paulo · 10/09/2008 · todo 6 de agosto', 'dia', 440), stamp('SÓ O RAP', 'elementos', 'R', 640)]),
 (10, 1, 'img:L5_33', None, [mono('CARNAVAL · FEVEREIRO DE 2024', 'fevereiro', 170), card('40 ANOS DO HIP-HOP EM SP', 'o tema do desfile, segundo a CNN Brasil', 'quarenta', 240), num(240, 'duzentos', 560, suf=' RITMISTAS', size=130)]),
 (10, 2, D, None, [tag('ASSEMBLEIA LEGISLATIVA DE SP', 'lei', 170), card('HIP-HOP É PATRIMÔNIO IMATERIAL DE SP', 'lei estadual de 09/04/2024', 'patrimônio', 250), lower('LECI BRANDÃO', 'deputada · autora do projeto, com outros 3 deputados', 'leci')]),
 (10, 3, B('stack of documents papers desk'), None, [mono('BRASÍLIA · 17/07/2023', 'dezessete', 170), card('PEDIDO AO IPHAN', 'registro do hip-hop como patrimônio cultural do Brasil', 'iphan', 240), num(2000, 'duas', 540, pre='+', suf=' PÁGINAS', size=130)]),
 (10, 4, EXC[(10, 4)][0], None, [tag('RÁDIO SENADO', 'rádio', 170), card('PL 5.660/2023', 'projeto do governo federal: Dia Nacional do Hip-Hop em 11 de agosto', 'projeto', 250), mono('11/08/1973 · BRONX', 'bronx', 570)]),
 (10, 5, D, None, [pills([('11/11/2025 · APROVADO NA CÂMARA', 'câmara'), ('03/03/2026 · APROVADO NA COMISSÃO DO SENADO', 'comissão'), ('DESDE MARÇO · PRONTO PARA O PLENÁRIO', 'plenário'), ('22/12 · CONTINUA A TRAMITAR', 'tramitar')], 170), stamp('EM TRAMITAÇÃO', 'continua', 'R', 700)]),
 (10, 6, D, None, [tag('SENADO FEDERAL', 'senado', 170), card('PL 3.839/2024', 'projeto que reconhece o hip-hop como manifestação da cultura nacional · Pastor Henrique Vieira', 'projeto', 250), pills([('15/07/2026 · APROVADO NA CÂMARA', 'câmara'), ('SENADO · AGUARDA RELATOR', 'relator')], 560)]),
 (10, 7, 'img:L5_11', None, [big('40 ANOS', 'quarenta', 170, size=150, hi=['40']), mono('DA 24 DE MAIO AO CARIMBO OFICIAL', 'calçada', 400), tag('A TURMA VOLTA AO CENTRO', 'voltar', 480)]),
 # ===== 11 O que ficou =====
 (11, 0, 'img:L5_34', 'iris', [big('O QUE FICOU', 'vinte', 160, size=130, hi=['FICOU']), tag('CNN BRASIL', 'exposição', 330), card('HIP-HOP 80 SP', 'São Paulo na Onda do Break · +3 mil peças e um vagão cenográfico', 'hip', 410)]),
 (11, 1, D, None, [big('A CURADORIA', 'curadoria', 160, size=120, hi=['CURADORIA']), pills([('OSGEMEOS', 'osgemeos'), ('THAÍDE', 'thaíde'), ('KL JAY', 'kl'), ('SHARYLAINE E ROSE MC', 'sharylaine')], 320), pills([('ALAM BEAT', 'alam'), ('ROONEYOYO O GUARDIÃO', 'rooneyoyo')], 320, 'R')]),
 (11, 2, 'img:L5_35', None, [mono('ATÉ 29/03/2026', 'vinte', 170), card('MEXEU COM AS LEMBRANÇAS', 'Sharylaine, sobre a mostra, ao Brasil de Fato', 'mexeu', 240, size=60), lower('ROONEYOYO', 'à Billboard: um lugar para a turma sonhar', 'rooneyoyo')]),
 (11, 3, D, None, [big('3 PROMESSAS', 'promessas', 160, size=120, hi=['3']), pills([('1 · O FILME E A ESQUINA', 'filme'), ('2 · A TURMA INTEIRA NO VINIL', 'coletânea'), ('3 · QUEM FOI EMBORA VOLTOU', 'embora')], 320), mono('2025 · DE VOLTA À 24 DE MAIO', 'voltou', 700)]),
 (11, 4, D, None, [big('11 DE AGOSTO', 'onze', 170, size=140, hi=['11']), card('DIA NACIONAL DO HIP-HOP', 'aprovado na Câmara e numa comissão do Senado · ainda espera o Plenário', 'dia', 360, size=60), stamp('AGUARDA PLENÁRIO', 'plenário', 'R', 700)]),
 (11, 5, 'img:L5_36', None, [card('FIZERAM HIP-HOP SEM SABER', 'Gustavo Pandolfo, à Billboard Brasil', 'fizeram', 170, size=60), big('ESCOLA SEM|PROFESSOR', 'escola', 440, size=130, hi=['PROFESSOR'])]),
 (11, 6, 'img:L5_1', None, [big('LEI OU RUA?', 'pergunta', 170, size=140, hi=['RUA']), pills([('A) UMA LEI, COM DATA NO CALENDÁRIO', 'lei'), ('B) A RUA, TODO SÁBADO', 'rua')], 360), notif('Conta aqui', 'nos comentários', 'conta', 650)]),
]


# ---------- transições ----------
def transicoes(cenas):
    ciclo = ['whip', 'flash', 'up']; k = 0; prev = None
    for i, c in enumerate(cenas):
        if i == 0: c.pop('tr', None); continue
        if c.get('tr'): prev = c['tr']; continue
        kp = cenas[i - 1]['bg'].split(':')[0]; kc = c['bg'].split(':')[0]
        if kc == 'dados' or c['bg'] == cenas[i - 1]['bg']:
            c['tr'] = 'cor'            # virada seca: entrada no fundo de dados, ou mesmo fundo repetido
        else:
            t = ciclo[k % 3]; k += 1
            if t == prev: t = ciclo[k % 3]; k += 1
            c['tr'] = t
        prev = c['tr']


# ---------- validação ----------
def limpa(w): return re.sub(r'[^\wÀ-ÿ-]', '', w).lower()

def altura(e):
    k = e['k']
    if k == 'big': return len(e['t'].split('|')) * e['size'] * 1.02
    if k == 'tag': return 62
    if k == 'mono': return 52
    if k == 'num': return e.get('size', 190)
    if k == 'notif': return 125
    if k == 'pills': return 105 * (len(e['items']) - 1) + 100
    if k == 'card':
        sz = e.get('size', 70)
        tl = math.ceil(len(e['t']) * sz * 0.47 / 712)
        sl = math.ceil(len(e['s']) * 21 / 712) if e.get('s') else 0
        return 56 + tl * sz * 1.05 + (8 + sl * 43 if sl else 0)
    return 0

def valida(cenas):
    pares = [(x['cap'], x['p']) for x in T['pars']]
    assert [(c['c'], c['p']) for c in cenas] == pares, 'pares (c,p) fora de ordem ou faltando'
    words = {(x['cap'], x['p']): [limpa(w['w']) for w in x['words']] for x in T['pars']}
    codex = set()
    for cap in R:
        for tags in cap['cenas']:
            for tg in tags:
                if tg[0] == 'CODEX': codex.add(tg[1].split()[0])
    vids = {'lg_' + i for i, _ in BQ}
    avisos = []
    for i, c in enumerate(cenas):
        cp = (c['c'], c['p']); kind, _, nm = c['bg'].partition(':')
        if kind == 'img': assert nm in codex, (cp, 'img fora do roteiro', nm)
        elif kind == 'vid': assert nm in vids, (cp, 'vid fora do bq.json', nm)
        else: assert c['bg'] == 'dados', cp
        # segue a tag do parágrafo: CODEX → uma das imagens da tag; BANCO → o clipe da busca; sem CODEX/BANCO → dados
        tg = R[c['c']]['cenas'][c['p']]
        cx = [t[1].split()[0] for t in tg if t[0] == 'CODEX']; bk = ['vid:lg_' + _BQ[t[1]] for t in tg if t[0] == 'BANCO']
        if cx and bk: assert c['bg'] in ['img:' + x for x in cx] + bk, (cp, 'fundo não segue a tag CODEX/BANCO', cx, bk, c['bg'])  # parágrafo com as duas tags: vale qualquer uma
        elif cx: assert kind == 'img' and nm in cx, (cp, 'fundo não segue a tag CODEX', cx, c['bg'])
        elif bk: assert c['bg'] in bk, (cp, 'fundo não segue a tag BANCO', bk, c['bg'])
        elif cp in EXC: assert c['bg'] == EXC[cp][0], (cp, 'exceção', EXC[cp])
        else: assert c['bg'] == 'dados', (cp, 'sem CODEX/BANCO deveria ser dados')
        for e in c['els']:
            txt = ' '.join(str(e.get(k, '')) for k in ('t', 's')) + ' '.join(it[0] for it in e.get('items', []))
            for proib in PROIB: assert proib not in txt.upper(), (cp, 'termo proibido na tela', proib)
        if i >= 2: assert not (cenas[i - 2]['bg'] == cenas[i - 1]['bg'] == c['bg']), (cp, '3 fundos iguais seguidos')
        els = c['els']; assert 1 <= len(els) <= 3, (cp, 'nº de elementos')
        if c['p'] == 0: assert any(e['k'] == 'big' for e in els), (cp, 'gancho do capítulo sem big')
        ws = words[cp]
        chaves = [e['w'] for e in els if e.get('w')] + [it[1] for e in els if e['k'] == 'pills' for it in e['items'] if it[1]]
        for w in chaves:
            assert w == w.lower() and any(x.startswith(w) for x in ws), (cp, 'palavra não está no parágrafo', w)
            assert not re.fullmatch(r's\d+', w), (cp, 'chave parece nº de frase', w)
        for e in els:
            if e['k'] == 'big':
                assert e['t'] == e['t'].upper(), (cp, 'big fora de CAIXA ALTA', e['t'])
                ls = e['t'].split('|'); assert len(ls) <= 3, cp
                assert 100 <= e['size'] <= 150 and 150 <= e['y'] <= 600, (cp, 'big size/y', e)
                for l in ls:
                    if len(l) > 16: avisos.append(f'{cp} linha longa no big: {l}')
                for h in e.get('hi', []): assert h in e['t'].replace('|', ' ').split() or h.rstrip('?') in [x.strip('.,?!') for x in e['t'].replace('|', ' ').split()], (cp, 'hi', h)
            if e['k'] == 'print': raise AssertionError((cp, 'print ainda não pode'))
            if e['k'] == 'lower': assert e['y'] == 760
            else:
                y0 = e['y'] - (70 if e['k'] == 'stamp' else 0)
                assert y0 >= 140, (cp, 'acima de 140', e)
                y1 = (e['y'] + 70) if e['k'] == 'stamp' else e['y'] + altura(e)
                assert y1 <= 830, (cp, 'abaixo de 830', e['k'], round(y1))
        # sobreposição na mesma coluna (estimativa)
        caixas = []
        for e in els:
            if e['k'] == 'lower': caixas.append(('L', 760, 880, e['k'])); continue
            lado = e.get('x', 'L') if isinstance(e.get('x', 'L'), str) else 'L'
            if e['k'] == 'stamp': caixas.append((lado, e['y'] - 70, e['y'] + 70, 'stamp'))
            else: caixas.append((lado, e['y'], e['y'] + altura(e), e['k']))
        for a in range(len(caixas)):
            for b in range(a + 1, len(caixas)):
                A, B = caixas[a], caixas[b]
                if A[0] == B[0] and A[1] < B[2] - 8 and B[1] < A[2] - 8:
                    avisos.append(f'{cp} sobreposição provável {A[3]}×{B[3]} ({round(A[1])}-{round(A[2])} / {round(B[1])}-{round(B[2])})')
    return avisos


cenas = []
for c, p, bg, tr, els in TAB:
    d = {'c': c, 'p': p, 'bg': bg}
    if tr: d['tr'] = tr
    d['els'] = els
    cenas.append(d)
transicoes(cenas)
av = valida(cenas)
json.dump({'cenas': cenas}, open(f'{H}/spec.json', 'w'), ensure_ascii=False, indent=1)
json.load(open(f'{H}/spec.json'))
for a in av: print('AVISO', a)
from collections import Counter
print('ok', len(cenas), 'cenas ·', Counter(c['tr'] for c in cenas[1:]))
