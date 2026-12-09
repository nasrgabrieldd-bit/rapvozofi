import sys,re,json,ast; sys.path.insert(0,'/home/claude/rv/lote2'); from base import tts,frases,COR
exec(open('/home/claude/rv/lote6/yt_gta.py').read().split('def C(')[0].split("X={}",1)[0])
X={}
for f in [f'/home/claude/rv/lote6/g{i:02d}.py' for i in range(1,11)]:
    m=re.search(r"^X\s*=\s*(\{.*?\})\s*$",open(f).read(),re.S|re.M)
    if m: X.update(ast.literal_eval(m.group(1)))
X.update({'Liberty City':'Líberti Síti','Game Radio':'Guêim Rêidio','Stretch Armstrong':'Strétch Ármstrong','Lord Sear':'Lórd Síir','Bobbito Garcia':'Bobíto Garcia','Game Recordings':'Guêim Ricórdings',
 "Royce da 5'9\"":'Róis da Fáiv Náin',"We're Live":'Uír Láiv','Liberty City Stories':'Líberti Síti Stóris','Liberty Jam':'Líberti Djém','DJ Clue':'di-djêi Clú','All I Need':'Ól Ái Níd','Method Man':'Méthod Mén',
 'Shook Ones':'Xúk Uâns','Mobb Deep':'Mób Díp','Irish Times':'Áirish Táims','Ivan Pavlovich':'Ívan Pávlovitch','Billboard':'Bílbórd','The Beat':'Dâ Bít','Swizz Beatz':'Suíz Bíts','Nas':'Nás','Kanye West':'Kânie Uést',
 'Mister Cee':'Míster Sí','Hot 97':'Rót noventa e sete','DJ Green Lantern':'di-djêi Grín Lântern','The Classics':'Dâ Clássics','DJ Premier':'di-djêi Prêmier','Premier':'Prêmier','Gang Starr':'Guéng Stár','AllHipHop':'Ól Rip Róp',
 'Supa Star':'Súpa Stár','Group Home':'Grúp Rôum','Nova York':'Nova Iórque','Bronx':'Bróncs',
 'Tangerine Dream':'Tânjerin Drím','Woody Jackson':'Údi Djékson','The Alchemist':'Dâ Álquemist','Alchemist':'Álquemist','Oh No':'Ôu Nôu','Gangrene':'Guéngrin','DJ Shadow':'di-djêi Xédou','Big Boy':'Bíg Bói',
 'Power 106':'Páuer cento e seis',"Big Boy's Neighborhood":'Bíg Bóis Nêiborrud','Real 92.3':'Ríal noventa e dois ponto três','Hall da Fama do Rádio':'Hall da Fama do Rádio','A.D.H.D':'ei di éitch di','Swimming Pools':'Suímin Púls',
 'Kendrick Lamar':'Kéndrik Lamár','YG':'uái djí','A$AP Rocky':'Êisap Róki','Marion Band$':'Mérion Bénds','Nipsey Hussle':'Nípsi Râssel','The Lab':'Dâ Lééb','Welcome to Los Santos':'Uélcam tchu Los Sântos',
 'Earl Sweatshirt':'Ârl Suét-xârt','Freddie Gibbs':'Fréddi Gíbs','Killer Mike':'Kíler Máik','MC Eiht':'emecê Êit','Frank Ocean':'Frénk Ôuxan','blonded Los Santos':'blândid Los Sântos','Beats 1':'Bíts Uân',
 'Jay-Z':'Djêi Zí','Migos':'Mígous','Future':'Fiútcher','Schoolboy Q':'Skúlbói Kiú','Flying Lotus':'Fláin Lôutus','FlyLo FM':'Fláilou éfe ême','iFruit Radio':'ái Frút Rêidio','iFruit':'ái Frút','Danny Brown':'Déni Bráun',
 'Detroit':'Ditróit','Skepta':'Sképta','Megan Thee Stallion':'Mégan Dí Stálion','Denzel Curry':'Dénzel Kâri','Pop Smoke':'Póp Smôuk','Madlib':'Médlib','Motomami':'Motomâmi','Rosalía':'Rosalía','Arca':'Árca',
 'DJ Pooh':'di-djêi Pú','PC':'pecê','GTA III':'gê tê á três','GTA IV':'gê tê á quatro','GTA V':'gê tê á cinco','GTA Online':'gê tê á Ónlaine','GTA':'gê tê á','Rockstar':'Róckstar','Los Santos':'Los Sântos','Radio Los Santos':'Rádio Los Sântos',
 'Los Angeles':'Los Ânjeles','San Andreas':'San Andréas','playlist':'plêilist','underground':'ândergráund','Part II':'Párt Tchú','Flashing Lights':'Fléxin Láits','SVG':'ésse vê gê','Pharcyde':'Fársaid','Vegyn':'Védjin','Roof Access':'Rúf Ékses','Tyler, the Creator':'Táiler, dâ Criêitor','slowthai':'slôutai','Los Santos Underground Radio':'Los Sântos Ândergráund Rêidio','Mass Appeal':'Més Apíl','Hollywood':'Rólivud','XXL':'xis xis éle','106.1 FM':'cento e seis ponto um éfe ême','Sirius':'Síriuss','War Is Necessary':'Uór Iz Néssesseri','Top Down':'Tóp Dáun'})
