# esp_04 · Caderno do Rap #1 — o rap do Nordeste (notas de caderno, tom de crônica, nunca de aula)
import json, sys, re
sys.path.insert(0, '/home/claude/rv'); sys.path.insert(0, '/home/claude/rv/lote1b')
from mk import tts2, frases
X = [(r'Chico Science', 'Chico Sáiens'), (r'Jorge du Peixe', 'Jorge du Peixe'), (r'Legião Hip Hop', 'Legião Rip Róp'),
     (r'Faces do Subúrbio', 'Fêices do Subúrbio'), (r'Clã Nordestino', 'Clã Nordestino'), (r'Zeca Baleiro', 'Zéca Baleiro'),
     (r'RAPadura Xique-Chico', 'Rapadura Xique Chico'), (r'Don L\b', 'Dón Éle'), (r'Aïnouz', 'Ainúz'), (r'Costa a Costa', 'Cósta a Cósta'),
     (r'Caro Vapor', 'Cáro Vapor'), (r'Sapucaí', 'Sapucaí'), (r'manguebeat', 'mangue bíti'), (r'tréap', 'trép'),
     (r'\bbreak\b', 'brêic'), (r'Grémis', 'Grémi')]
def T(s):
    s = tts2(s)
    for a, b in X: s = re.sub(a, b, s)
    return s
# cada nota: (id, tipo, num, titulo, lugar, icone, fala, linhas{indice_frase: texto}, destaque (indice_frase, texto))
C = [
 ('abre', 'abre', None, 'O RAP DO NORDESTE', None, None,
  "Antes de criar o manguebeat, Chico Science dançava break. "
  "Hoje o caderno é sobre o rap do Nordeste: de Olinda a São Luís, de Fortaleza ao Grammy Latino.", [], None),
 ('n1', 'nota', 1, 'Break em Olinda', 'Olinda e Recife (PE)', 'tenis',
  "Primeira anotação: 1984. No bairro de Rio Doce, em Olinda, surge a turma de dança Legião Hip Hop. "
  "Entre os dançarinos estavam Chico Science e Jorge du Peixe. "
  "A turma se apresentava nas rodas do Parque 13 de Maio, no centro do Recife. "
  "Anos depois, os dois formariam a Nação Zumbi.",
  [(2, '1984 · turma Legião Hip Hop'), (3, 'Chico Science e Jorge du Peixe'), (4, 'rodas no Parque 13 de Maio')], (5, 'depois: Nação Zumbi')),
 ('n2', 'nota', 2, 'Rap com embolada', 'Recife (PE)', 'pandeiro',
  "Segunda anotação: Faces do Subúrbio. "
  "O grupo do Recife foi formado por ex-dançarinos de break e misturou o rap com a embolada e outros ritmos de Pernambuco. "
  "O primeiro disco saiu em 1997, e o grupo virou um dos primeiros nomes do rap feito fora de São Paulo a ganhar o país.",
  [(2, 'ex-dançarinos de break'), (3, '1º disco: 1997')], (2, 'rap + embolada')),
 ('n3', 'nota', 3, 'A Peste Negra', 'São Luís (MA)', 'tambor',
  "Terceira anotação: São Luís, no Maranhão. "
  "Em 2004, o Clã Nordestino lançou A Peste Negra, um disco sobre história e negritude. "
  "No meio do rap, tem toada de bumba meu boi e participação de Zeca Baleiro.",
  [(2, '2004 · Clã Nordestino'), (3, 'toada de bumba meu boi'), (3, 'participação de Zeca Baleiro')], (2, 'história e negritude')),
 ('n4', 'nota', 4, 'Rapadura', 'Fortaleza (CE)', 'disco',
  "Quarta anotação: Fortaleza. "
  "RAPadura Xique-Chico começou a compor aos 14 anos e, em 2010, lançou Fita Embolada do Engenho, juntando rap com repente, coco e baião. "
  "Em 2020, o álbum Universo do Canto Falado foi indicado ao Grammy Latino.",
  [(2, 'compõe desde os 14 anos'), (2, '2010 · Fita Embolada do Engenho'), (2, 'rap + repente + coco + baião')], (3, '2020 · indicado ao Grammy Latino')),
 ('n5', 'nota', 5, 'Don L', 'Fortaleza e São Paulo', 'microfone',
  "Quinta anotação: Don L, criado na periferia de Fortaleza. "
  "Depois da mixtape do grupo Costa a Costa, em 2007, ele lançou em 2017 Roteiro pra Aïnouz, Volume 3, o primeiro álbum de uma trilogia contada de trás pra frente. "
  "Com o Volume 2, foi eleito artista do ano pela APCA, em 2021. "
  "E em 2026 concorreu ao Grammy Latino de melhor álbum de música urbana, com Caro Vapor 2.",
  [(2, '2007 · Costa a Costa'), (2, '2017 · Roteiro pra Aïnouz, Vol. 3'), (3, '2021 · artista do ano (APCA)')], (4, '2026 · Grammy Latino')),
 ('fim', 'fim', None, 'DO BREAK AO GRAMMY', None, None,
  "Do break em Olinda à disputa no Grammy Latino, o rap do Nordeste escreveu um caderno inteiro. "
  "Qual nome daqui não pode faltar na próxima página? Conta nos comentários.", [], None),
]
cenas = []
for sid, tipo, num, tit, lugar, ic, fala, linhas, dest in C:
    fs = frases(fala)
    cenas.append({'id': sid, 'tipo': tipo, 'num': num, 'titulo': tit, 'lugar': lugar, 'icone': ic, 'fala': fs, 'tts': [T(f) for f in fs],
                  'linhas': [list(x) for x in linhas], 'destaque': list(dest) if dest else None})
rot = {'id': 'esp_04', 'quadro': 'caderno_do_rap', 'edicao': 1, 'gancho_tela': 'Antes do manguebeat, Chico Science dançava break.', 'titulo_video': 'O rap do Nordeste: do break em Olinda ao Grammy Latino', 'cenas': cenas}
json.dump(rot, open('/home/claude/rv/especiais/esp_04/roteiro.json', 'w'), ensure_ascii=False, indent=1)
for c in cenas:
    for i, (f, t) in enumerate(zip(c['fala'], c['tts'])):
        print(c['id'], i, '|', f[:60], '| TTS:' if f != t else '', t if f != t else '')
print(sum(len(' '.join(c['fala']).split()) for c in cenas), 'palavras; gancho', len(cenas[0]['fala'][0].split()))
