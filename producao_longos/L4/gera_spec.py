"""Gera e valida /home/claude/longos2/L4/spec.json (L4 · Criolo e as 500 cópias), seguindo SPEC_GUIA_H.md."""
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
# ---------- tabela: (c, p, bg, tr|None, [els]) ----------
TAB = [
 # ===== 0 Abertura =====
 (0, 0, 'img:L4_1', None, [mono('2006', 'dois', 160), big('SÓ 500|CÓPIAS', 'quinhentas', 230, size=150, hi=['500'])]),
 (0, 1, D, None, [mono('5 ANOS DEPOIS', 'cinco', 170), num(3, 'três', 240, suf=' TROFÉUS', size=190), stamp('O ÚLTIMO', 'último', 'R', 600)]),
 (0, 2, D, None, [big('3 NÚMEROS', 'números', 150, size=110), pills([('500 CÓPIAS · 2006', 'quinhentas'), ('3 PRÊMIOS VMB · 2011', 'prêmios'), ('GRAMMY LATINO · 2026', 'grammy')], 320)]),
 (0, 3, 'vid:lg_L4_12', None, [tag('TRIBUNA DE MINAS · 2016', 'jornal', 200), card('SÓ 500 CÓPIAS', 'a estreia do rapper, segundo o jornal de Juiz de Fora', 'tiragem', 280)]),
 (0, 4, 'img:L4_2', None, [pills([('PALCO COM CAETANO', 'palco'), ('DESPEDIDA → COMEÇO', 'despedida'), ('E AS 500 CÓPIAS?', 'aquelas')], 300, 'R')]),
 (0, 5, 'img:L4_9', None, [big('GUARDA ESSE|NÚMERO', 'guarda', 160, size=110), num(500, 'quinhentas', 420, size=190)]),
 (0, 6, 'vid:lg_L4_8', None, [big('CRIOLO', 'criolo', 280, size=150), mono('SÃO PAULO · ZONA SUL', 'são', 460)]),
 # ===== 1 Grajaú, fim dos anos oitenta =====
 (1, 0, 'img:L4_3', 'iris', [big('GRAJAÚ|FIM DOS ANOS 80', 'mil', 160, size=120, hi=['GRAJAÚ']), tag('DISTRITO MAIS POPULOSO DE SP', 'populoso', 440), lower('KLEBER GOMES', 'nasce em São Paulo · 1975', 'kleber')]),
 (1, 1, 'img:L4_5', None, [tag('SESC', 'sesc', 170), pills([('NAT KING COLE', 'nat'), ('LUIZ GONZAGA', 'luiz'), ('RAUL SEIXAS', 'raul')], 250)]),
 (1, 2, D, None, [tag('PORTAL UAI', 'uai', 170), card('SEU CLEON', 'o pai · apaixonado por Martinho da Vila', 'cleon', 250), stamp('SAMBA', 'samba', 'R', 600)]),
 (1, 3, 'img:L4_4', None, [pills([('FILOSOFIA', 'filosofia'), ('PEDAGOGIA', 'pedagogia'), ('PÓS-GRADUAÇÃO', 'pós')], 220), lower('DONA MARIA VILANI', 'do Ceará para São Paulo', 'maria')]),
 (1, 4, 'img:L4_7', None, [big('MÃE E FILHO|NO ENSINO MÉDIO', 'mãe', 200, size=110), card('O CONVITE', 'foi o filho quem chamou a mãe', 'convidou', 470)]),
 (1, 5, D, None, [card('CAPS', 'arte e promoção social no Grajaú', 'funda', 190), tag('BILLBOARD · 2025', 'billboard', 430), card('UM LIVRO', 'mãe e filho, juntos', 'livro', 510)]),
 (1, 6, D, None, [num(23, 'vinte', 230, 'L', suf=' ANOS', size=170), num(37, 'trinta', 230, 'R', suf=' ANOS', size=170), stamp('ANOS 80', 'oitenta', 'L', 580)]),
 (1, 7, 'img:L4_6', None, [mono('SÃO PAULO · FIM DOS ANOS 80', 'nessa', 160), pills([('FITA GRAVADA', 'fita'), ('BAILE', 'baile'), ('CADERNO DE RIMA', 'caderno')], 230)]),
 (1, 8, 'vid:lg_L4_1', None, [big('RAP NÃO PAGA|AS CONTAS', 'rap', 150, size=100), pills([('EMPACOTADOR', 'empacotador'), ('REPOSITOR', 'repositor'), ('HOMEM-PLACA', 'homem'), ('VENDEDOR DE COCADA', 'cocada')], 375)]),
 (1, 9, 'img:L4_7', None, [num(13, 'treze', 200, 'R', suf=' ANOS', size=170), card('EDUCADOR SOCIAL', 'professor de crianças e adolescentes', 'professor', 410, 'R'), tag('FALTA DE DINHEIRO', 'falta', 660, 'R')]),
 (1, 10, 'img:L4_8', None, [big('CRIOLO|DOIDO', 'criolo', 200, size=150, hi=['DOIDO']), stamp('VAI SUMIR', 'sumir', 'R', 540)]),
 # ===== 2 Quinhentas cópias =====
 (2, 0, 'vid:lg_L4_13', 'flash', [big('QUINHENTAS|CÓPIAS', 'dois', 160, size=130), mono('2002', 'segundo', 440), card('SEM GRAVADORA', 'independente, gravando aos poucos', 'gravadora', 510)]),
 (2, 1, D, None, [card('AINDA HÁ TEMPO', 'o disco de estreia · 2006', 'ainda', 190), num(22, 'vinte', 430, suf=' FAIXAS', size=170), tag('+ DE 1 HORA DE MÚSICA', 'hora', 640)]),
 (2, 2, D, None, [tag('ESTADO DE MINAS · 2016', 'estado', 200), card('TRABALHO DE TODA UMA VIDA', 'Criolo, sobre a estreia', 'trabalho', 280)]),
 (2, 3, 'vid:lg_L4_11', None, [num(500, 'quinhentas', 200, suf=' CÓPIAS', size=170), pills([('ESTADO DE MINAS', 'estado'), ('TRIBUNA DE MINAS', 'tribuna'), ('BANDCAMP OFICIAL', 'bandcamp')], 420)]),
 (2, 4, 'img:L4_1', None, [big('500 CÓPIAS|EM POUCAS|CAIXAS', 'quinhentas', 180, size=130, hi=['500'])]),
 (2, 5, 'img:L4_11', None, [tag('TRIBUNA DE MINAS', 'tribuna', 170), card('INTERNET · 2006', 'ajudava, mas não chegava igual para todo mundo', 'internet', 250)]),
 (2, 6, 'img:L4_12', None, [big('AS FONTES|NÃO DETALHAM', 'fontes', 200, 'R', size=120), stamp('RESULTADO', 'resultado', 'R', 600)]),
 (2, 7, 'img:L4_9', None, [stamp('ESGOTADO', 'esgotam', 'L', 290), tag('VICE · 2010', 'vice', 400), card('FAVORITO', 'dos fãs de hip-hop', 'favoritos', 480)]),
 (2, 8, 'img:L4_34', None, [tag('TRIBUNA DE MINAS', 'tribuna', 170), big('AS MASTERS|SE PERDEM', 'masters', 250, size=130, hi=['PERDEM']), card('UM PEDAÇO RARO', 'quem tinha uma das 500 cópias', 'raro', 540)]),
 (2, 9, 'vid:lg_L4_2', None, [tag('CRIOLO DOIDO', 'criolo', 200), big('VAI MUDAR|A CENA DE SP', 'mudar', 270, size=130)]),
 # ===== 3 A Rinha =====
 (3, 0, 'img:L4_14', 'whip', [mono('2006', 'dois', 150), big('A RINHA', 'também', 210, size=150, hi=['RINHA']), card('RINHA DOS MCS', 'Criolo e DJ Dan Dan criam a batalha', 'rinha', 420)]),
 (3, 1, 'img:L4_17', None, [pills([('UMA RODA', 'roda'), ('UM DJ', 'dj'), ('DOIS MCS', 'dois'), ('RIMA DE IMPROVISO', 'improviso')], 220)]),
 (3, 2, 'img:L4_16', None, [pills([('DJ', 'tocando'), ('DANÇA', 'dança'), ('GRAFITE', 'grafite')], 200), tag('VICE · 2010', 'vice', 200, 'R'), card('UMA DAS PRINCIPAIS', 'batalhas de freestyle do país', 'principais', 280, 'R')]),
 (3, 3, D, None, [tag('ROLLING STONE', 'rolling', 170), card('EMICIDA', 'lançado pela Rinha dos MCs', 'emicida', 250), mono('NA NOITE DOS 3 TROFÉUS', 'noite', 480)]),
 (3, 4, 'vid:lg_L4_14', None, [pills([('2016', 'dezesseis'), ('2026', 'vinte')], 300), lower('DJ DAN DAN', 'nos shows e discos de Criolo', 'dan')]),
 (3, 5, D, None, [tag('ROLLING STONE · 2015', 'pula', 170), num(9, 'nove', 240, suf=' ANOS DE RINHA', size=150), card('ENTRADA GRATUITA', 'Centro Cultural da Juventude · zona norte', 'entrada', 450)]),
 (3, 6, 'img:L4_14', None, [mono('FIM DE 2010', 'agora', 160, 'R'), pills([('DVD LIVE IN SP', 'dvd'), ('UMA BATALHA', 'batalha'), ('DISCO ESGOTADO', 'esgotou'), ('+20 ANOS DE RAP', 'vinte')], 230, 'R')]),
 (3, 7, 'img:L4_18', None, [big('PENSANDO|EM PARAR', 'pensando', 260, size=140, hi=['PARAR'])]),
 # ===== 4 O disco de despedida =====
 (4, 0, 'img:L4_18', 'cor', [big('O DISCO DE|DESPEDIDA', 'esse', 160, 'R', size=130, hi=['DESPEDIDA']), tag('ROLLING STONE · 2012', 'rolling', 450, 'R'), card('COMPOR, SIM', 'cantar deixaria de ser o centro da vida', 'compondo', 520, 'R')]),
 (4, 1, D, None, [tag('ROLLING STONE · 2014', 'rolling', 170), card('UM MUITO OBRIGADO', 'aos fãs · uma despedida definitiva', 'muito', 250), stamp('DESPEDIDA', 'despedida', 'R', 620)]),
 (4, 2, 'img:L4_19', None, [tag('BILLBOARD', 'billboard', 170), big('ÚLTIMA|TENTATIVA', 'última', 240, size=130, hi=['ÚLTIMA']), mono('ESTÚDIO IMPROVISADO', 'improvisado', 530)]),
 (4, 3, 'vid:lg_L4_3', None, [card('UM REGISTRO', 'para ele e para a família', 'registro', 200), big('ÁLBUM DE|FAMÍLIA', 'álbum', 470, size=120)]),
 (4, 4, 'img:L4_20', None, [card('MARCELO CABRAL', 'contrabaixista', 'marcelo', 200), card('DANIEL GANJAMAN', 'produtor, vindo do grupo Instituto', 'daniel', 430)]),
 (4, 5, D, None, [pills([('GANJAMAN', 'ganjaman'), ('CABRAL', 'cabral')], 190), num(15, 'quinze', 430, suf=' ANOS DEPOIS', size=150), stamp('NO PALCO', 'palco', 'R', 300)]),
 (4, 6, 'img:L4_21', None, [pills([('SAMBA', 'samba'), ('AFROBEAT', 'afrobeat'), ('BOLERO', 'bolero'), ('SOUL COM CORDAS', 'soul')], 180), lower('PARTICIPAÇÕES', 'Kiko Dinucci · Rodrigo Campos · Thiago França · Juçara Marçal', 'kiko')]),
 (4, 7, 'img:L4_22', None, [num(10, 'dez', 200, suf=' FAIXAS', size=170), card('NÓ NA ORELHA', 'o disco que era para ser despedida', 'nó', 430)]),
 (4, 8, 'img:L4_8', None, [mono('2011', 'dois', 170, 'R'), tag('SOUNDS AND COLOURS', 'sounds', 240, 'R'), big('O DOIDO|FICOU|PARA TRÁS', 'ficou', 330, 'R', size=120, hi=['DOIDO'])]),
 (4, 9, 'img:L4_26', None, [card('NÃO EXISTE AMOR EM SP', 'divulgada na internet durante a produção', 'existe', 200), tag('FOLHA DE PERNAMBUCO', 'folha', 500), mono('EM 1ª MÃO NO ESTADÃO', 'estadão', 580)]),
 (4, 10, 'vid:lg_L4_4', None, [pills([('OBRA', 'obra'), ('ESCOMBRO DO METRÔ', 'escombro'), ('CAMELÔ', 'camelô'), ('CARTAZ DE PROPAGANDA', 'cartaz')], 180), mono('LARGO DA BATATA', 'largo', 620), lower('GRAJAÚ → OSASCO', 'o trajeto de trem', 'trem')]),
 (4, 11, 'img:L4_23', None, [big('O OPOSTO|DE 500|CÓPIAS', 'oposto', 200, size=130, hi=['500'])]),
 # ===== 5 Abril de dois mil e onze: de graça =====
 (5, 0, D, 'iris', [big('25 DE ABRIL:|DE GRAÇA', 'vinte', 160, size=130, hi=['GRAÇA']), tag('SOUNDS AND COLOURS', 'sounds', 470), card('NÓ NA ORELHA NO AR', 'download de graça no site do artista', 'avisa', 540)]),
 (5, 1, D, None, [card('2006', '500 cópias prensadas', 'lá', 240, 'L'), card('2011', 'sem limite de cópias', 'aqui', 240, 'R'), mono('UM COMPUTADOR + UMA CONEXÃO', 'computador', 560)]),
 (5, 2, 'vid:lg_L4_17', None, [mono('2011 · MADRUGADA', 'notebook', 170), big('A PORTA|DE ENTRADA', 'porta', 240, size=130)]),
 (5, 3, 'vid:lg_L4_5', None, [tag('ROLLING STONE · JUNHO', 'rolling', 170), pills([('CD', 'cd'), ('VINIL', 'vinil')], 250), card('GRÁTIS E NA LOJA', 'ao mesmo tempo', 'loja', 500)]),
 (5, 4, 'img:L4_24', None, [stamp('ESGOTADO', 'esgotam', 'L', 290), mono('EM POUCAS HORAS', 'poucas', 400), card('DATA EXTRA', 'esgota também', 'extra', 480)]),
 (5, 5, 'img:L4_25', None, [big('SHOW NA RUA', 'show', 180, size=130), card('GRÁTIS', 'com os DJs Mr. Brown e Dan Dan', 'gratuito', 370), lower('PRAÇA VICTOR CIVITA', 'Pinheiros · 11/06/2011 · das 17h às 19h', 'praça')]),
 (5, 6, 'vid:lg_L4_6', None, [card('ROCK GOL', 'torneio de futebol entre artistas da MTV', 'rock', 200), stamp('CAPITÃO', 'capitão', 'R', 560)]),
 (5, 7, 'img:L4_36', None, [tag('ROLLING STONE', 'disse', 190), card('“NUNCA FIZ MÚSICA PENSANDO NO FINANCEIRO”', 'Criolo', 'nunca', 270, size=62)]),
 (5, 8, D, None, [tag('JORNAL DO BRASIL · 26/08/2011', 'jornal', 160), card('O GRANDE INDICADO', 'Criolo no VMB 2011', 'grande', 230), num(5, 'cinco', 470, suf=' CATEGORIAS', size=150)]),
 (5, 9, 'img:L4_27', None, [big('INDICAÇÃO|NÃO É TROFÉU', 'indicação', 220, size=120, hi=['TROFÉU']), stamp('SURPRESA', 'surpresa', 'L', 600)]),
 # ===== 6 Vinte de outubro: três troféus =====
 (6, 0, 'vid:lg_L4_19', 'glitch', [big('20 DE OUTUBRO|3 TROFÉUS', 'vinte', 160, size=120, hi=['3', 'TROFÉUS']), mono('QUINTA · 22H · ESTÚDIOS QUANTA', 'quinta', 430), card('VMB 2011', '17ª edição', 'décima', 500)]),
 (6, 1, D, None, [tag('ROLLING STONE', 'rolling', 170), card('ACADEMIA VMB', 'o júri das categorias principais', 'academia', 240), num(104, 'cento', 480, suf=' JURADOS', size=170)]),
 (6, 2, 'img:L4_27', None, [stamp('TROFÉU 1', 'primeiro', 'R', 300), card('MÚSICA DO ANO', 'Não Existe Amor em SP', 'música', 230), tag('DIÁRIO DO GRANDE ABC', 'diário', 470)]),
 (6, 3, D, None, [card('REVELAÇÃO', 'troféu 2', 'revelação', 180), stamp('IRONIA', 'ironia', 'R', 300), pills([('+20 ANOS DE ESTRADA', 'vinte'), ('500 CÓPIAS', 'quinhentas'), ('UMA BATALHA DE RIMA', 'batalha')], 420)]),
 (6, 4, 'img:L4_29', None, [mono('COM 2 TROFÉUS NA MÃO', 'dois', 170), tag('MV BILL CHAMA CRIOLO', 'bill', 240), lower('CAETANO VELOSO', 'no palco com Criolo', 'caetano')]),
 (6, 5, 'img:L4_29', None, [big('O AUTOR DE|SAMPA', 'autor', 200, 'R', size=130, hi=['SAMPA']), card('A MESMA CIDADE', 'Caetano canta o rapper do Grajaú', 'mesma', 470, 'R')]),
 (6, 6, D, None, [card('DISCO DO ANO', 'Nó na Orelha', 'disco', 230), stamp('TROFÉU 3', 'terceiro', 'R', 300), tag('ERA A DESPEDIDA', 'despedida', 470)]),
 (6, 7, D, None, [num(3, 'três', 200, suf=' DE 5', size=190), tag('VICE', 'vice', 450), card('3 PRÊMIOS NO VMB', 'a manchete, em inglês', 'manchete', 520)]),
 (6, 8, 'img:L4_28', None, [pills([('CLIPE DO ANO', 'clipe'), ('ARTISTA DO ANO', 'artista')], 220), card('COM O AMIGO', 'as 2 categorias que Criolo não levou', 'categorias', 460), lower('EMICIDA', 'sobe ao palco duas vezes', 'emicida')]),
 (6, 9, D, None, [tag('ROLLING STONE', 'rolling', 200), card('O HIP-HOP DE SP DÁ O TOM', '2 MCs da mesma batalha dividem os prêmios', 'hip', 280)]),
 (6, 10, 'vid:lg_L4_18', None, [mono('05/11/2011 · BELO HORIZONTE', 'cinco', 180), card('A VOLTA', 'aos palcos depois de 5 anos · portal Vermelho', 'volta', 260), lower('CHICO BUARQUE', 'estreia turnê nova', 'chico')]),
 (6, 11, D, None, [card('CÁLICE EM RAP', 'a versão de improviso de Criolo', 'versão', 190), tag('ROLLING STONE', 'rolling', 440), card('A GRANDE SURPRESA', 'Chico canta um trecho da versão', 'surpresa', 510)]),
 (6, 12, D, None, [tag('ESTADO DE MINAS · 2016', 'estado', 160), pills([('MILTON NASCIMENTO', 'milton'), ('CAETANO VELOSO', 'caetano'), ('CHICO BUARQUE', 'chico'), ('TOM ZÉ E NEY MATOGROSSO', 'tom')], 240), big('O RESPEITO', 'respeito', 300, 'R', size=130)]),
 (6, 13, 'img:L4_30', None, [card('MELHOR DISCO NACIONAL', '2011 · Rolling Stone', 'melhor', 190), mono('SESC · 2014', 'sesc', 440), num(15, 'quinze', 500, pre='+', suf=' PRÊMIOS', size=170)]),
 (6, 14, 'img:L4_19', None, [big('PARAR OU|CONTINUAR?', 'parar', 240, size=140, hi=['CONTINUAR'])]),
 # ===== 7 Depois do nó =====
 (7, 0, 'img:L4_31', 'up', [big('DEPOIS|DO NÓ', 'resposta', 160, size=140, hi=['NÓ']), num(11, 'onze', 460, pre='+', suf=' PAÍSES', size=150), lower('ROSKILDE · CENTRAL PARK', 'Dinamarca e Nova York · 2012', 'roskilde')]),
 (7, 1, 'vid:lg_L4_7', None, [tag('ROLLING STONE · 2012', 'disse', 200), big('SÓ É NOVIDADE|UMA VEZ', 'gente', 280, size=130, hi=['UMA', 'VEZ'])]),
 (7, 2, 'img:L4_35', None, [pills([('2013 · DUAS DE CINCO', 'duas'), ('2013 · CÓCCIX-ÊNCIA', 'cóccix')], 220), lower('ESTÚDIO EL ROCHA', 'São Paulo · 2014 · o terceiro disco', 'rocha')]),
 (7, 3, 'img:L4_10', None, [tag('ROLLING STONE · 2014', 'rolling', 170), card('APOSENTAR?', 'a ideia sai da cabeça, mas não desaparece', 'aposentar', 240), stamp('VIVO', 'vivo', 'R', 560)]),
 (7, 4, D, None, [tag('SESC SÃO PAULO', 'disco', 160), card('CONVOQUE SEU BUDA', '2014 · 10 músicas · Ganjaman e Cabral', 'convoque', 230), stamp('GRÁTIS', 'download', 'R', 620)]),
 (7, 5, 'vid:lg_L4_20', None, [big('O SAMBA|DO PAI', 'xodó', 170, size=130, hi=['SAMBA']), pills([('NÓ NA ORELHA → LINHA DE FRENTE', 'linha'), ('CONVOQUE SEU BUDA → FERMENTO PRA MASSA', 'fermento')], 470)]),
 (7, 6, D, None, [tag('ROLLING STONE', 'vinte', 170), card('ESPIRAL DE ILUSÃO', '28/04/2017 · 10 sambas inéditos', 'espiral', 240), mono('CAPA: ELIFAS ANDREATO', 'elifas', 500)]),
 (7, 7, 'img:L4_32', None, [tag('PORTAL UAI', 'uai', 160), stamp('APRENDIZ', 'aprendiz', 'L', 310), card('O BIG BEN DA MÚSICA BRASILEIRA', 'Criolo, sobre o samba', 'big', 430)]),
 (7, 8, 'img:L4_38', None, [pills([('PENSOU EM PARAR', 'parar'), ('FESTIVAL INTERNACIONAL', 'festival'), ('DISCO DE SAMBA', 'samba')], 240)]),
 (7, 9, 'img:L4_34', None, [big('FICOU PARA|TRÁS', 'ficou', 200, size=130), num(500, 'quinhentas', 470, suf=' CÓPIAS', size=170)]),
 # ===== 8 A volta para dois mil e seis =====
 (8, 0, 'img:L4_9', 'cor', [big('A VOLTA|PARA 2006', 'dois', 160, size=130, hi=['2006']), card('AINDA HÁ TEMPO', '10 anos · 2016', 'ainda', 440), tag('TRIBUNA + ESTADO DE MINAS', 'tribuna', 660)]),
 (8, 1, 'img:L4_34', None, [big('AS MASTERS|SE PERDERAM', 'masters', 220, 'R', size=120, hi=['PERDERAM']), tag('TRIBUNA DE MINAS', 'tribuna', 500, 'R')]),
 (8, 2, 'img:L4_35', None, [big('GRAVAR|DE NOVO', 'gravar', 160, size=120), num(8, 'oito', 420, suf=' MÚSICAS', size=150), lower('UM PRODUTOR POR FAIXA', 'Papatinho · Tropkillaz · Deryck Cabrera · Ganjaman e Cabral', 'papatinho')]),
 (8, 3, D, None, [tag('ROLLING STONE', 'rolling', 160), card('REDUZIDO, REGRAVADO E REFEITO', 'o resultado da regravação', 'reduzido', 230), mono('MENOS DA METADE DA DURAÇÃO', 'metade', 600)]),
 (8, 4, 'img:L4_15', None, [card('TÔ PRA VER', 'com participação do Rael', 'rael', 200), pills([('DJ DAN DAN', 'dan'), ('DJ MARCO', 'marco')], 440), stamp('A TURMA', 'turma', 'R', 560)]),
 # [8,5] e [8,6] trocam as imagens da tag (L4_36 ↔ L4_1): a fala do [8,6] diz "agora ela está vazia" (L4_36 é a caixa vazia)
 (8, 5, 'img:L4_1', None, [num(500, 'quinhentas', 180, suf=' CÓPIAS', size=150), mono('MAIO · 2016', 'maio', 380), stamp('GRÁTIS', 'download', 'R', 540)]),
 (8, 6, 'img:L4_36', None, [big('AGORA ELA|ESTÁ VAZIA', 'agora', 200, size=130, hi=['VAZIA']), card('SEM CAIXA', 'o disco não precisa mais dela', 'precisa', 480)]),
 (8, 7, 'img:L4_37', None, [mono('MINAS GERAIS · MAIO 2016', 'minas', 160), pills([('CRIOLO', 'criolo'), ('DAN DAN', 'dan'), ('DJ MARCO', 'marco'), ('GANJAMAN AO VIVO', 'ganjaman')], 230), lower('ALEXANDRE ÓRION', 'animações no painel de LED', 'alexandre')]),
 (8, 8, D, None, [tag('ESTADO DE MINAS · 2016', 'estado', 170), card('NINGUÉM DEVE SE AFASTAR DO PRÓPRIO SONHO', 'Criolo, sobre a turnê', 'ninguém', 250, size=62)]),
 (8, 9, 'img:L4_12', None, [mono('JANEIRO · 2017', 'janeiro', 160), num(9, 'nove', 220, suf=' FAIXAS', size=150), card('ENTRE OS MELHORES', 'hip-hop nacional de 2016 · Rolling Stone', 'melhores', 440)]),
 (8, 10, 'img:L4_38', None, [mono('2026', 'vinte', 160), big('AS DATAS|SE EMPILHAM', 'datas', 230, size=130)]),
 # ===== 9 Dois mil e vinte e seis: as três respostas =====
 (9, 0, D, 'iris', [big('2026: AS TRÊS|RESPOSTAS', 'em', 150, size=120, hi=['TRÊS']), tag('BILLBOARD · JUNHO 2025', 'billboard', 430), card('CRIOLO CINQUENTA', 'um agradecimento a quem estendeu a mão', 'cinquenta', 500)]),
 (9, 1, 'img:L4_39', None, [mono('13/09/2026 · SÃO PAULO', 'treze', 160), card('NÓ NA ORELHA NA ÍNTEGRA', 'direção artística de Ganjaman', 'íntegra', 230), lower('MEMORIAL DA AMÉRICA LATINA', 'Coala Festival', 'memorial')]),
 (9, 2, 'vid:lg_L4_21', None, [num(15, 'quinze', 160, suf=' ANOS', size=150), pills([('SALVADOR · NOV', 'salvador'), ('BELÉM · DEZ', 'belém'), ('2027: RIO, BH, CURITIBA', 'rio'), ('PORTO ALEGRE E SP', 'porto')], 360)]),
 (9, 3, 'img:L4_40', None, [mono('06/10/2026', 'seis', 160), card('TINY DESK BRASIL', 'estreia o episódio de Criolo', 'tiny', 230), lower('A BANDA', 'Ganjaman · Cabral · Dan Dan · Thiago França no sax', 'banda')]),
 (9, 4, D, None, [tag('ROLLING STONE', 'rolling', 180), card('“É COMO ME ESCUTAR PELA PRIMEIRA VEZ”', 'Criolo, sobre revisitar o disco', 'resumiu', 260, size=64)]),
 (9, 5, 'img:L4_33', None, [mono('12/11/2026 · LAS VEGAS', 'doze', 160), card('GRAMMY LATINO', 'melhor álbum de MPB e música afro portuguesa brasileira', 'vence', 230), lower('CRIOLO, AMARO E DINO', "com Amaro Freitas e Dino d'Santiago", 'pianista')]),
 (9, 6, D, None, [tag('DIÁRIO DE NOTÍCIAS · LISBOA', 'diário', 200), card('CELEBRAR A AMIZADE', 'a música tem o poder de cura', 'amizade', 280)]),
 (9, 7, D, None, [big('AS 3|RESPOSTAS', 'três', 250, size=150, hi=['3'])]),
 (9, 8, 'img:L4_14', None, [tag('1ª RESPOSTA', 'primeira', 160), big('PELO CAMINHO|DE BAIXO', 'caminho', 230, size=120), card('A RINHA', 'forma público e mantém Criolo na cena', 'rinha', 500)]),
 (9, 9, 'img:L4_22', None, [tag('2ª RESPOSTA', 'segunda', 160), big('DESPEDIDA|VIRA COMEÇO', 'despedida', 230, size=120, hi=['COMEÇO']), card('DE GRAÇA', 'chega a qualquer computador', 'graça', 500)]),
 (9, 10, 'img:L4_36', None, [tag('3ª RESPOSTA', 'terceira', 160), card('AS MÚSICAS FICARAM', 'regravadas em 2016, de graça', 'músicas', 230), num(20, 'completa', 470, suf=' ANOS', size=160)]),
 # ===== 10 O que ficou =====
 (10, 0, 'img:L4_1', 'flash', [big('O QUE|FICOU', 'lembra', 170, size=140), num(500, 'quinhentas', 480, size=200)]),
 (10, 1, 'img:L4_24', None, [pills([('2006 · 500 CÓPIAS', 'quinhentas'), ('2026 · DE GRAÇA NA INTERNET', 'graça'), ('2026 · PALCO DE FESTIVAL', 'festival')], 240)]),
 (10, 2, 'img:L4_8', None, [big('CRIOLO|DOIDO', 'doido', 200, size=150, hi=['DOIDO']), tag('PORTAL VERMELHO · 2011', 'vermelho', 520), stamp('ARQUIVO', 'arquivo', 'R', 540)]),
 (10, 3, 'img:L4_40', None, [big('A TURMA', 'turma', 160, size=120), pills([('DAN DAN · RINHA 2006', 'dan'), ('GANJAMAN E CABRAL', 'ganjaman')], 320), card('TODOS NO PALCO', '2026', 'todos', 570)]),
 (10, 4, 'img:L4_4', None, [card('DONA VILANI', 'o livro com o filho', 'vilani', 220), card('SEU CLEON', 'o samba virou disco inteiro', 'cleon', 470)]),
 (10, 5, 'vid:lg_L4_24', None, [tag('A MORAL', 'moral', 150), big('O REGISTRO|MAIS HONESTO', 'registro', 220, size=130, hi=['HONESTO'])]),
 (10, 6, D, None, [big('REGRAVAR SALVA|A OBRA?', 'pergunta', 160, size=110, hi=['OBRA?', 'OBRA']), pills([('A) SALVA A OBRA', 'salvando'), ('B) TROCA A HISTÓRIA', 'trocando')], 430), notif('Escreve o seu', 'nos comentários', 'escreve', 660)]),
 (10, 7, 'img:L4_9', None, [num(500, 'quinhentas', 230, suf=' CÓPIAS', size=170), card('MANDA ESSE VÍDEO', 'para quem guarda uma das 500', 'manda', 470)]),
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