def C(cap,tit,fala,imgs):
    f=[x.replace('§',' ') for x in frases(fala.replace('Dr. ','Dr.§'))]; return {'capitulo':cap,'fala':f,'tts':[tts(x,X) for x in f],'titulo':tit,'imgs':imgs}
B=lambda n,s: f'rv_bronx_{n:03d}/{s}'; G=lambda n,s: f'rv_gta_{n:03d}/{s}'
def salva(id,tit,gancho,cenas,fontes,mini,estr):
    r={'id':id,'quadro':'rap_no_gta','cor':COR['rap_no_gta'],'titulo_video':tit,'gancho':gancho,'cenas':cenas,'post':None,'fontes':fontes,'outro':10,'mini':mini,'estrategia':estr}
    json.dump(r,open(f'/home/claude/rv/roteiros_yt/{id}.json','w'),ensure_ascii=False,indent=1)
    print(id,'palavras',sum(len(' '.join(c['fala']).split()) for c in cenas),'cenas',len(cenas))
    for c in cenas:
        for t in c['tts']:
            if re.search(r"[A-Z]{2,}",t): print('  CHECK',t[:120])
# ---------- yt_041 Liberty City
salva('yt_041','Liberty City: o rap de Nova York dentro do GTA','Liberty City e os DJs de Nova York',[
C(None,'A CIDADE GÊMEA','Nova York tem uma cidade gêmea que não existe. Ela se chama Liberty City. E, dentro dela, as rádios de rap foram entregues a DJs de verdade da cidade onde o hip-hop nasceu.',[B(4,'c01_cena'),G(6,'c02_cena')]),
C('','UMA PERGUNTA','Uma pergunta para acompanhar até o fim: qual lenda da produção de Nova York ganhou uma rádio só de clássicos dentro do GTA? A resposta vem perto do final.',[G(2,'c03_radio'),G(6,'c03_vinil')]),
C(None,'POR QUE NOVA YORK','Faz todo sentido. Foi no Bronx, em Nova York, que o hip-hop nasceu nos anos setenta. E as rádios da cidade sempre fizeram parte dessa história, com programas que revelavam artistas e viravam ponto de encontro de quem fazia rap.',[B(7,'c01_cena'),B(8,'c03_cena')]),
C('Liberty City, 2001','GTA III','No fim de 2001, o GTA III levou a série para uma cidade inspirada em Nova York. O jogo tinha nove rádios e cinquenta e seis músicas. Entre elas, uma era dedicada ao rap underground da costa leste: a Game Radio.',[B(1,'c01_cena'),G(2,'c03_radio')]),
C(None,'OS LOCUTORES','Quem apresentava eram dois nomes conhecidos do rádio de rap de Nova York, fazendo eles mesmos: Stretch Armstrong e Lord Sear. Stretch tinha ficado famoso com o programa que dividia com Bobbito Garcia, e Lord Sear era uma presença constante nele. Os dois davam à estação o clima de um programa de rádio de verdade. Para milhões de jogadores, a voz do Lord Sear virou o som de dirigir por Liberty City.',[B(3,'c05_radio'),B(5,'c05_cena')]),
C(None,'A PLAYLIST','As músicas vinham quase todas do selo Game Recordings e eram mixadas pelo próprio Stretch Armstrong. Muita gente ali ainda era pouco conhecida do grande público, como um jovem Royce da 5\'9", com a faixa We\'re Live.',[G(4,'c03_fita'),G(9,'c05_toca_discos')]),
C('Liberty City, 1998','LIBERTY JAM','Em 2005, o jogo Liberty City Stories voltou no tempo, para a Liberty City de 1998. A rádio de rap agora era a Liberty Jam, comandada pelo DJ Clue, fazendo ele mesmo. Na playlist, clássicos de Nova York como All I Need, do Method Man, e Shook Ones Part II, do Mobb Deep.',[B(7,'c01_cena'),G(1,'c04_fita')]),
C('Liberty City, 2008','GTA IV','Em 2008 veio o GTA IV, de novo em Liberty City, agora muito mais parecida com a Nova York de verdade. O jogo tinha dezenove rádios. E elas ficaram mais vivas: os locutores comentavam o clima e a hora do dia dentro do jogo.',[B(4,'c06_cena'),B(5,'c01_cena')]),
C(None,'O PREÇO DA TRILHA','Segundo o jornal Irish Times, a música do jogo custou cerca de dois milhões de dólares, por volta de duzentas faixas. E o supervisor musical da Rockstar, Ivan Pavlovich, contou à Billboard que a equipe levou mais de dezoito meses para liberar os direitos.',[G(8,'c03_cd'),B(3,'c03_cena')]),
C(None,'THE BEAT 102.7','Duas dessas rádios eram de rap. A The Beat 102.7 tocava o rap daquele momento, com Swizz Beatz, Nas e Kanye West, com Flashing Lights. No comando, dois DJs de Nova York: Mister Cee e DJ Green Lantern. A Hot 97 é uma das rádios de hip-hop mais conhecidas da cidade, e o Mister Cee era um dos DJs da casa.',[B(9,'c02_nas'),B(41,'c01_kanye')]),
C('A resposta','THE CLASSICS 104.1','A outra rádio era só de clássicos do rap dos anos oitenta e noventa: a The Classics 104.1. E quem comandava era a resposta da nossa pergunta: o DJ Premier, produtor do Gang Starr. A rádio era puro boom bap de Nova York, com rap do fim dos anos oitenta até a metade dos noventa.',[G(9,'c05_toca_discos'),G(6,'c05_microfone')]),
C(None,'A ESCOLHA','Segundo o site AllHipHop, a equipe da Rockstar votou por unanimidade para ter o Premier no jogo. Na época, ele também tinha um programa na rádio por satélite Sirius. Em entrevista ao site, ele relembrou as músicas que entraram na rádio, como Supa Star, do Group Home. Anos depois, o site SVG colocou a The Classics entre as melhores rádios de toda a série.',[G(5,'c04_cena'),G(6,'c03_vinil')]),
C(None,'O QUE MUDOU','Repara na diferença. No GTA III, a rádio de rap tocava quase só artistas de um selo independente. No GTA IV, a playlist já tinha nomes como Nas e Kanye West, a trilha custava milhões, e os DJs eram figuras conhecidas das rádios de Nova York.',[G(8,'c03_cd'),B(9,'c02_nas')]),
C(None,'DE 2001 A 2008','Em sete anos, a Liberty City do GTA passou de uma rádio de rap underground para duas rádios comandadas por alguns dos DJs mais respeitados de Nova York.',[B(8,'c03_cena'),G(6,'c02_cena')]),
C(None,'E PRA VOCÊ?','E você, qual rádio de rap deixava ligada em Liberty City: Game Radio, Liberty Jam, The Beat ou The Classics? Comenta aqui.',[G(2,'c03_radio'),G(4,'c03_fita')]),
],['Nofi Media (GTA III e o rap underground de Nova York, 2026)','GTABoom (Game FM e Lord Sear, 2026)','GTABase (rádios de GTA III, Liberty City Stories e GTA IV)','Vandal (trilha de Liberty City Stories)','Thomann Blog (orçamento e direitos da trilha do GTA IV, citando Irish Times e Billboard)','AllHipHop (DJ Premier e a The Classics)','SVG (melhores rádios do GTA)'],
{'linhas':['O RAP DE','NOVA YORK','NO GTA'],'img':B(4,'c01_cena')},'H_ponte + B_pergunta_aberta')
# ---------- yt_042 Los Santos
salva('yt_042','Los Santos depois de 2013: as rádios de rap do GTA V e do GTA Online','As rádios de rap de Los Santos',[
C(None,'UM JOGO QUE NÃO PAROU','Um jogo lançado em 2013 continuou ganhando rádios de rap novas por anos depois do lançamento. E cada uma trouxe um artista de verdade para dentro de Los Santos.',[G(1,'c02_cena'),G(5,'c02_cena')]),
C('','UMA PERGUNTA','Uma pergunta para acompanhar: qual rapper de Detroit ganhou uma rádio no jogo seis anos depois do lançamento? A resposta vem perto do final.',[G(5,'c05_celular'),G(2,'c05_caixa')]),
C('Los Santos, 2013','A TRILHA ORIGINAL','Setembro de 2013: sai o GTA V. Segundo a revista XXL, o jogo vendeu oitocentos milhões de dólares em um só dia. Eram quinze rádios e duzentas e quarenta músicas licenciadas. E, pela primeira vez, a série ganhou uma trilha original, que reage ao que o jogador faz, nas missões e no mundo aberto.',[G(10,'c02_cena'),G(3,'c02_cena')]),
C(None,'OS PRODUTORES','Essa trilha foi feita pela banda alemã Tangerine Dream, pelo compositor Woody Jackson e por uma dupla de produtores de rap: The Alchemist e Oh No, que juntos formam o Gangrene. A mixagem final ficou com o DJ Shadow. Na Rolling Stone, o supervisor musical Ivan Pavlovich chamou a dupla de terceiro lado do triângulo da trilha.',[G(9,'c04_cena'),G(4,'c04_cena')]),
C(None,'O MODO ONLINE','Duas semanas depois, em primeiro de outubro de 2013, estreou o GTA Online, o modo multiplayer, de graça para quem tinha o jogo. E é por causa dele que as rádios continuaram mudando por tantos anos.',[G(5,'c02_cena'),G(3,'c03_hd')]),
C(None,'RADIO LOS SANTOS','No rádio do carro, a estação de rap da vez era a Radio Los Santos, a mesma rádio do San Andreas, agora com outro apresentador: Big Boy, um dos locutores mais conhecidos de Los Angeles. A rádio fica no 106.1 FM e, no próprio jogo, se apresenta como o hip-hop que toca em San Andreas há vinte e cinco anos.',[G(4,'c02_cena'),G(2,'c03_radio')]),
C(None,'BIG BOY','Antes do rádio, Big Boy trabalhou como segurança do grupo The Pharcyde. Depois apresentou o programa da manhã da Power 106, a partir de 1997. Em 2015, levou o Big Boy\'s Neighborhood para a Real 92.3 e entrou para o Hall da Fama do Rádio. Anos depois, ganhou até uma estrela na Calçada da Fama de Hollywood.',[G(10,'c05_microfone'),G(5,'c04_cena')]),
C(None,'A PLAYLIST','Na programação, Kendrick Lamar com A.D.H.D e Swimming Pools, além de YG, A$AP Rocky e Marion Band$ com Nipsey Hussle.',['rv_faixa_013/c02_kendrick',G(8,'c05_vinil')]),
C('Los Santos, 2015','THE LAB','Em abril de 2015, a versão para PC trouxe uma rádio nova, a The Lab, apresentada pelo próprio The Alchemist e pelo Oh No. As faixas viraram o disco Welcome to Los Santos, com Earl Sweatshirt, Freddie Gibbs, Killer Mike e MC Eiht. O álbum saiu uma semana depois pela Mass Appeal, e a rádio chegou aos consoles em julho.',[G(3,'c04_cena'),G(3,'c03_hd')]),
C('Los Santos, 2017','BLONDED','Em dezembro de 2017 foi a vez do Frank Ocean: a blonded Los Santos 97.8, uma versão do programa que ele fazia na Beats 1. Os locutores são os mesmos do programa real, Vegyn e Roof Access, e o próprio Frank aparece conversando com eles e escolhendo músicas. Na playlist, Jay-Z, Migos, Future e Schoolboy Q. Antes dele, o Flying Lotus já tinha a sua, a FlyLo FM, com uma faixa inédita do Tyler, the Creator.',[G(5,'c02_cena'),G(3,'c05_fone')]),
C('A resposta','iFRUIT RADIO','E a resposta: em 12 de dezembro de 2019, seis anos depois do lançamento, chegou a iFruit Radio, a vigésima primeira rádio do jogo e a primeira nova desde a Los Santos Underground Radio, de 2018. O apresentador é o rapper Danny Brown, de Detroit, com o britânico Skepta como convidado. As músicas foram escolhidas pelo próprio Danny Brown.',[G(5,'c05_celular'),G(5,'c03_fones')]),
C(None,'27 FAIXAS','A playlist tem 27 faixas, com Megan Thee Stallion, Denzel Curry, Pop Smoke, Freddie Gibbs e Madlib, e bastante rap britânico. Algumas eram inéditas, como as de Denzel Curry, Pop Smoke e slowthai.',[G(8,'c05_vinil'),G(2,'c05_caixa')]),
C('Los Santos, 2021','MAIS ATUALIZAÇÕES','Em dezembro de 2021, as rádios do Big Boy e do DJ Pooh ganharam músicas novas, e chegou a Motomami Los Santos, da Rosalía com a Arca.',[G(9,'c04_cena'),G(10,'c04_cena')]),
C(None,'UMA VITRINE','De uma trilha feita por produtores de rap a rádios apresentadas por rappers, Los Santos virou uma vitrine de música que continuou sendo atualizada ano após ano. Mais de uma década depois, o jogo ainda recebia música nova, enquanto o GTA VI já preparava a volta da série a Vice City.',[G(1,'c02_cena'),G(10,'c02_cena')]),
C(None,'E PRA VOCÊ?','E você, qual dessas rádios mais tocava no seu carro em Los Santos: Radio Los Santos, The Lab, blonded ou iFruit? Comenta aqui.',[G(2,'c03_radio'),G(10,'c05_microfone')]),
],['GTABase (trilha original e rádios do GTA V)','XXL (The Alchemist e Oh No na trilha do GTA V)','Game Informer (trilha, 2013; The Lab, 2015)','Rolling Stone (por dentro da trilha do GTA V, 2013)','The FADER, Engadget e PC Gamer (blonded Los Santos, 2017)','Mixmag, Kotaku e DJ Mag (iFruit Radio, 2019)','GamesRadar (atualização de dezembro de 2021)','Real 92.3 / Fox LA (Big Boy)'],
{'linhas':['AS RÁDIOS','DE RAP DO','GTA V'],'img':G(4,'c02_cena')},'H_ponte + B_pergunta_aberta')
# ---------- imagens novas do Codex (estilo lote 6), 08/12
N1=lambda s: f'rv_gta_041/{s}'; N2=lambda s: f'rv_gta_042/{s}'
IM={'yt_041':{'A CIDADE GÊMEA':[N1('c01_cena'),N1('c07_cena')],'UMA PERGUNTA':[N1('c00_apresentadores_estudio'),N1('mini')],
 'POR QUE NOVA YORK':[N1('c02_cena'),N1('c05_cena')],'GTA III':[N1('c03_cena'),G(2,'c03_radio')],'OS LOCUTORES':[N1('c04_stretch_sear'),N1('c03_cena')],
 'A PLAYLIST':[G(4,'c03_fita'),G(9,'c05_toca_discos')],'LIBERTY JAM':[N1('c06_dj_clue'),N1('c05_cena')],'GTA IV':[N1('c01_cena'),N1('c07_cena')],
 'O PREÇO DA TRILHA':[N1('c08_pilha_cds'),G(8,'c03_cd')],'THE BEAT 102.7':[N1('c09_mister_cee'),N1('c10_green_lantern')],
 'THE CLASSICS 104.1':[N1('c11_premier'),G(6,'c03_vinil')],'A ESCOLHA':[N1('c12_cena'),N1('c11_premier')],'O QUE MUDOU':[N1('c08_pilha_cds'),N1('c03_cena')],
 'DE 2001 A 2008':[N1('c07_cena'),N1('c02_cena')],'E PRA VOCÊ?':[N1('c00_apresentadores_recorte'),N1('mini')]},
 'yt_042':{'UM JOGO QUE NÃO PAROU':[N2('c01_cena'),N2('c12_cena')],'UMA PERGUNTA':[N2('c00_apresentadores_estudio'),N2('c11_celular')],
 'A TRILHA ORIGINAL':[N2('c01_cena'),N2('c02_cena')],'O MODO ONLINE':[N2('c12_cena'),N2('c04_cena')],'OS PRODUTORES':[N2('c03_alchemist_ohno'),N2('c02_cena')],
 'RADIO LOS SANTOS':[N2('c04_cena'),N2('mini')],'BIG BOY':[N2('c05_big_boy'),N2('c04_cena')],'A PLAYLIST':[N2('mini'),G(8,'c05_vinil')],
 'THE LAB':[N2('c07_cena'),N2('c03_alchemist_ohno')],'BLONDED':[N2('c09_frank_ocean'),N2('c01_cena')],'iFRUIT RADIO':[N2('c10_danny_brown'),N2('c11_celular')],
 '27 FAIXAS':[N2('c11_celular'),G(8,'c05_vinil')],'MAIS ATUALIZAÇÕES':[N2('c07_cena'),N2('c12_cena')],'UMA VITRINE':[N2('c01_cena'),N2('c12_cena')],
 'E PRA VOCÊ?':[N2('c00_apresentadores_recorte'),N2('mini')]}}
MINI={'yt_041':N1('c11_premier'),'yt_042':N2('c05_big_boy')}
for id,m in IM.items():
    p=f'/home/claude/rv/roteiros_yt/{id}.json'; r=json.load(open(p))
    for c in r['cenas']: c['imgs']=m[c['titulo']]
    r['mini']['img']=MINI[id]; json.dump(r,open(p,'w'),ensure_ascii=False,indent=1); print(id,'imagens novas ok')
