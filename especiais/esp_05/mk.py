# esp_02 · Mito ou Fato? #1 — as ferramentas do rap (toca-discos, disco de 12", rótulo, rádio)
# Cada cena: (id, tipo, numero, manchete impressa, imagem, veredito, fala, respelling extra)
import json, sys, re
sys.path.insert(0, '/home/claude/rv'); sys.path.insert(0, '/home/claude/rv/lote1b')
from mk import tts2, frases
X = [(r'Vallauri', 'Valáuri'), (r'Tate Modern', 'Têit Módern'), (r'Kelburn Castle', 'Quélbârn Cásol'), (r'Nunca', 'Nunca'), (r'Pandolfo', 'Pandolfo'), (r'Guinness', 'Guínes'), (r'Kobra', 'Cobra'), (r'Os Gêmeos', 'Os Gêmeos'), (r'Itapevi', 'Itapeví'),
  # respellings do esp_02 abaixo (inofensivos aqui)
    (r'Technics', 'Téknics'), (r'SL-1200', 'ésse éle doze zero zero'), (r'MK2', 'émi-kêi dois'),
    (r'Tom Moulton', 'Tóm Môulton'), (r'José Rodriguez', 'Rosê Rodrígues'),
    (r'Mr\. Magic', 'Míster Méjic'), (r'WBLS', 'dáblio bi éle ésse'), (r'Marley Marl', 'Márli Márl'),
    (r'Rép Attack', 'Rép Atéque'), (r'Disco Showcase', 'Dísco Chôu-queis'), (r'dísco music', 'dísco míusic'),
]
def T(s):
    s = tts2(s)
    for a, b in X: s = re.sub(a, b, s)
    return s
IMG = '/home/claude/entrega_esp/codex/esp_07/imagens/'
C = [
 ('abre', 'abre', None, 'MITO OU FATO?', IMG + 'e01_spray.png', None,
  "Brasileiros grafitaram um castelo de oitocentos anos na Escócia, a convite do dono. "
  "Hoje, no Mito ou Fato, são cinco afirmações sobre o grafite brasileiro. Tenta acertar antes do carimbo."),
 ('c1', 'caso', 1, 'O grafite chegou ao Brasil junto com o hip-hop', IMG + 'e01_spray.png', 'MITO',
  "Afirmação um: o grafite chegou ao Brasil junto com o hip-hop, nos anos 80. "
  "No fim dos anos 70, o artista Alex Vallauri já espalhava pelas ruas de São Paulo uma bota preta pintada com estêncil. "
  "Ele é considerado o pioneiro do grafite no país, e chegou a levar o grafite para a Bienal de São Paulo. "
  "Veredito: mito."),
 ('c2', 'caso', 2, 'Existe um Dia do Grafite em homenagem a ele', IMG + 'e06_documento.png', 'FATO',
  "Afirmação dois: existe um Dia do Grafite em homenagem a esse pioneiro. "
  "Alex Vallauri morreu em 27 de março de 1987. Um ano depois, artistas começaram a celebrar a data como o Dia do Grafite. "
  "Em 2022, uma lei estadual oficializou o 27 de março como Dia do Grafite em São Paulo. "
  "Veredito: fato."),
 ('c3', 'caso', 3, 'Brasileiros grafitaram a fachada de um museu em Londres', IMG + 'e03_muro.png', 'FATO',
  "Afirmação três: grafiteiros brasileiros pintaram a fachada de um dos museus mais famosos de Londres. "
  "Em 2008, a Tate Modern usou pela primeira vez a fachada voltada para o rio para uma exposição de arte de rua. "
  "Entre os seis convidados estavam os paulistanos Os Gêmeos e Nunca. "
  "Veredito: fato."),
 ('c4', 'caso', 4, 'Um castelo foi grafitado a convite do dono', IMG + 'e02_mao_spray.png', 'FATO',
  "Afirmação quatro: um castelo de oitocentos anos foi grafitado de propósito. "
  "Em 2007, o Kelburn Castle, na Escócia, precisava trocar o revestimento de uma parte das paredes. "
  "A convite da família dona do castelo, Os Gêmeos, Nina Pandolfo e Nunca pintaram a fachada e a torre, com cerca de mil e quinhentas latas de spray. "
  "Veredito: fato."),
 ('c5', 'caso', 5, 'O maior grafite do mundo fica em Nova York', IMG + 'e05_livro.png', 'MITO',
  "Afirmação cinco: o maior grafite do mundo fica em Nova York. "
  "Segundo o Guinness, o maior mural de spray feito em equipe está em Itapevi, na Grande São Paulo. "
  "Foi pintado por Eduardo Kobra e equipe na fábrica de uma marca de chocolates, com mais de cinco mil e setecentos metros quadrados. "
  "E o recorde anterior também era dele: o mural Etnias, no Rio, de 2016. "
  "Veredito: mito."),
 ('fim', 'fim', None, 'CASO ENCERRADO', IMG + 'e03_muro.png', None,
  "Dois mitos e três fatos. Do estêncil de Vallauri a um castelo na Escócia, o grafite brasileiro foi longe. "
  "E você, acertou quantas? Conta nos comentários."),
]
NOTAS = {
 'c1': [(1, 'fim dos anos 70 · bota em estêncil'), (2, 'Alex Vallauri, pioneiro')],
 'c2': [(1, '27/03/1987 · morte de Vallauri'), (2, '1988 · artistas celebram a data'), (3, '2022 · lei estadual em SP')],
 'c3': [(1, '2008 · Tate Modern, Londres'), (2, 'Os Gêmeos e Nunca')],
 'c4': [(1, '2007 · Kelburn Castle, Escócia'), (2, 'Os Gêmeos, Nina e Nunca'), (2, '≈ 1.500 latas de spray')],
 'c5': [(1, 'Guinness · Itapevi (SP)'), (2, '+5.700 m² · Kobra e equipe'), (3, 'antes: Etnias, Rio, 2016')],
}
CURTO = {'c1': 'Grafite chegou com o hip-hop', 'c2': 'Dia do Grafite', 'c3': 'Fachada da Tate Modern', 'c4': 'Castelo grafitado', 'c5': 'Maior grafite em NY'}
cenas = []
for sid, tipo, num, man, img, ver, fala in C:
    fs = [f.replace('Mr§', 'Mr. ') for f in frases(fala.replace('Mr. ', 'Mr§'))]
    cenas.append({'id': sid, 'tipo': tipo, 'num': num, 'manchete': man, 'img': img, 'veredito': ver,
                  'fala': fs, 'tts': [T(f) for f in fs], 'notas': NOTAS.get(sid, []), 'curto': CURTO.get(sid, '')})
rot = {'id': 'esp_05', 'quadro': 'mito_ou_fato', 'edicao': 2, 'subtitulo': 'Nº 02 · O GRAFITE BRASILEIRO',
       'titulo_video': 'Mito ou Fato? 5 histórias do grafite brasileiro', 'cenas': cenas}
json.dump(rot, open('/home/claude/rv/especiais/esp_05/roteiro.json', 'w'), ensure_ascii=False, indent=1)
for c in cenas:
    for f, t in zip(c['fala'], c['tts']):
        if f != t: print('  TTS:', t)
print(sum(len(' '.join(c['fala']).split()) for c in cenas), 'palavras; gancho:', len(cenas[0]['fala'][0].split()), 'palavras')
