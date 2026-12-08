# esp_02 · Mito ou Fato? #1 — as ferramentas do rap (toca-discos, disco de 12", rótulo, rádio)
# Cada cena: (id, tipo, numero, manchete impressa, imagem, veredito, fala, respelling extra)
import json, sys, re
sys.path.insert(0, '/home/claude/rv'); sys.path.insert(0, '/home/claude/rv/lote1b')
from mk import tts2, frases
X = [  # respellings só deste vídeo (aplicados depois do tts2)
    (r'Technics', 'Téknics'), (r'SL-1200', 'ésse éle doze zero zero'), (r'MK2', 'émi-kêi dois'),
    (r'Tom Moulton', 'Tóm Môulton'), (r'José Rodriguez', 'Rosê Rodrígues'),
    (r'Mr\. Magic', 'Míster Méjic'), (r'WBLS', 'dáblio bi éle ésse'), (r'Marley Marl', 'Márli Márl'),
    (r'Rép Attack', 'Rép Atéque'), (r'Disco Showcase', 'Dísco Chôu-queis'), (r'dísco music', 'dísco míusic'),
]
def T(s):
    s = tts2(s)
    for a, b in X: s = re.sub(a, b, s)
    return s
IMG = '/home/claude/entrega_esp/codex/esp_03/imagens/'
C = [
 ('abre', 'abre', None, 'MITO OU FATO?', IMG + 'e03_toca_discos.png', None,
  "O toca-discos mais famoso do hip-hop não foi feito para DJs. "
  "Hoje, no Mito ou Fato, são quatro afirmações sobre as ferramentas do rap. Tenta acertar antes do carimbo."),
 ('c1', 'caso', 1, 'O toca-discos dos DJs foi criado para eles', IMG + 'e03_toca_discos.png', 'MITO',
  "Afirmação um: o toca-discos preferido dos DJs foi criado para eles. "
  "Em 1972, a Technics lançou o SL-1200 como aparelho de som para ouvir disco em casa. "
  "Era firme, preciso e aguentava o tranco, e os DJs adotaram por conta própria. "
  "Só em 1979 saiu a versão MK2, a primeira pensada para eles, depois que a equipe da marca visitou clubes nos Estados Unidos. "
  "Veredito: mito."),
 ('c2', 'caso', 2, 'O disco de 12 polegadas nasceu no hip-hop', IMG + 'e02_vinil_12.png', 'MITO',
  "Afirmação dois: o disco de 12 polegadas, aquele vinil grande com uma música só, nasceu no hip-hop. "
  "Em 1974, em Nova York, o mixador Tom Moulton, um nome da disco music, precisava de uma cópia de teste de uma faixa. "
  "O engenheiro José Rodriguez estava sem discos virgens de 7 polegadas e gravou num de 12. "
  "Com o sulco mais espaçado, o som saiu mais alto e mais forte. O formato pegou nas pistas de dança, e o rap adotou depois. "
  "Veredito: mito."),
 ('c3', 'caso', 3, 'Os primeiros DJs escondiam o nome dos discos', IMG + 'e01_vinil_7.png', 'FATO',
  "Afirmação três: os primeiros DJs do hip-hop escondiam o nome dos discos. "
  "Kool Herc deixava os discos de molho para soltar os rótulos, assim os rivais não descobriam quais batidas ele tocava. "
  "Ele contou que aprendeu com o pai: o disco que só você tem é o que faz a sua fama. "
  "Grandmaster Flash fazia parecido e mergulhava os discos na banheira antes das festas. "
  "Veredito: fato."),
 ('c4', 'caso', 4, 'O primeiro programa de rap pagava para estar no ar', IMG + 'e06_radio.png', 'FATO',
  "Afirmação quatro: o primeiro programa de rap do rádio pagava para estar no ar. "
  "Em 1979, o DJ Mr. Magic estreou numa pequena rádio FM de Nova York que vendia horários na programação. "
  "O programa se chamava Disco Showcase, e quem pagava pelo espaço era ele. "
  "Em 1982, a WBLS, uma das grandes rádios da cidade, contratou o programa, agora chamado Rap Attack, com o DJ Marley Marl. "
  "Foi o primeiro programa só de rap numa grande rádio comercial. Veredito: fato."),
 ('fim', 'fim', None, 'CASO ENCERRADO', IMG + 'e05_microfone.png', None,
  "Dois mitos e dois fatos. Um aparelho caseiro, um disco de emergência, um rótulo arrancado e um horário pago: "
  "o hip-hop sempre transformou o que tinha à mão. E você, acertou quantas? Conta nos comentários."),
]
NOTAS = {
 'c1': [(1, '1972 · aparelho de som caseiro'), (2, 'adotado pelos DJs nas festas'), (3, '1979 · MK2, o primeiro pensado para DJs')],
 'c2': [(1, '1974 · cópia de teste de Tom Moulton'), (2, 'sem disco de 7", usou um de 12"'), (3, 'som mais alto, nasce nas pistas de disco')],
 'c3': [(1, 'Kool Herc tirava os rótulos'), (2, 'conselho do pai: esconda o nome'), (3, 'Flash: discos na banheira')],
 'c4': [(1, '1979 · horário pago numa rádio pequena'), (3, '1982 · Rap Attack na WBLS'), (4, '1º programa só de rap numa grande rádio')],
}
CURTO = {'c1': 'Toca-discos feito para DJs', 'c2': 'O 12 polegadas nasceu no rap', 'c3': 'DJs escondiam os discos', 'c4': 'Rádio pago para tocar rap'}
cenas = []
for sid, tipo, num, man, img, ver, fala in C:
    fs = [f.replace('Mr§', 'Mr. ') for f in frases(fala.replace('Mr. ', 'Mr§'))]
    cenas.append({'id': sid, 'tipo': tipo, 'num': num, 'manchete': man, 'img': img, 'veredito': ver,
                  'fala': fs, 'tts': [T(f) for f in fs], 'notas': NOTAS.get(sid, []), 'curto': CURTO.get(sid, '')})
rot = {'id': 'esp_02', 'quadro': 'mito_ou_fato', 'edicao': 1, 'subtitulo': 'Nº 01 · AS FERRAMENTAS DO RAP',
       'titulo_video': 'Mito ou Fato? 4 histórias sobre as ferramentas do rap', 'cenas': cenas}
json.dump(rot, open('/home/claude/rv/especiais/esp_02/roteiro.json', 'w'), ensure_ascii=False, indent=1)
for c in cenas:
    for f, t in zip(c['fala'], c['tts']):
        if f != t: print('  TTS:', t)
print(sum(len(' '.join(c['fala']).split()) for c in cenas), 'palavras; gancho:', len(cenas[0]['fala'][0].split()), 'palavras')
