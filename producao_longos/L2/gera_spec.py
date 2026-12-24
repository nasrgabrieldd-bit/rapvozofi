"""Gera e valida /home/claude/longos2/L2/spec.json (L2 · Emicida: das batalhas ao palco), seguindo SPEC_GUIA_H.md."""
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
def num(b, w, y=240, x='L', suf='', pre='', size=None, a=0):
    e = {'k': 'num', 'a': a, 'b': b, 'pre': pre, 'suf': suf, 'w': w, 'x': x, 'y': y}
    if size: e['size'] = size
    return e
def stamp(t, w, x='R', y=540): return {'k': 'stamp', 't': t, 'w': w, 'x': x, 'y': y}
def notif(t, s, w, y=650, x='R'): return {'k': 'notif', 't': t, 's': s, 'w': w, 'x': x, 'y': y}

D = 'dados'
_BQ = {b: i for i, b in BQ}
def B(busca):
    """clipe de banco pela busca da tag [BANCO] (casa com bq.json)"""
    return 'vid:lg_' + _BQ[busca]

# ---------- tabela: (c, p, bg, tr|None, [els]) ----------
TAB = [
 # ===== 0 Abertura =====
 (0, 0, 'img:L2_1', None, [tag('PEDREIRO DA ZONA NORTE', 'pedreiro', 170), big('MATADOR|DE MC', 'matador', 250, size=150, hi=['MATADOR']), pills([('SÃO PAULO', 'paulo'), ('RIO DE JANEIRO', 'rio')], 600)]),
 (0, 1, 'img:L2_2', None, [num(300, 'trezentos', 200, suf=' CDs', size=170), card('ENVELOPE AMARELO', 'a capa de cada CD', 'envelope', 420), stamp('VENDE TODOS', 'todos', 'R', 620)]),
 (0, 2, D, None, [pills([('2009 · MIXTAPE A R$ 2', 'mixtape'), ('+10 MIL CÓPIAS', 'dez'), ('2011 · COACHELLA', 'coachella'), ('2016 · SÃO PAULO FASHION WEEK', 'fashion')], 220)]),
 (0, 3, D, None, [tag('ROLLING STONE', 'rolling', 170), card('“A GENTE CANTAVA SOBRE UMA CONFIANÇA QUE NEM TINHA”', 'Emicida, sobre aquele começo', 'cantava', 250, size=62), stamp('GUARDA', 'guarda', 'R', 650)]),
 (0, 4, 'img:L2_10', None, [pills([('GIBI → MC MAIS TEMIDO', 'gibis'), ('RINHA → CD DE R$ 2', 'dois'), ('E UM SAMURAI AFRICANO?', 'samurai')], 260)]),
 (0, 5, 'img:L2_9', None, [big('EMICIDA', 'emicida', 260, size=150), num(21, 'vinte', 440, suf=' ANOS ATRÁS', size=130), mono('SÃO PAULO · 1985', 'mil', 610)]),
 # ===== 1 Zona Norte, antes do nome =====
 (1, 0, 'img:L2_3', 'iris', [big('ZONA NORTE,|ANTES DO NOME', 'dezessete', 160, size=120, hi=['NOME']), mono('TUCURUVI → JARDIM FONTALIS', 'tucuruvi', 440), lower('LEANDRO ROQUE DE OLIVEIRA', 'nasce em São Paulo · 17/08/1985', 'leandro')]),
 (1, 1, B('brazilian favela houses rooftops sunset'), None, [num(4, 'quatro', 220, suf=' FILHOS', size=170), lower('DONA JACIRA', 'a mãe · empregada doméstica', 'jacira')]),
 (1, 2, 'img:L2_4', None, [tag('NOVA BRASIL', 'nova', 170), card('DJ DE BAILE BLACK', 'o pai, no bairro', 'dj', 250), num(800, 'oitocentos', 500, pre='~', suf=' VINIS', size=150)]),
 (1, 3, B('hands drawing comic book sketch pencil'), None, [big('O MENINO DOS|QUADRINHOS', 'menino', 180, size=120, hi=['QUADRINHOS']), tag('ROLLING STONE', 'rolling', 450), pills([('ROBÔ DE PREGADOR', 'robô'), ('COMPUTADOR COM TAMPA DE FOGÃO', 'computador')], 540)]),
 (1, 4, 'img:L2_5', None, [tag('NOVA BRASIL', 'nova', 170), pills([('SESC', 'sesc'), ('PROJETO GURI', 'guri')], 250), big('SEGURAR|UMA PLATEIA', 'segurar', 490, size=110, hi=['PLATEIA'])]),
 (1, 5, 'img:L2_6', None, [pills([('PEDREIRO', 'pedreiro'), ('FEIRA', 'feira'), ('CACHORRO-QUENTE', 'cachorro'), ('DESIGN GRÁFICO', 'design')], 180), stamp('RIMA', 'rima', 'R', 620)]),
 (1, 6, B('vintage radio studio microphone close up'), None, [num(17, 'dezessete', 200, suf=' ANOS', size=170), stamp('TREMEU', 'tremeu', 'R', 540), lower('MC KAMAU', 'a 1ª batalha · numa rádio de rap', 'kamau')]),
 # ===== 2 A roda na boca do metrô =====
 (2, 0, 'img:L2_9', 'flash', [big('A RODA NA|BOCA DO METRÔ', 'sábado', 160, size=120, hi=['METRÔ']), tag('CARTACAPITAL', 'cartacapital', 430), card('NASCE A BATALHA DO SANTA CRUZ', 'sábado, 18/02/2006 · Zona Sul', 'nasce', 510)]),
 (2, 1, B('subway station entrance stairs city evening'), None, [card('“A GENTE FEZ SEM PRETENSÃO NENHUMA”', 'Flow MC, à CartaCapital', 'pretensão', 200, size=62), stamp('SEM PATROCÍNIO', 'patrocínio', 'R', 560), lower('FLOW MC', 'um dos criadores da batalha', 'flow')]),
 (2, 2, 'img:L2_10', None, [pills([('2 MCS', 'dois'), ('1 BATIDA', 'batida'), ('NENHUM VERSO ENSAIADO', 'nenhum')], 180), big('A RODA|NÃO PERDOA', 'perdoa', 530, size=110, hi=['PERDOA'])]),
 (2, 3, 'img:L2_11', None, [pills([('RASHID', 'rashid'), ('PROJOTA', 'projota'), ('DRIK BARBOSA', 'drik'), ('BIVOLT', 'bivolt')], 170), tag('O FUNDAMENTO DO HIP HOP', 'fundamento', 640)]),
 (2, 4, B('hip hop freestyle circle street night'), None, [big('GUARDA ESSE|NOME:|SANTA CRUZ', 'guarda', 180, size=130, hi=['SANTA', 'CRUZ']), stamp('VOLTA', 'volta', 'R', 620)]),
 (2, 5, B('young man hoodie walking alone city night'), None, [tag('NOVA BRASIL', 'nova', 170), card('A MÃE NÃO APOIA MUITO', 'no começo, Dona Jacira não gosta da escolha', 'jacira', 250), num(4, 'quatro', 520, suf=' ANOS', size=150)]),
 # ===== 3 O nome que nasce da rinha =====
 (3, 0, 'img:L2_14', 'whip', [big('O NOME QUE|NASCE DA RINHA', 'dois', 160, size=120, hi=['RINHA']), card('CRIOLO', 'rapper · cria a Rinha dos MCs com o DJ DanDan · 2006', 'criolo', 430), mono('GRAJAÚ · NUM ESTÁBULO', 'grajaú', 690)]),
 (3, 1, 'img:L2_13', None, [num(10, 'dez', 180, suf=' × 1', size=170), pills([('11 TÍTULOS SEGUIDOS · SANTA CRUZ', 'onze'), ('12 TÍTULOS · RINHA', 'doze')], 400)]),
 (3, 2, 'img:L2_12', None, [big('HOMICIDA|VIRA EMICIDA', 'homicida', 200, size=130, hi=['EMICIDA']), tag('ISTOÉ DINHEIRO + NOVA BRASIL', 'istoé', 490), stamp('NA BATALHA', 'batalha', 'R', 640)]),
 (3, 3, D, None, [big('E.M.I.C.I.D.A.', 'pontinhos', 160, size=150, hi=['E.M.I.C.I.D.A.']), card('ENQUANTO MINHA IMAGINAÇÃO COMPUSER INSANIDADES DOMINO A ARTE', 'a sigla veio depois do apelido', 'enquanto', 350, size=56), tag('ROLLING STONE · 2009', 'rolling', 680)]),
 (3, 4, 'img:L2_7', None, [tag('ROLLING STONE', 'rolling', 170), card('4 MANDAMENTOS', 'do código dos samurais, tatuados no antebraço esquerdo', 'quatro', 250), stamp('1º SINAL', 'sinal', 'L', 600)]),
 (3, 5, B('construction worker bricklayer sunset'), None, [pills([('NOME', 'nome'), ('RESPEITO', 'respeito'), ('GRITO DA PLATEIA', 'grito')], 180), big('NÃO DÁ|SALÁRIO', 'salário', 530, size=110, hi=['SALÁRIO']), tag('AINDA PEDREIRO', 'pedreiro', 200, 'R')]),
 # ===== 4 Rio de Janeiro: a Liga =====
 (4, 0, 'img:L2_8', 'cor', [big('RIO DE JANEIRO:|A LIGA', 'fama', 160, size=120, hi=['LIGA']), tag('PESQUISA DA USP', 'pesquisa', 430), pills([('LIGA DOS MCS', 'liga'), ('BRUTAL CREW', 'brutal')], 510)]),
 (4, 1, 'img:L2_16', None, [mono('RIO DE JANEIRO · 2006', 'dois', 160), num(21, 'vinte', 230, suf=' ANOS', size=170), card('1º RAPPER DE SP', 'a ganhar a Liga dos MCs', 'primeiro', 450)]),
 (4, 2, B('rio de janeiro street at night lights'), None, [tag('ROLLING STONE · 2011', 'rolling', 170), big('MATADOR|DE MCS', 'matador', 250, size=150, hi=['MATADOR']), mono('SÃO PAULO → RIO DE JANEIRO', 'primeiro', 600)]),
 (4, 3, 'img:L2_15', None, [tag('VICE · 2011', 'vice', 170), card('O RAPPER QUE SE FEZ SOZINHO', 'e ficou famoso pelos vídeos na internet', 'sozinho', 250)]),
 (4, 4, 'img:L2_19', None, [tag('NOVA BRASIL', 'nova', 170), card('O ÚNICO ESPAÇO', 'a batalha era praticamente o único espaço de carreira pro MC', 'único', 250), big('IR MAIS|LONGE', 'longe', 520, size=120, hi=['LONGE'])]),
 # ===== 5 Triunfo: trezentos envelopes =====
 (5, 0, B('empty city street night rain'), 'glitch', [big('TRIUNFO:|300 ENVELOPES', 'dois', 160, size=120, hi=['300']), tag('ROLLING STONE · 2018', 'rolling', 430), card('“NÃO TINHA HORIZONTE”', 'Emicida, sobre o rap em 2008', 'horizonte', 510)]),
 (5, 1, 'img:L2_20', None, [pills([('SAMPLES DE JAZZ', 'jazz'), ('UM SAMPLER CLÁSSICO', 'sampler')], 200), card('TRIUNFO', 'o nome da faixa', 'triunfo', 460), lower('FELIPE VASSÃO', 'produtor', 'felipe')]),
 (5, 2, 'img:L2_21', None, [mono('A 2 RUAS DA AVENIDA PAULISTA', 'duas', 160), num(300, 'trezentos', 230, suf=' CDs', size=170), card('PAPEL DE CARTA', 'a capa de cada CD', 'papel', 450)]),
 (5, 3, D, None, [tag('ROLLING STONE', 'rolling', 160), num(294, 'duzentas', 230, suf=' DE 300', size=170), card('OS 300 CDS ACABAM', 'todos eles, na noite de Triunfo', 'acabam', 460)]),
 (5, 4, B('party wristband hand nightclub lights'), None, [card('PULSEIRINHA DE PLÁSTICO', 'controlava a entrada do show', 'pulseirinha', 200), num(10, 'dez', 480, suf=' MINUTOS', size=150), stamp('IMPROVISO', 'improviso', 'R', 560)]),
 (5, 5, 'img:L2_23', None, [card('VMB 2009', 'indicado a Melhor Vídeo · segundo a Nova Brasil', 'vmb', 170), num(3600000, 'três', 430, size=130), num(10000000, 'dez', 600, pre='+', size=130)]),
 (5, 6, B('yellow paper envelope close up'), None, [card('PRIMEIRO MANIFESTO', 'como ele chama Triunfo, mais tarde', 'manifesto', 200), big('UM CD DE|DOIS REAIS', 'dois', 460, size=120, hi=['DOIS', 'REAIS'])]),
 # ===== 6 Dois reais, de mão em mão =====
 (6, 0, B('stray dog street brazil'), 'iris', [big('DOIS REAIS,|DE MÃO EM MÃO', 'dois', 160, size=120, hi=['REAIS']), card('PRA QUEM JÁ MORDEU UM CACHORRO POR COMIDA, ATÉ QUE EU CHEGUEI LONGE', 'a 1ª mixtape · 2009', 'pra', 430, size=46)]),
 (6, 1, 'img:L2_24', None, [num(20, 'vinte', 200, pre='+', suf=' FAIXAS', size=170), pills([('DJ NYACK', 'nyack'), ('SLIM RIMOGRAFIA', 'slim'), ('PROJETO NAVE', 'projeto')], 420), stamp('CASEIRA', 'caseira', 'R', 560)]),
 (6, 2, 'img:L2_25', None, [num(2, 'dois', 200, 'L', pre='R$ ', suf=' · FÃ', size=150), num(10, 'dez', 200, 'R', pre='R$ ', suf=' · LOJA', size=150), mono('NO METRÔ, EMBALADO EM PAPEL', 'metrô', 420)]),
 (6, 3, B('old cd shop shelf discs'), None, [num(15, 'quinze', 200, pre='R$ ', size=170), card('ELE RECOLHE TODAS AS CÓPIAS', 'segundo a Rolling Stone', 'recolhe', 420), stamp('É REGRA', 'regra', 'R', 620)]),
 (6, 4, D, None, [pills([('SEXTA · 30', 'sexta'), ('SEGUNDA · 1.000', 'segunda'), ('AGOSTO DE 2009 · +3.000', 'agosto')], 200), num(3000, 'três', 560, pre='+', suf=' CÓPIAS', size=150)]),
 (6, 5, D, None, [num(10000, 'dez', 200, pre='+', suf=' NO 1º ANO', size=130), num(30000, 'trinta', 380, pre='+', suf=' EM 2012', size=130), stamp('PRA CIMA', 'cima', 'R', 650)]),
 (6, 6, B('empty bus interior at night'), None, [tag('LE MONDE DIPLOMATIQUE BRASIL', 'diplomatique', 170), card('O ÚLTIMO ÔNIBUS', 'do terminal Santana, fazendo conta da passagem', 'último', 250)]),
 # ===== 7 O laboratório =====
 (7, 0, 'img:L2_28', 'cor', [big('O LABORATÓRIO', 'ainda', 160, size=140, hi=['LABORATÓRIO']), card('LABORATÓRIO FANTASMA', 'Emicida e o irmão e cofundador · 2009', 'funda', 350), stamp('GIBI', 'gibi', 'R', 620)]),
 (7, 1, 'img:L2_29', None, [pills([('CAMISETAS', 'camisetas'), ('SELO', 'selo'), ('PRODUTORA', 'produtora'), ('MARCA DE ROUPA', 'roupa')], 170), lower('PRÉDIO DE 2 ANDARES', 'a 3 quarteirões do metrô Santana · 2011', 'prédio')]),
 (7, 2, 'img:L2_26', None, [num(4, 'quatro', 200, suf=' LIGAÇÕES', size=170), card('GRANDES GRAVADORAS', 'em 2009, segundo a Rolling Stone', 'gravadoras', 420), stamp('SEM INTERESSE', 'interesse', 'R', 640)]),
 (7, 3, B('highway at night from bus window'), None, [num(16, 'doze', 200, suf=' SHOWS POR MÊS', size=130, a=12), pills([('SÃO PAULO', 'são'), ('RIO DE JANEIRO', 'rio'), ('CURITIBA', 'curitiba')], 400)]),
 (7, 4, 'img:L2_27', None, [mono('2010', 'dois', 160), card('EMICÍDIO', '2ª mixtape · show esgotado uma semana antes', 'emicídio', 230), lower('NAQUELA NOITE', 'Criolo · Rael · Kamau · Flora Matos · Rincon Sapiência', 'criolo')]),
 (7, 5, 'img:L2_31', None, [card('FAÇA VOCÊ MESMO', 'a um ponto que a cena independente nunca tinha visto', 'faça', 200), pills([('A RUA', 'rua'), ('A PLANILHA', 'planilha')], 470), lower('DANIEL GANJAMAN', 'produtor, à VICE', 'daniel')]),
 # ===== 8 Coachella, abril de 2011 =====
 (8, 0, 'img:L2_32', 'up', [big('COACHELLA|ABRIL DE 2011', 'abril', 160, size=120, hi=['COACHELLA']), mono('SUL DA CALIFÓRNIA', 'deserto', 430), card('1ª VIAGEM AOS EUA', 'e não é pra passear', 'primeira', 510)]),
 (8, 1, D, None, [tag('BILLBOARD BRASIL', 'billboard', 170), card('O 1º RAPPER BRASILEIRO NO COACHELLA', 'segundo a Billboard e a Nova Brasil', 'primeiro', 250), stamp('SEM ÁLBUM', 'álbum', 'R', 650)]),
 (8, 2, B('airport passport control queue'), None, [tag('BILLBOARD + VICE', 'billboard', 170), pills([('VÉSPERA · VISTO', 'visto'), ('LÁ · IMIGRAÇÃO', 'imigração')], 260), stamp('DEU CERTO', 'certo', 'R', 580)]),
 (8, 3, 'img:L2_34', None, [tag('ROLLING STONE', 'rolling', 170), card('BRASIL', 'show esgotado uma semana antes', 'brasil', 450, 'L'), card('CALIFÓRNIA', 'algumas dezenas de pessoas', 'califórnia', 450, 'R')]),
 (8, 4, B('festival crowd sunset desert palm trees'), None, [tag('VICE', 'vice', 170), card('A PAIXÃO NÃO SE PERDE NA TRADUÇÃO', 'sobre o freestyle improvisado, por lá', 'paixão', 250, size=62), stamp('FREESTYLE', 'freestyle', 'R', 620)]),
 (8, 5, D, None, [num(5, 'cinco', 180, suf=' ANOS', size=150), pills([('2006 · METRÔ SANTA CRUZ', 'santa'), ('2011 · CALIFÓRNIA', 'califórnia')], 380), stamp('NEGÓCIO', 'negócio', 'R', 660)]),
 # ===== 9 O nome de batalha vira marca =====
 (9, 0, D, 'whip', [big('O NOME VIRA|MARCA', 'dois', 150, size=110, hi=['MARCA']), tag('ISTOÉ DINHEIRO', 'istoé', 400), card('O RAPPER EMPRESÁRIO', 'R$ 1,4 milhão em 2012 · +400% ao ano', 'rapper', 490)]),
 (9, 1, 'img:L2_30', None, [num(10, 'dez', 180, suf=' FUNCIONÁRIOS', size=130), pills([('SELO', 'selo'), ('AGENCIAMENTO', 'agenciamento'), ('REDES SOCIAIS', 'redes'), ('LOJA ON-LINE', 'loja')], 360)]),
 (9, 2, B('clothing store rack hoodies minimal'), None, [card('NA BATALHA', 'um aviso pro adversário', 'batalha', 170), big('NA LOJA,|VIRA MARCA', 'loja', 400, size=120, hi=['MARCA'])]),
 (9, 3, B('video game controller dark room'), None, [tag('ISTOÉ DINHEIRO', 'istoé', 170), pills([('UM PROCESSADOR', 'processador'), ('MÚSICA PRA UM JOGO', 'jogo')], 250), big('FECHA|CONTRATO', 'contrato', 510, size=120, hi=['CONTRATO'])]),
 (9, 4, 'img:L2_36', None, [mono('2013', 'dois', 160), card('O GLORIOSO RETORNO DE QUEM NUNCA ESTEVE AQUI', 'o 1º álbum de estúdio', 'glorioso', 230, size=56), pills([('2 MIXTAPES + 2 EPS', 'mixtapes'), ('SELO PRÓPRIO', 'selo')], 500)]),
 (9, 5, 'img:L2_35', None, [tag('SANTA CRUZ CONTINUA', 'santa', 170), pills([('ESTÚDIO', 'estúdio'), ('LOJA', 'loja'), ('FUNCIONÁRIOS', 'funcionários'), ('TURNÊ', 'turnê')], 250), stamp('MUDOU', 'mudou', 'R', 650)]),
 # ===== 10 O samurai na passarela =====
 (10, 0, 'img:L2_39', 'flash', [big('O SAMURAI|NA PASSARELA', 'segunda', 160, size=120, hi=['SAMURAI']), tag('ROLLING STONE', 'rolling', 430), card('A LAB ESTREIA NO SPFW', '24/10/2016 · Ibirapuera · 2º dia', 'estreia', 510)]),
 (10, 1, B('fashion runway model black clothes'), None, [pills([('PRETO', 'preto'), ('BRANCO', 'branco'), ('VERMELHO', 'vermelho')], 180), big('YASUKE', 'yasuke', 540, size=150, hi=['YASUKE']), lower('JOÃO PIMENTA', 'estilista', 'joão')]),
 (10, 2, 'img:L2_38', None, [big('QUEM FOI|YASUKE?', 'quem', 160, size=120, hi=['YASUKE']), pills([('1579 · CHEGA AO JAPÃO', 'japão'), ('1581 · SERVE A ODA NOBUNAGA', 'oda')], 430), tag('O SAMURAI AFRICANO', 'samurai', 690)]),
 (10, 3, 'img:L2_7', None, [tag('O CÓDIGO DOS SAMURAIS', 'código', 170), card('DO ANTEBRAÇO À PASSARELA', 'em 2016, na maior semana de moda do país', 'samurai', 250), big('3ª PROMESSA', 'terceira', 580, size=120, hi=['3ª'])]),
 (10, 4, B('diverse models fashion show backstage'), None, [pills([('PLUS SIZE', 'plus'), ('CARECAS', 'carecas'), ('BLACK POWER', 'black'), ('VITILIGO', 'vitiligo')], 180), tag('VICE · TAMANHO 60 OU MAIS', 'vice', 200, 'R'), lower('SEU JORGE', 'também desfila', 'jorge')]),
 (10, 5, 'img:L2_41', None, [pills([('CRIOLO', 'criolo'), ('RASHID', 'rashid'), ('RAEL', 'rael')], 180), card('“ESTAMOS FAZENDO HISTÓRIA”', 'Emicida, no fim do desfile', 'estamos', 530, size=62)]),
 (10, 6, D, None, [pills([('APELIDO NA RINHA', 'aviso'), ('SIGLA', 'sigla'), ('SELO · 2009', 'selo'), ('SEMANA DE MODA · 2016', 'semana')], 160), big('O MESMO|APELIDO', 'mesmo', 600, size=100, hi=['APELIDO'])]),
 # ===== 11 Vinte anos depois, de volta à roda =====
 (11, 0, 'img:L2_1', 'iris', [big('20 ANOS|DEPOIS', 'dois', 160, size=140, hi=['20']), tag('CARTACAPITAL', 'cartacapital', 455), card('O BERÇO DE EMICIDA E RASHID', 'a Batalha do Santa Cruz faz 20 anos', 'berço', 530, size=62)]),
 (11, 1, B('concert stage lights crowd hands up'), None, [mono('30/04/2026 · SÃO PAULO', 'trinta', 160), card('RACIONAL MCMV', 'a turnê estreia com casa cheia', 'racional', 230), card('OS TRÊS TEMORES', 'Emicida, Rashid e Projota · quase 20 anos de amizade', 'temores', 450)]),
 (11, 2, 'img:L2_42', None, [tag('BILLBOARD BRASIL', 'vinte', 170), card('BATALHA DA ALDEIA: 10 ANOS', '29/08/2026 · Vale do Anhangabaú', 'aldeia', 250), num(516000, 'quinhentas', 550, suf=' PESSOAS', size=150)]),
 (11, 3, 'img:L2_43', None, [num(20, 'vinte', 180, suf=' ANOS DEPOIS', size=130), pills([('2006 · RODA SEM PATROCÍNIO', 'patrocínio'), ('2026 · CENTRO DA CIDADE', 'centro')], 370)]),
 (11, 4, B('golden award trophy stage lights'), None, [mono('NOVEMBRO · 2026', 'novembro', 160), card('GRAMMY LATINO', 'Melhor Álbum de Música Urbana em Língua Portuguesa', 'grammy', 230), card('EMICIDA RACIONAL VOL. 2', 'Mesmas Cores e Mesmos Valores', 'racional', 490, size=56)]),
 (11, 5, 'img:L2_47', None, [tag('BRASIL DE FATO', 'brasil', 170), card('EMICIDA NO CONGRESSO DAS BATALHAS', '19/11 · embaixo do Viaduto Santa Tereza, em BH', 'congresso', 250), notif('Emicida', '“14 anos depois, de volta ao solo sagrado do freestyle”', 'quatorze', 650)]),
 (11, 6, B('three friends walking city street night'), None, [mono('25/11/2026', 'vinte', 160), card('OURO, MIRRA E INCENSO', 'clipe de Rashid com Emicida e Projota · 20 anos do Santa Cruz', 'ouro', 230), big('SANTA CRUZ', 'taí', 520, size=150, hi=['SANTA', 'CRUZ'])]),
 (11, 7, 'img:L2_11', None, [tag('1ª PROMESSA', 'promessas', 160), big('DO GIBI AO|MC MAIS TEMIDO', 'gibi', 230, size=120, hi=['TEMIDO']), pills([('SANTA CRUZ', 'santa'), ('RINHA', 'rinha'), ('LIGA', 'liga')], 510)]),
 (11, 8, 'img:L2_45', None, [tag('2ª PROMESSA', 'por', 160), card('MAIS LONGE, DO PRÓPRIO JEITO', 'selo próprio e preço de fã', 'próprio', 230), tag('3ª PROMESSA · YASUKE', 'yasuke', 540)]),
 (11, 9, 'img:L2_2', None, [card('“A GENTE CANTAVA SOBRE UMA CONFIANÇA QUE NEM TINHA”', 'a frase do começo', 'gente', 200, size=62), num(300, 'trezentos', 560, suf=' ENVELOPES', size=150)]),
 (11, 10, 'img:L2_45', None, [big('LARGAR A RODA|OU VOLTAR?', 'largar', 160, size=120, hi=['VOLTAR']), pills([('A) LARGAR PRA CRESCER', 'crescer'), ('B) SEMPRE VOLTAR', 'sempre')], 430), notif('Escreve aí', 'nos comentários', 'escreve', 660)]),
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
        if cx: assert kind == 'img' and nm in cx, (cp, 'fundo não segue a tag CODEX', cx, c['bg'])
        elif bk: assert c['bg'] in bk, (cp, 'fundo não segue a tag BANCO', bk, c['bg'])
        else: assert c['bg'] == 'dados', (cp, 'sem CODEX/BANCO deveria ser dados')
        for e in c['els']:
            txt = ' '.join(str(e.get(k, '')) for k in ('t', 's')) + ' '.join(it[0] for it in e.get('items', []))
            assert 'FIÓTI' not in txt.upper() and 'EVANDRO' not in txt.upper(), (cp, 'Evandro só como irmão e cofundador')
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
