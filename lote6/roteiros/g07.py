import sys; sys.path.insert(0,'/home/claude/rv/lote2'); from base import rot
X={'San Andreas':'San Andréas','GTA':'gê tê á','Ice-T':'Áice Tí','MC Eiht':'Emecê Êit','Yo-Yo':'Iôu Iôu','Chuck D':'Tchâk Dí','Public Enemy':'Pâblic Énemi','Madd Dogg':'Méd Dóg','Ryder':'Ráider','Kendl':'Kéndol','CJ':'ci djêi','Playback FM':'Plêibék éfe ême','Forth Right MC':'Fórth Ráit emecê','Compton':'Cômpton',"Compton's Most Wanted":'Cômptons Móst Uânted','Radio Los Santos':'Rádio Los Sântos','Menace II Society':'Ménaci Tchu Sossáiti','Ice Cube':'Áice Kiúb','The Game':'Dâ Guêim','Kid Frost':'Kíd Fróst','Big Boy':'Bíg Bói','Los Angeles':'Los Ânjeles','Nova York':'Nova Iórque'}
rot('rv_gta_007','San Andreas, 2004: o elenco escondia rappers de verdade. Vamos contar',[
 ('RAP & GTA · EP. 7','San Andreas, 2004. O elenco escondia rappers de verdade. Vamos contar.',['c05_roteiro']),
 ('UM','O primeiro é o mais fácil. O Madd Dogg, o astro do rap dentro do jogo, tem a voz do Ice-T.',['c01_icet']),
 ('O PAPEL','No enredo, o CJ vira empresário da carreira do Madd Dogg. Ou seja, um rapper fazendo papel de rapper.',['c01_icet','c05_roteiro']),
 ('DOIS','O segundo é o Ryder, amigo do CJ. A voz é do MC Eiht, rapper de Compton que também atuou no filme Menace II Society.',['c02_mceiht']),
 ('O DETALHE','E tem um detalhe: o grupo dele, Compton\'s Most Wanted, toca na Radio Los Santos, a rádio de rap do próprio jogo.',['c02_mceiht','c05_roteiro']),
 ('TRÊS','A terceira é a Kendl, irmã do CJ. Quem faz a voz é a rapper Yo-Yo, que começou a carreira ao lado do Ice Cube.',['c03_yoyo']),
 ('QUATRO','O quarto é o mais escondido. Ele não aparece nas missões, só no rádio: é o locutor da Playback FM, a rádio de rap clássico.',['c05_roteiro','c04_chuckd']),
 ('A RESPOSTA','O nome do locutor no jogo é Forth Right MC. E a voz é do Chuck D, do grupo Public Enemy.',['c04_chuckd']),
 ('TEM MAIS','E a lista nem acaba aí: o elenco ainda tem The Game, Kid Frost e o locutor Big Boy, do rádio de Los Angeles.',['c01_icet','c03_yoyo']),
 ('E VOCÊ?','Você já sabia de todos? Comenta qual deles te surpreendeu mais.',['c05_roteiro']),
],'O elenco de GTA San Andreas (2004) tem rappers de verdade: Ice-T (Madd Dogg), MC Eiht (Ryder), Yo-Yo (Kendl) e Chuck D, do Public Enemy, como Forth Right MC, locutor da Playback FM. Também participam The Game, Kid Frost e o locutor Big Boy.',
 ['GameSpot (elenco de San Andreas, 2004)','IMDb (créditos do jogo)','RouteNote (lista da Radio Los Santos)','Metacritic (ficha técnica)','ComicBook.com (dubladores famosos do GTA)'],
 ['#gta','#sanandreas','#icet','#chuckd','#rap','#rapnogta','#rapvoz'], extra=X, estrategia='D_contagem')
