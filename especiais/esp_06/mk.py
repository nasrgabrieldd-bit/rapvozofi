# esp_06 · Linha do Rap #3 — a linha do rap carioca (uma "cena" por estação)
import json, sys, re
sys.path.insert(0, '/home/claude/rv'); sys.path.insert(0, '/home/claude/rv/lote1b')
from mk import tts2, frases
X = [(r'Gabriel o Pensador', 'Gabriel o Pensador'), (r'Planet Hemp', 'Plânet Rémp'), (r'Marcelo D2', 'Marcelo Dê Dois'),
     (r'MV Bill', 'Ême Vê Bíl'), (r'Black Alien', 'Bléque Êilien'), (r'Babylon by Gus', 'Bábilon bai Gâs'), (r'Mister Niterói', 'Míster Niterói'),
     (r'Filipe Ret', 'Filipe Rét'), (r"BK'", 'Bê Cá'), (r'Xamã', 'Xamã'), (r'Malvadão', 'Malvadão'), (r'Rock in Rio', 'Róck in Rio'),
     (r'Music Valley', 'Míusic Véli'), (r'Nubank Parque', 'Nubânk Parque'), (r'tréap', 'trép'), (r'\bfunk\b', 'fânqui'), (r'Grémis', 'Grémi'),
     (r'Ríu', 'Rio')]
def T(s):
    s = tts2(s)
    for a, b in X: s = re.sub(a, b, s)
    return s
E = [
 ('abre', None, None, None, "Em 2026, um carioca virou o primeiro rapper brasileiro com show solo em estádio. "
  "Embarca na linha do rap carioca, de 1993 até hoje."),
 ('s1993', 1993, 'TÔ FELIZ', 'Gabriel o Pensador', "Primeira estação: 1993. Gabriel o Pensador estoura com uma sátira sobre o então presidente Collor, "
  "e o sucesso abre espaço para o rap nas rádios."),
 ('s1995', 1995, 'USUÁRIO', 'Planet Hemp', "1995. O Planet Hemp, de Marcelo D2, lança o primeiro disco, Usuário, misturando rap e rock."),
 ('s1998', 1998, 'MANDANDO FECHADO', 'MV Bill · Cidade de Deus', "1998. MV Bill, da Cidade de Deus, lança o primeiro disco. "
  "No ano seguinte, ele é relançado com o nome Traficando Informação."),
 ('s2003', 2003, 'BATIDA PERFEITA', 'Marcelo D2', "2003. Marcelo D2 junta samba e hip-hop no disco À Procura da Batida Perfeita."),
 ('s2004', 2004, 'BABYLON BY GUS', 'Black Alien · Niterói', "2004. De Niterói, Black Alien lança Babylon by Gus, o primeiro disco solo, com Mister Niterói. "
  "Hoje ele aparece nas listas dos discos mais influentes do rap brasileiro."),
 ('s2012', 2012, 'VIVAZ', 'Filipe Ret · Catete', "Dezembro de 2012. Filipe Ret, que começou nas batalhas da Lapa, lança Vivaz. "
  "Ele conta que vendia o disco nas praças e nas rodas de rima."),
 ('s2016', 2016, 'CASTELOS & RUÍNAS', "BK'", "Março de 2016. BK' lança o primeiro álbum solo, Castelos e Ruínas."),
 ('s2021', 2021, 'MALVADÃO 3', 'Xamã · Sepetiba', "Fim de 2021. Xamã, de Sepetiba, lança Malvadão 3. "
  "A música chega ao primeiro lugar do Spotify Brasil e passa mais de um mês no topo."),
 ('s2026a', 2026, 'ROCK IN RIO LISBOA', 'Filipe Ret', "Junho de 2026. Filipe Ret fecha o palco Music Valley do Rock in Rio Lisboa."),
 ('s2026b', 2026, 'SHOW NO ESTÁDIO', "BK' · 10 anos", "E setembro de 2026. Para comemorar dez anos de Castelos e Ruínas, BK' faz em São Paulo "
  "o primeiro show solo de um rapper brasileiro num estádio."),
 ('fim', None, None, None, "Dez estações, de 1993 a 2026, e a linha continua. "
  "Qual clássico carioca você colocaria nessa linha? Conta nos comentários."),
]
cenas = []
for sid, ano, nome, nota, fala in E:
    fs = frases(fala); cenas.append({'id': sid, 'ano': ano, 'nome': nome, 'nota': nota, 'fala': fs, 'tts': [T(f) for f in fs]})
rot = {'id': 'esp_06', 'quadro': 'linha_do_rap', 'titulo_video': 'A linha do rap carioca: 10 estações de 1993 a 2026', 'cenas': cenas}
json.dump(rot, open('/home/claude/rv/especiais/esp_06/roteiro.json', 'w'), ensure_ascii=False, indent=1)
for c in cenas:
    for f, t in zip(c['fala'], c['tts']):
        if f != t: print('  TTS:', t)
print(sum(len(' '.join(c['fala']).split()) for c in cenas), 'palavras; gancho', len(cenas[0]['fala'][0].split()))
