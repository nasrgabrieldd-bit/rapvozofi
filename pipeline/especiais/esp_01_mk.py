# esp_01 · Linha do Rap #1 — narração por estação (uma "cena" por estação)
import json, sys, re
sys.path.insert(0,'/home/claude/rv'); sys.path.insert(0,'/home/claude/rv/lote1b')
from mk import tts2, frases
E=[ # (id, ano, nome impresso, nota impressa, fala)
 ('abre',None,None,None,"Se o rap nacional fosse uma linha de metrô, ela teria doze estações. Embarca com a gente, de 1980 até hoje."),
 ('s1980',1980,'MELÔ DO TAGARELA','RCA · 1980',"Primeira estação: 1980. O apresentador Miéle grava o Melô do Tagarela, uma versão em português de Rapper's Delight. Muita gente considera essa a primeira gravação de rap no Brasil."),
 ('s1984',1984,'RUA 24 DE MAIO','Centro de São Paulo',"1984. No calçadão da Rua 24 de Maio, no centro de São Paulo, Nelson Triunfo e a turma da Funk e Cia abrem rodas de dança. O break ganha a rua."),
 ('s1985',1985,'SÃO BENTO','Estação do metrô',"Meados dos anos 80. Os dançarinos levam as rodas para a estação São Bento do metrô. Ali se encontram dança, rima, DJ e grafite, e a estação vira o grande ponto de encontro do hip-hop paulistano."),
 ('s1988',1988,'CULTURA DE RUA','Primeiro LP de rap',"1988. Chega às lojas Hip-Hop Cultura de Rua, o primeiro LP dedicado ao rap no Brasil, com Thaíde e DJ Hum, Código 13, MC Jack e O Credo."),
 ('s1990',1990,'HOLOCAUSTO URBANO','Racionais MC\'s',"1990. Os Racionais MC's lançam o primeiro disco, Holocausto Urbano, com Pânico na Zona Sul."),
 ('s1997',1997,'SOBREVIVENDO NO INFERNO','Mais de 1,5 milhão',"Dezembro de 1997. Sai Sobrevivendo no Inferno. O disco passa de um milhão e meio de cópias e vira um marco da música brasileira."),
 ('s1999',1999,'CASA DO HIP HOP','Diadema',"1999. Em Diadema, na Grande São Paulo, abre a Casa do Hip Hop, um espaço público dedicado à cultura."),
 ('s2018',2018,'UNICAMP','Leitura obrigatória',"Maio de 2018. A Unicamp coloca Sobrevivendo no Inferno na lista de leituras obrigatórias do vestibular. O rap entra na prova."),
 ('s2019',2019,'AMARELO','Emicida',"Outubro de 2019. Emicida lança AmarElo, com participações de Zeca Pagodinho, Pabllo Vittar e Fernanda Montenegro."),
 ('s2023',2023,'DECRETO 11.784','Os 5 elementos',"Novembro de 2023. Um decreto federal reconhece a cultura hip-hop como manifestação da cultura nacional e lista seus cinco elementos: DJ, breaking, MC, grafite e conhecimento."),
 ('s2024',2024,'PATRIMÔNIO DE SP','Lei 17.896',"Abril de 2024. Uma lei estadual declara o hip-hop patrimônio cultural imaterial de São Paulo."),
 ('s2026',2026,'CÂMARA E ESCOLA','2026',"E 2026. Em março, o MEC cria a Escola Nacional de Hip-Hop. Em julho, a Câmara aprova o projeto que reconhece o hip-hop como manifestação da cultura nacional. O texto agora está no Senado."),
 ('fim',None,None,None,"Doze estações, quarenta e seis anos. E a linha continua sendo desenhada."),
]
cenas=[]
for i,(sid,ano,nome,nota,fala) in enumerate(E):
    fs=frases(fala); cenas.append({'id':sid,'ano':ano,'nome':nome,'nota':nota,'fala':fs,'tts':[tts2(f) for f in fs]})
rot={'id':'esp_01','quadro':'linha_do_rap','titulo_video':'A linha do rap nacional: 12 estações de 1980 a 2026','cenas':cenas}
json.dump(rot,open('/home/claude/rv/especiais/esp_01/roteiro.json','w'),ensure_ascii=False,indent=1)
for c in cenas:
    for f,t in zip(c['fala'],c['tts']):
        if f!=t: print('  TTS:',t)
print(sum(len(' '.join(c['fala']).split()) for c in cenas),'palavras')
