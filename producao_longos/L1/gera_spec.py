"""Gera e valida /home/claude/longos2/L1/spec.json (L1 · Racionais: 12 anos sem inéditas até voltar dentro de um jogo de luta), seguindo SPEC_GUIA_H.md."""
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
# GRÁFICO/FICHA/PRINT → dados; exceções só para nunca ter 3 fundos 'dados' seguidos (PRINT vira tag + card sobre imagem coerente):
EXC = {(8, 7): ('img:L1_32', 'PRINT entre FICHA+GRÁFICO e BANCO: 3º dados seguido'),
       (10, 1): ('img:L1_4', 'PRINT antes de 2 GRÁFICOS: 3 dados seguidos')}
# nada de prisão/polícia/GTA/Rockstar, marcas, plataformas ou letra de música na tela
PROIB = ['GTA', 'ROCKSTAR', 'PRISÃO', 'PRESÍDIO', 'CADEIA', 'POLÍCIA', 'POLICIA', 'SPOTIFY', 'NETFLIX', 'INSTAGRAM', 'YOUTUBE', 'GOOGLE',
         'C6', 'ONERPM', 'WIEDEN', 'PIXEL HUNTERS', 'DRUID', 'COMPANHIA DAS LETRAS', 'BACCARELLI']

TAB = [
 # ===== 0 O arco em um minuto =====
 (0, 0, 'img:L1_1', None, [big('12 ANOS|SEM INÉDITAS', 'doze', 180, size=140, hi=['12']), tag('DENTRO DE UM JOGO DE LUTA', 'jogo', 520), mono('DEZEMBRO · 2026', 'dezembro', 620)]),
 (0, 1, D, None, [num(12, 'doze', 170, suf=' ANOS', size=150), num(5, 'cinco', 350, suf=' FAIXAS', size=150), num(3, 'dias', 530, suf=' DIAS DE VANTAGEM', size=110)]),
 (0, 2, 'img:L1_5', None, [pills([('MANO BROWN', 'mano'), ('ICE BLUE', 'ice'), ('EDI ROCK', 'edi'), ('KL JAY', 'kl')], 170), stamp('DOUTOR', 'doutor', 'R', 620)]),
 (0, 3, 'img:L1_6', None, [pills([('12 ANOS SEM INÉDITAS', 'doze'), ('POR QUE UM JOGO DE LUTA?', 'jogo'), ('O QUE AS 5 FAIXAS CONTAM', 'cinco')], 220), mono('ÁLBUM PREVISTO · 2027', 'previsto', 600)]),
 (0, 4, D, None, [tag('ROLLING STONE · DEZ/2014', 'rolling', 170), card('UMA BRECHA PARA UMA CONTINUAÇÃO', 'Mano Brown, sobre o disco daquele ano', 'brecha', 250), num(12, 'doze', 570, size=170)]),
 (0, 5, 'img:L1_2', None, [big('A HISTÓRIA DOS|12 ANOS', 'história', 180, size=130, hi=['12']), mono('SÃO PAULO · 2014', 'são', 560)]),
 # ===== 1 2014: quinze faixas e uma porta aberta =====
 (1, 0, B('city lights night timelapse midnight'), 'iris', [big('2014: 15 FAIXAS|E UMA PORTA|ABERTA', 'vinte', 160, size=110, hi=['PORTA', 'ABERTA']), mono('25/11/2014 · MEIA-NOITE', 'meia', 540), card('CORES E VALORES', 'o 8º álbum de estúdio', 'cores', 600)]),
 (1, 1, D, None, [pills([('2002 · NADA COMO UM DIA APÓS O OUTRO DIA', 'nada'), ('2014 · CORES E VALORES', 'cores')], 200), num(12, 'doze', 450, suf=' ANOS', size=170)]),
 (1, 2, D, None, [num(15, 'quinze', 180, suf=' FAIXAS', size=150), num(35, 'trinta', 180, 'R', pre='~', suf=' MIN', size=150), card('R$ 9,99', 'o preço na venda de lançamento', 'nove', 420)]),
 (1, 3, 'img:L1_3', None, [mono('CAPÃO REDONDO · ZONA SUL DE SP', 'capão', 170), card('QUAD', 'um estúdio de Nova York · a mixagem', 'quad', 250), num(11, 'onze', 540, suf=' ANOS DEPOIS', size=110)]),
 (1, 4, B('subwoofer speaker bass vibration close up'), None, [tag('ROLLING STONE', 'revista', 170), pills([('GRAVES', 'graves'), ('VIRADAS', 'viradas'), ('EFEITOS', 'efeitos')], 250), lower('DJ CIA', 'um dos produtores dos beats', 'dj')]),
 (1, 5, 'img:L1_4', None, [num(30, 'trinta', 180, pre='+', suf=' MÚSICAS', size=150), pills([('ALGUMAS DESDE 2010', 'dez'), ('3 OU 4 FEITAS EM 2014', 'três')], 380), stamp('GUARDADO', 'guardado', 'R', 640)]),
 (1, 6, D, None, [card('CORES E VALORES', '25/11/2014 · 15 faixas · cerca de 35 minutos', 'porta', 170), big('UMA BRECHA PARA|UMA CONTINUAÇÃO', 'brecha', 400, size=110, hi=['CONTINUAÇÃO']), lower('EDI ROCK', 'o intervalo vai diminuir: de 3 meses a 1 ano', 'edi')]),
 (1, 7, 'img:L1_7', None, [mono('20/12/2014', 'vinte', 170), big('BEM MAIS DO QUE|3 MESES', 'bem', 260, size=120, hi=['MESES']), lower('ESPAÇO DAS AMÉRICAS', 'show de lançamento · Barra Funda', 'espaço')]),
 # ===== 2 2015–2016: a estrada e o disco solo =====
 (2, 0, D, 'flash', [big('A ESTRADA E O|DISCO SOLO', 'seis', 160, size=120, hi=['SOLO']), mono('06/03/2015 · TURNÊ NACIONAL', 'turnê', 440), card('SUMARÉ · 11/04', 'a estrada começa no interior paulista · convidado: Rincon Sapiência', 'sumaré', 520)]),
 (2, 1, 'img:L1_9', None, [pills([('CURITIBA', 'curitiba'), ('SOROCABA', 'sorocaba'), ('RIO DE JANEIRO', 'rio'), ('OSASCO', 'osasco')], 180), stamp('AO VIVO', 'vivo', 'R', 640)]),
 (2, 2, 'img:L1_10', None, [tag('UM DISCO SÓ DELE', 'disco', 170), num(5, 'cinco', 250, pre='+', suf=' ANOS', size=160), lower('MANO BROWN', 'produzindo havia pelo menos 5 anos', 'mano')]),
 (2, 3, D, None, [mono('09/12/2016', 'nove', 170), card('BOOGIE NAIPE', 'o 1º disco solo de Mano Brown', 'boogie', 240), pills([('FUNK', 'funk'), ('SOUL', 'soul'), ('DISCO MUSIC', 'music'), ('R&B', 'rb')], 180, 'R')]),
 (2, 4, 'img:L1_11', None, [num(22, 'vinte', 180, suf=' FAIXAS', size=150), pills([('LEON WARE', 'leon'), ('HYLDON', 'hyldon'), ('SEU JORGE', 'seu'), ('WILLIAM MAGALHÃES', 'william')], 360), tag('UM BAILE INTEIRO', 'baile', 170, 'R')]),
 (2, 5, B('vinyl record spinning turntable warm light'), None, [card('CORES E VALORES', 'curto e cheio de graves', 'curto', 200), card('BOOGIE NAIPE', 'longo, romântico, de soul', 'longo', 200, 'R'), stamp('NÃO PARA', 'para', 'L', 620)]),
 (2, 6, D, None, [big('2 NOMES', 'dois', 170, size=150, hi=['2']), pills([('SEU JORGE', 'seu'), ('WILLIAM MAGALHÃES', 'william')], 400), num(10, 'dez', 640, suf=' ANOS DEPOIS', size=110)]),
 # ===== 3 2018: o disco vira prova =====
 (3, 0, 'img:L1_12', 'whip', [big('O DISCO|VIRA PROVA', 'vinte', 160, size=140, hi=['PROVA']), mono('23/05/2018 · UNICAMP', 'unicamp', 480), card('LEITURA OBRIGATÓRIA', 'a lista de obras do vestibular de 2020', 'lista', 550)]),
 (3, 1, D, None, [tag('JORNAL DO BRASIL', 'doze', 170), card('UM DISCO NA LISTA DE OBRAS', 'Sobrevivendo no Inferno, de 1997, entre 12 obras', 'disco', 250), pills([('CAMÕES', 'camões'), ('MACHADO DE ASSIS', 'machado'), ('GUIMARÃES ROSA', 'guimarães'), ('CAROLINA MARIA DE JESUS', 'carolina')], 170, 'R')]),
 (3, 2, 'img:L1_13', None, [tag('ALMA PRETA', 'alma', 170), card('POESIA', 'o disco entra na categoria, ao lado de Camões e Ana Cristina Cesar', 'poesia', 250), stamp('É OBRA', 'obra', 'R', 620)]),
 (3, 3, D, None, [tag('SEGUNDO A ALMA PRETA', 'alma', 170), card('O 1º DISCO NA LISTA', 'o primeiro produto fonográfico nas leituras do vestibular da Unicamp', 'primeiro', 250), big('UM DISCO,|NÃO UM LIVRO', 'disco', 520, size=110, hi=['DISCO'])]),
 (3, 4, 'img:L1_14', None, [mono('31/10/2018', 'trinta', 170), card('SOBREVIVENDO NO INFERNO', 'as letras do disco em formato de livro', 'letras', 240), lower('ACAUAM OLIVEIRA', 'professor · autor do prefácio', 'acauam')]),
 (3, 5, 'img:L1_15', None, [pills([('2014 · DISCO NOVO', 'catorze'), ('2018 · PROVA E LIVRO', 'vestibular')], 200), big('O CATÁLOGO|TRABALHA|SOZINHO', 'catálogo', 430, size=120, hi=['SOZINHO'])]),
 (3, 6, B('university campus walkway morning students blurred'), None, [tag('UNICAMP', 'unicamp', 170), big('MAIS DUAS|VEZES', 'duas', 250, size=130, hi=['DUAS']), stamp('CERIMÔNIA', 'cerimônia', 'R', 620)]),
 # ===== 4 2019: três décadas na estrada =====
 (4, 0, 'img:L1_16', 'cor', [big('3 DÉCADAS|NA ESTRADA', 'abril', 160, size=130, hi=['3', 'DÉCADAS']), num(30, 'trinta', 460, suf=' ANOS DE CARREIRA', size=110), mono('O GRUPO SE FORMA EM 1988', 'novecentos', 610)]),
 (4, 1, D, None, [tag('JORNAL DO BRASIL', 'jornal', 170), pills([('BRASÍLIA', 'brasília'), ('RECIFE', 'recife'), ('SALVADOR', 'salvador'), ('BELO HORIZONTE', 'belo')], 250), card('SÃO PAULO · 12/10/2019', 'o último show, em casa', 'casa', 250, 'R')]),
 (4, 2, D, None, [tag('BRASIL DE FATO', 'brasil', 170), card('A VITÓRIA DO HIP-HOP NO BRASIL', 'a turnê comemora a expansão de uma cultura', 'vitória', 250), big('ANIVERSÁRIO|DE UMA CULTURA', 'cultura', 580, size=100, hi=['CULTURA'])]),
 (4, 3, 'img:L1_17', None, [mono('DESDE 2014', 'desde', 170), card('SÓ UM DVD', 'a ideia inicial das imagens', 'dvd', 240), lower('ELIANE DIAS', 'vai produzir o documentário do grupo', 'eliane')]),
 (4, 4, 'img:L1_16', None, [tag('BILLBOARD', 'billboard', 170), card('RACIONAIS 3 DÉCADAS', 'o DVD, gravado em São Paulo · lançado no fim de 2023', 'dvd', 250), num(17, 'dezessete', 540, suf=' ANOS DEPOIS', size=110)]),
 (4, 5, B('empty concert stage lights turning off'), None, [num(30, 'trinta', 180, suf=' ANOS', size=150), mono('ÚLTIMAS INÉDITAS · 2014', 'último', 360), big('CABE NUM|FONE DE OUVIDO', 'cabe', 450, size=110, hi=['FONE'])]),
 # ===== 5 2021–2022: microfone aberto e tela de cinema =====
 (5, 0, 'img:L1_18', 'glitch', [big('MICROFONE|ABERTO E TELA|DE CINEMA', 'dois', 160, size=120, hi=['MICROFONE', 'CINEMA']), mono('2021', 'dois', 560), stamp('SEM PALCO', 'palco', 'R', 620)]),
 (5, 1, 'img:L1_19', None, [mono('26/08/2021 · QUINTA-FEIRA', 'vinte', 170), card('MANO A MANO', 'um podcast de entrevistas apresentado por Mano Brown', 'mano', 240), lower('KAROL CONKÁ', 'a 1ª convidada', 'karol')]),
 (5, 2, D, None, [tag('ROLLING STONE', 'rolling', 170), card('OUVIR E SER OUVIDO', 'é como Brown vê o programa, segundo a revista', 'ouvir', 250), num(16, 'dezesseis', 520, suf=' EPISÓDIOS', size=130)]),
 (5, 3, D, None, [card('2º PODCAST MAIS OUVIDO', 'do Brasil, em 2021, segundo o Correio Braziliense', 'podcast', 170), mono('2ª TEMPORADA · MARÇO DE 2022', 'temporada', 500), num(80, 'oitenta', 580, pre='+', suf=' EPISÓDIOS', size=130)]),
 (5, 4, B('podcast microphone close up warm light studio'), None, [big('TODA|SEMANA', 'toda', 200, size=150, hi=['SEMANA']), tag('E NÃO É CANTANDO', 'cantando', 560), stamp('SEM DISCO', 'disco', 'R', 620)]),
 (5, 5, 'img:L1_21', None, [mono('31/10/2022 · CINEMATECA BRASILEIRA', 'trinta', 170), tag('46ª MOSTRA INTERNACIONAL DE CINEMA', 'mostra', 240), card('RACIONAIS: DAS RUAS DE SÃO PAULO PRO MUNDO', 'sessão única do documentário', 'documentário', 320, size=60)]),
 (5, 6, D, None, [num(116, 'cento', 170, suf=' MINUTOS', size=150), card('ENTREVISTAS + FITAS ANTIGAS', 'com os quatro · estreia em 16/11/2022', 'entrevistas', 380), lower('JULIANA VICENTE', 'direção do documentário', 'juliana')]),
 (5, 7, 'img:L1_22', None, [mono('SÃO PAULO · FIM DOS ANOS 80', 'fim', 170), pills([('ESTAÇÃO SÃO BENTO', 'bento'), ('RUA 24 DE MAIO', 'rua')], 240), stamp('DESSE CHÃO', 'chão', 'R', 620)]),
 (5, 8, 'img:L1_20', None, [mono('30/11/2022 · UNICAMP', 'trinta', 170), card("RACIONAIS MC'S NO PENSAMENTO SOCIAL BRASILEIRO", 'disciplina de graduação · aula aberta, ao vivo', 'pensamento', 240, size=60), stamp('ESGOTADOS', 'esgotam', 'R', 640)]),
 (5, 9, D, None, [tag('BILLBOARD', 'billboard', 170), pills([('2018 · PROVA', 'prova'), ('2022 · MATÉRIA DE FACULDADE', 'faculdade'), ('? · A PRÓXIMA VOLTA', 'próxima')], 250), lower('ICE BLUE · KL JAY · MANO BROWN', 'na aula aberta da Unicamp', 'ice')]),
 # ===== 6 2023: chuva, orquestra e dois doutorados =====
 (6, 0, 'img:L1_23', 'up', [big('CHUVA, ORQUESTRA|E 2 DOUTORADOS', 'dois', 160, size=110, hi=['CHUVA', 'DOUTORADOS']), mono('02/09/2023 · AUTÓDROMO DE INTERLAGOS', 'autódromo', 420), card('THE TOWN', '1ª noite · os Racionais encabeçam o palco The One', 'town', 490)]),
 (6, 1, 'img:L1_24', None, [card('ORQUESTRA SINFÔNICA HELIÓPOLIS', 'sobe ao palco com o grupo', 'orquestra', 170), tag('A 1ª DO MUNDO A SURGIR NUMA FAVELA', 'primeira', 460), pills([('RAP', 'rap'), ('CORDAS', 'cordas'), ('SOPROS', 'sopros')], 170, 'R')]),
 (6, 2, D, None, [tag('BILLBOARD BRASIL', 'billboard', 170), card('CHUVA CORTA A ORQUESTRA', 'as cordas saem antes do fim', 'corda', 250), stamp('TEMPESTADE', 'tempestade', 'R', 640)]),
 (6, 3, B('crowd concert rain night raincoats'), None, [tag('DIÁRIO DO PARÁ', 'diário', 170), card('PROVA DE RESISTÊNCIA', 'assim o jornal chama o show', 'resistência', 250), stamp('SEGUE', 'segue', 'R', 620)]),
 (6, 4, 'img:L1_25', None, [big('SUL DA BAHIA', 'bahia', 170, size=130, hi=['BAHIA']), mono('01/11/2023 · ITABUNA', 'itabuna', 330), card('DOUTOR HONORIS CAUSA', 'Mano Brown · Universidade Federal do Sul da Bahia', 'doutor', 400)]),
 (6, 5, 'img:L1_26', None, [pills([('LIDERANÇA NO HIP-HOP', 'liderança'), ('EXPRESSÃO DA PERIFERIA', 'expressão'), ('10 ANOS DA UNIVERSIDADE', 'dez')], 200), mono('APROVADO EM AGOSTO', 'agosto', 600)]),
 (6, 6, D, None, [tag('CNN BRASIL', 'vinte', 170), card('UNICAMP APROVA DOUTORADO DOS RACIONAIS', 'título coletivo · 28/11/2023', 'aprova', 250), pills([('1ºS INTELECTUAIS NEGROS', 'intelectuais'), ('1ºS MÚSICOS', 'músicos')], 560)]),
 (6, 7, D, None, [tag('BRASIL DE FATO', 'brasil', 170), pills([('2018 · PROVA', 'prova'), ('2022 · AULA', 'aula'), ('2023 · DOUTORADO', 'doutorado')], 250), mono('NASCE NUMA DISCIPLINA DE GRADUAÇÃO', 'disciplina', 620)]),
 (6, 8, B('empty auditorium seats golden light'), None, [num(2, 'dois', 180, suf=' TÍTULOS DE DOUTOR', size=110), big('MAIS DE|UM ANO', 'esperar', 420, size=120, hi=['ANO']), stamp('NENHUMA INÉDITA', 'nenhuma', 'R', 540)]),
 # ===== 7 2025–2026: a cerimônia e o anúncio =====
 (7, 0, B('recording studio mixing desk hands night'), 'whip', [big('A CERIMÔNIA|E O ANÚNCIO', 'dezoito', 160, size=120, hi=['ANÚNCIO']), mono('18/02/2025', 'fevereiro', 440), card('ANO DE DISCO NOVO', 'escreve o produtor DJ Cia, com fotos de estúdio', 'ano', 510)]),
 (7, 1, 'img:L1_28', None, [big('DOUTORES|HONORIS CAUSA', 'doutores', 170, size=120, hi=['DOUTORES']), stamp('JUNTOS', 'juntos', 'R', 620), lower('CENTRO DE CONVENÇÕES DA UNICAMP', 'Campinas · 06/03/2025', 'centro')]),
 (7, 2, D, None, [tag('FOLHAPRESS', 'folhapress', 170), card('“É MUITA REFLEXÃO”', 'Mano Brown, sobre receber o título de doutor', 'reflexão', 250), card('UM ACONTECIMENTO ESPIRITUAL', 'KL Jay, sobre o hip-hop', 'espiritual', 500)]),
 (7, 3, B('new york city skyline night aerial'), None, [mono('JULHO · 2025', 'julho', 170), big('GRAVANDO|EM NOVA YORK', 'gravando', 230, size=120, hi=['NOVA', 'YORK']), lower('BUSTA RHYMES', 'encontro no estúdio · sem parceria confirmada', 'busta')]),
 (7, 4, D, None, [card('QUAD · 2014', 'a mixagem de Cores e Valores', 'mixado', 200), card('QUAD · 2025', 'a live de Ice Blue', 'live', 200, 'R'), num(36, 'trinta', 480, suf=' FAIXAS INÉDITAS', size=110)]),
 (7, 5, D, None, [card('ÁLBUM NOVO', '36 faixas citadas por Ice Blue · previsão de 2025, na época', 'previsão', 170), pills([('CRIOLO', 'criolo'), ('SEU JORGE', 'seu'), ('ED MOTTA', 'ed'), ('DJONGA', 'djonga')], 170, 'R')]),
 (7, 6, 'img:L1_29', None, [big('SEM O ÁLBUM', 'sem', 170, size=120, hi=['ÁLBUM']), card('SOBREVIVENDO NO INFERNO', 'reedição em vinil · box limitado', 'reedição', 330), stamp('ESGOTA', 'esgota', 'R', 640)]),
 (7, 7, B('vinyl records crate digging hands'), None, [mono('11/12/2025', 'onze', 170), card('HOJE, UMA BÚSSOLA', 'pra novos artistas, dizem os Racionais sobre o disco de 2014', 'bússola', 240), lower('EMICIDA', 'disco de 10 faixas em homenagem a Cores e Valores', 'emicida')]),
 (7, 8, 'img:L1_30', None, [mono('23/05/2026 · PARQUE IBIRAPUERA', 'maio', 170), card('UMA DÉCADA DE BOOGIE NAIPE', 'Brown sobe ao palco com Rincon Sapiência', 'década', 240), stamp('DISCO NOVO', 'anunciado', 'R', 620)]),
 (7, 9, 'img:L1_27', None, [mono('11/12/2026', 'onze', 170), card('TERRADENINGUEM.COM', 'EP de 5 faixas · na terça seguinte, à meia-noite', 'terradeninguem', 240), lower('PAULO NASCIMENTO + MANO BROWN', 'direção do vídeo de 40 segundos', 'paulo')]),
 (7, 10, 'img:L1_31', None, [big('PARA OUVIR,|VAI SER PRECISO|LUTAR', 'ouvir', 200, size=130, hi=['LUTAR']), tag('EM OUTRO LUGAR', 'outro', 650)]),
 # ===== 8 12/12/2026: só quem joga ouve =====
 (8, 0, 'img:L1_32', 'flash', [big('SÓ QUEM JOGA|OUVE', 'doze', 160, size=130, hi=['JOGA']), mono('12/12/2026 · SÁBADO', 'sábado', 460), card('TERRA DE NINGUÉM', 'jogo de luta grátis, direto no navegador do computador ou do celular', 'terra', 530)]),
 (8, 1, D, None, [notif('Terra de Ninguém', 'jogo grátis no navegador · 12/12', 'modo', 170, 'L'), pills([('BASE', 'base'), ('CABELO', 'cabelo'), ('ROUPA', 'roupa'), ('APELIDO', 'apelido')], 340), stamp('SEM PAGAR', 'pagar', 'R', 620)]),
 (8, 2, 'img:L1_33', None, [tag('CENÁRIOS DA CAPITAL PAULISTA', 'capital', 170), pills([('KL JAY', 'kl'), ('ICE BLUE', 'ice'), ('EDI ROCK', 'edi')], 260)]),
 (8, 3, 'img:L1_34', None, [big('É VENCENDO|QUE VOCÊ OUVE', 'vencendo', 170, size=120, hi=['OUVE']), tag('DROPS DE JOGOS', 'drops', 460), pills([('ILUSÃO', 'ilusão'), ('HOMEM LIVRE', 'homem')], 540)]),
 (8, 4, 'img:L1_36', None, [tag('MODO BATALHA', 'batalha', 170), pills([('DJONGA', 'djonga'), ('DUQUESA', 'duquesa'), ('SEU JORGE', 'seu'), ('SHARYLAINE', 'sharylaine')], 250)]),
 (8, 5, D, None, [card('SHARYLAINE', 'pioneira do rap feminino em São Paulo', 'sharylaine', 170), mono('RAP GIRLS · 1ª MÚSICA EM 1986', 'girls', 430), num(40, 'quarenta', 510, suf=' ANOS DEPOIS', size=130)]),
 (8, 6, D, None, [big('PORRADÔMETRO', 'porradômetro', 170, size=130, hi=['PORRADÔMETRO']), tag('O RANKING DOS JOGADORES', 'ranqueia', 340), stamp('COMPETIÇÃO', 'competição', 'R', 620)]),
 (8, 7, 'img:L1_32', None, [tag('JAM GAMES', 'quem', 170), card('QUEM ESTÁ POR TRÁS DO JOGO', 'criação e desenvolvimento', 'criação', 250), pills([('AGÊNCIA + PRODUTORA DO GRUPO', 'agência'), ('DESENVOLVIMENTO EM PARCERIA', 'desenvolvimento')], 540)]),
 (8, 8, B('gamer hands controller close up neon light'), None, [tag('B9', 'b9', 170), card('OUVIR O EP ANTES DE TODO MUNDO', 'um game pra quem quiser, resume o site', 'antes', 250), pills([('SÁBADO → TERÇA', 'sábado'), ('O CAMINHO PASSA PELA LUTA', 'luta')], 560)]),
 (8, 9, B('arcade game screen neon glow'), None, [big('A ESTREIA|EM FASES', 'fases', 170, size=120, hi=['FASES']), pills([('QUEM JOGA MAIS, OUVE MAIS', 'joga'), ('QUEM CHEGA AO FIM, OUVE PRIMEIRO', 'chega')], 460)]),
 # ===== 9 15/12/2026: cinco faixas e três respostas =====
 (9, 0, 'img:L1_37', 'cor', [big('5 FAIXAS E|3 RESPOSTAS', 'terça', 160, size=130, hi=['5', '3']), mono('15/12/2026 · MEIA-NOITE', 'meia', 460), tag('NAS PLATAFORMAS DIGITAIS', 'plataformas', 530)]),
 (9, 1, D, None, [num(5, 'cinco', 170, 'R', suf=' FAIXAS', size=150), pills([('O CHEFE II', 'chefe'), ('TERRADENINGUEM.COM', 'terradeninguem'), ('ILUSÃO', 'ilusão'), ('HOMEM LIVRE', 'homem')], 170), card('O CHEFE I', 'Mano Brown, com Seu Jorge e Max de Castro', 'um', 600)]),
 (9, 2, D, None, [card('BOOGIE NAIPE · 2016', 'Seu Jorge e William Magalhães entre os convidados', 'lembra', 170), card('EP · 2026', 'Seu Jorge em 2 faixas · William Magalhães produz Homem Livre com o DJ Cia', 'seu', 170, 'R'), num(10, 'dez', 520, suf=' ANOS DEPOIS', size=130)]),
 (9, 3, B('woman singing microphone home studio night'), None, [num(200, 'duzentos', 180, pre='+', suf=' TAKES', size=150), mono('SOZINHA, EM CASA, DE MADRUGADA', 'sozinha', 360), lower('FLOR JORGE', 'cantora · filha de Seu Jorge', 'flor')]),
 (9, 4, 'img:L1_35', None, [tag('SBT NEWS', 'sbt', 170), card('PICO NA MADRUGADA DO LANÇAMENTO', 'o interesse pelo grupo sobe', 'pico', 250), mono('COM VIDEOCLIPES DE O CHEFE', 'videoclipes', 560)]),
 (9, 5, D, None, [big('1ª RESPOSTA', 'primeira', 160, size=110, hi=['1ª']), card('A OBRA NUNCA PAROU DE TRABALHAR', '12 anos sem inéditas, e o grupo segue no centro', 'obra', 310), pills([('VESTIBULAR', 'vestibular'), ('LIVRO', 'livro'), ('PODCAST', 'podcast'), ('DOCUMENTÁRIO', 'documentário')], 170, 'R')]),
 (9, 6, 'img:L1_6', None, [big('2ª RESPOSTA', 'segunda', 160, size=110, hi=['2ª']), card('A ESPERA VIROU DESAFIO', 'por que um jogo de luta', 'espera', 310), num(3, 'três', 610, suf=' DIAS ANTES', size=130)]),
 (9, 7, D, None, [big('3ª RESPOSTA', 'terceira', 160, size=110, hi=['3ª']), tag('SBT NEWS', 'sbt', 310), card('ÁLBUM EM ABRIL OU MAIO DE 2027', 'KL Jay, ao Estado de Minas · o EP é uma prévia', 'abril', 390)]),
 (9, 8, D, None, [card('PRÓXIMO ÁLBUM', 'previsão: abril–maio de 2027 · número de faixas não confirmado', 'álbum', 170), num(36, 'trinta', 430, suf=' FAIXAS?', size=150), stamp('SEM CONFIRMAÇÃO', 'confirmação', 'R', 620)]),
 # ===== 10 O que ficou =====
 (10, 0, 'img:L1_38', 'iris', [big('O QUE FICOU', 'hoje', 170, size=140, hi=['FICOU']), num(2, 'vírgula', 400, pre='+', suf=',9 BILHÕES', size=130), mono('DE VISUALIZAÇÕES NO CANAL DO GRUPO', 'visualizações', 550)]),
 (10, 1, 'img:L1_4', None, [tag('ROLLING STONE · 2014', 'lembra', 170), card('UMA BRECHA PARA UMA CONTINUAÇÃO', 'Brown, sobre Cores e Valores', 'brecha', 250), big('DEMOROU.|MAS VEIO.', 'demorou', 560, size=110, hi=['VEIO'])]),
 (10, 2, D, None, [pills([('2002 · NADA COMO UM DIA APÓS O OUTRO DIA', 'nada'), ('2014 · CORES E VALORES', 'cores'), ('2026 · EP NOVO', 'ep')], 170), big('DUAS VEZES O|MESMO INTERVALO', 'duas', 520, size=100, hi=['MESMO', 'INTERVALO']), num(12, 'doze', 600, 'R', suf=' + 12', size=130)]),
 (10, 3, D, None, [big('PLACAR FINAL', 'placar', 160, size=110, hi=['PLACAR']), pills([('15 FAIXAS · 2014', 'quinze'), ('22 FAIXAS · 2016', 'vinte'), ('1 VESTIBULAR', 'vestibular'), ('1 LIVRO', 'livro')], 320), pills([('+80 EPISÓDIOS', 'oitenta'), ('116 MINUTOS', 'cento'), ('2 DOUTORADOS', 'títulos'), ('1 JOGO · 5 FAIXAS', 'jogo')], 320, 'R')]),
 (10, 4, 'img:L1_2', None, [big('O SILÊNCIO|NÃO É AUSÊNCIA', 'silêncio', 200, size=120, hi=['SILÊNCIO']), tag('É A OBRA TRABALHANDO SOZINHA', 'obra', 500)]),
 (10, 5, 'img:L1_1', None, [big('APROXIMA OU|AFASTA?', 'aproxima', 170, size=120, hi=['AFASTA']), pills([('A) APROXIMA O FÃ', 'aproxima'), ('B) AFASTA QUEM SÓ QUERIA O PLAY', 'afasta')], 450), notif('Conta aqui', 'nos comentários', 'conta', 650)]),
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
