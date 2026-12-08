# esp_03 · Linha do Rap #2 — a linha do trap brasileiro (uma "cena" por estação)
import json, sys, re
sys.path.insert(0, '/home/claude/rv'); sys.path.insert(0, '/home/claude/rv/lote1b')
from mk import tts2, frases
X = [(r'Raffa Moreira', 'Ráfa Moreira'), (r'Klyn', 'Clín'), (r'Recayd Mob', 'Ricáide Mób'), (r'Calzone Tapes', 'Calzône Têips'),
     (r'Plaqtudum', 'Pláquitudúm'), (r'Kenny G', 'Quêni Djí'), (r'Veigh', 'Vêi'), (r'\b333\b', 'três três três'),
     (r'30PRAUM', 'trinta pra um'), (r'Fiat 1995', 'Fiát mil novecentos e noventa e cinco'), (r'Cohab', 'Cohábe'),
     (r'Rock in Rio', 'Róck in Rio'), (r'Palco Mundo', 'Palco Mundo'), (r'Anos Luz', 'Anos Luz'), (r'tréap', 'trép'), (r'\bfunk\b', 'fânqui'), (r'deluxe', 'delúks'), (r'top 10', 'tópi déz')]
def T(s):
    s = tts2(s)
    for a, b in X: s = re.sub(a, b, s)
    return s
E = [  # (id, ano, nome impresso, nota impressa, fala)
 ('abre', None, None, None, "Em 2015, uma faixa gravada em Guarulhos ajudou a abrir caminho pro trap brasileiro. "
  "Embarca com a gente na linha do trap, de Atlanta até Lisboa."),
 ('satl', 2000, 'ATLANTA', 'EUA · anos 2000', "Primeira estação: Atlanta, nos Estados Unidos. "
  "Nos anos 2000, o trap ganha força no sul do país, com grave pesado de bateria eletrônica e chimbal acelerado."),
 ('s2015', 2015, 'FIAT 1995', 'Guarulhos (SP)', "2015. Em Guarulhos, na Grande São Paulo, Raffa Moreira e Klyn lançam Fiat 1995, "
  "apontada por pesquisadores como uma das primeiras faixas de trap do país."),
 ('s2017', 2017, 'CALZONE TAPES', 'Recayd Mob', "2017. O coletivo paulistano Recayd Mob estreia com a mixtape Calzone Tapes. "
  "No mesmo ano, em Fortaleza, Matuê lança Anos Luz."),
 ('s2018', 2018, 'PLAQTUDUM', '+100 milhões de views', "2018. A Recayd Mob lança Plaqtudum, que aproxima o trap do funk. "
  "O clipe passa de cem milhões de visualizações."),
 ('s2019', 2019, 'KENNY G', 'Matuê', "2019. Matuê lança Kenny G, um dos maiores sucessos do começo da carreira."),
 ('s2020', 2020, 'MÁQUINA DO TEMPO', 'Recorde de estreia', "Setembro de 2020. Matuê lança o primeiro álbum, Máquina do Tempo. "
  "É a melhor estreia de um álbum no Spotify Brasil até então, com seis músicas no top 10."),
 ('s2022', 2022, 'DOS PRÉDIOS', 'Veigh', "2022. Veigh, que cresceu na zona oeste de São Paulo, lança o primeiro álbum, Dos Prédios, "
  "com os prédios da Cohab na capa."),
 ('s2023', 2023, 'DOS PRÉDIOS DELUXE', 'Maior estreia nacional', "2023. A versão deluxe vira a maior estreia de um álbum brasileiro no Spotify até então. "
  "Na retrospectiva do ano, Veigh tem dois discos entre os cinco mais ouvidos do país."),
 ('s2024', 2024, '333', '16 milhões em 24 h', "Setembro de 2024. Matuê lança 333 de forma independente, pelo selo 30PRAUM. "
  "São mais de dezesseis milhões de reproduções no primeiro dia, a maior estreia do streaming no Brasil. "
  "O show de lançamento é no Palco Mundo do Rock in Rio."),
 ('s2026', 2026, 'ROCK IN RIO LISBOA', 'Palco Mundo', "E junho de 2026. Matuê se torna o primeiro rapper brasileiro "
  "a se apresentar no Palco Mundo do Rock in Rio Lisboa."),
 ('fim', None, None, None, "Dez estações, de Atlanta a Lisboa, e a linha não para. "
  "Quem você colocaria na próxima estação? Conta nos comentários."),
]
cenas = []
for sid, ano, nome, nota, fala in E:
    fs = frases(fala); cenas.append({'id': sid, 'ano': ano, 'nome': nome, 'nota': nota, 'fala': fs, 'tts': [T(f) for f in fs]})
rot = {'id': 'esp_03', 'quadro': 'linha_do_rap', 'titulo_video': 'A linha do trap brasileiro: 10 estações de Atlanta a Lisboa', 'cenas': cenas}
json.dump(rot, open('/home/claude/rv/especiais/esp_03/roteiro.json', 'w'), ensure_ascii=False, indent=1)
for c in cenas:
    for f, t in zip(c['fala'], c['tts']):
        if f != t: print('  TTS:', t)
print(sum(len(' '.join(c['fala']).split()) for c in cenas), 'palavras; gancho', len(cenas[0]['fala'][0].split()))
