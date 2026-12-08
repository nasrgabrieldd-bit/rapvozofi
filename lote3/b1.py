import sys; sys.path.insert(0,'/home/claude/rv/lote2'); from base import rot
A='Imagens ilustrativas.'
# 1 · Snoop no Rio
rot('rv_bronx_032','Um clipe gravado no Rio virou hit mundial do Snoop Dogg',[
 ('DO BRONX PRO MUNDO','Janeiro de 2003: um rapper da Califórnia desembarcou no Rio para gravar um clipe.',['c05_oculos']),
 ('A CHEGADA','Ele chegou ao Brasil numa terça-feira, dia 14, e as filmagens começaram no mesmo dia.',['c03_cena']),
 ('OS LUGARES','Durante a semana, a equipe passou pelo Parque Lage, pela praia do Leme e por uma favela da cidade, sempre com fãs em volta.',['c04_cena','c03_cena']),
 ('A ESCADARIA','Uma das cenas mais lembradas foi gravada na Escadaria Selarón, os degraus coloridos que ligam a Lapa a Santa Teresa.',['c04_cena']),
 ('A MÚSICA','A faixa era o segundo single de um disco novo, lançado nos Estados Unidos no fim de janeiro de 2003.',['c05_oculos','c03_cena']),
 ('NO REFRÃO','No refrão, duas vozes: o cantor Charlie Wilson e um produtor que também cantava.',['c02_pharrell']),
 ('A PRODUÇÃO','Esse produtor era o Pharrell Williams. Com o Chad Hugo, ele formava a dupla The Neptunes, que produziu a faixa.',['c02_pharrell']),
 ('A RESPOSTA','A música é Beautiful. E o rapper que trocou Los Angeles pelo Rio era o Snoop Dogg.',['c01_snoop']),
 ('PELO MUNDO','A faixa está em Paid tha Cost to Be da Boss, o sexto álbum de estúdio do Snoop. E o clipe ajudou a espalhar a imagem do Rio para o mundo inteiro.',['c01_snoop','c02_pharrell']),
 ('E VOCÊ?','Você lembrava que esse clipe foi gravado no Rio? Comenta aqui em qual lugar da cidade você gravaria o seu.',['c04_cena']),
],'Beautiful (Snoop Dogg com Pharrell e Charlie Wilson), produzida pelos Neptunes, teve o clipe gravado no Rio de Janeiro em janeiro de 2003, com cenas no Parque Lage, no Leme e na Escadaria Selarón.',
 ['Omelete (17/01/2003)','Last.fm (ficha da música)','Chuck\'s Connection (clipe)','IMDb (clipe de 2003)'],
 ['#snoopdogg','#pharrell','#beautiful','#rio','#dobronxpromundo','#rapvoz'],
 extra={'Snoop Dogg':'Snúp Dóg','Pharrell Williams':'Fárrel Uíliams','Pharrell':'Fárrel','Charlie Wilson':'Tchárli Uílson','Chad Hugo':'Tchéd Rúgo','The Neptunes':'Dâ Néptiuns','Beautiful':'Biútiful','Escadaria Selarón':'Escadaria Selarón','Parque Lage':'Parque Láge','Leme':'Lême','Los Angeles':'Los Ânjeles','single':'síngou'},estrategia='E_no_meio_da_cena')
# 2 · RZO
rot('rv_raiz_031','Um trem lotado virou o primeiro hit de um grupo de Pirituba',[
 ('RAIZ','Um trem lotado de São Paulo virou o primeiro hit de um grupo de rap.',['c03_cena']),
 ('A LINHA','A música falava do trem que leva a periferia da zona oeste até o centro, e do sufoco de quem depende dele todo dia.',['c02_cena']),
 ('O BAIRRO','O grupo era de Pirituba e nasceu nos anos oitenta, num puxadinho de um sobrado do bairro.',['c02_cena','c05_bone']),
 ('O NOME','O nome era uma sigla: Rapaziada da Zona Oeste. Ou, como ficou conhecido, RZO.',['c01_rzo']),
 ('O TRIO','O núcleo era formado por Helião e Sandrão nas rimas e DJ Cia nos toca-discos.',['c01_rzo','c04_vinil']),
 ('O PRIMEIRO DISCO','O primeiro disco, de 1996, trazia O Rap do Trem. Depois veio Todos São Manos, de 1999.',['c04_vinil']),
 ('A LAJE','A laje do Helião virou ponto de encontro do rap paulistano. De moleque começando a nomes como Mano Brown, todo mundo passava por lá.',['c03_cena']),
 ('A FAMÍLIA','O grupo virou uma escola: Negra Li e Calado passaram a integrar a formação.',['c01_rzo','c05_bone']),
 ('A VOLTA','Depois de dez anos parados, eles voltaram aos palcos em 2014 e lançaram música nova até com o grupo americano Bone Thugs-N-Harmony.',['c04_vinil','c01_rzo']),
 ('E VOCÊ?','Do trem lotado à laje cheia, o RZO contou a zona oeste. Qual som deles marcou a sua quebrada? Comenta aqui.',['c03_cena']),
],'O RZO (Rapaziada da Zona Oeste), de Pirituba, nasceu nos anos 80 com Helião, Sandrão e DJ Cia. O primeiro disco (1996) trouxe O Rap do Trem; depois veio Todos São Manos (1999). Voltou aos palcos em 2014.',
 ['Diário do Grande ABC','Rolling Stone Brasil','VICE Brasil (fotos de Alexandre De Maio)','Last.fm (biografia)'],
 ['#rzo','#pirituba','#rapnacional','#raiz','#rapvoz'],
 extra={'RZO':'érre zê ó','Pirituba':'Pirituba','Helião':'Elião','Sandrão':'Sandrão','DJ Cia':'di-djêi Cía','Negra Li':'Negra Lí','Calado':'Calado','Mano Brown':'Mano Bráun','Bone Thugs-N-Harmony':'Bôun Tâgs ên Rármoni','Todos São Manos':'Todos São Manos'},estrategia='F_consequencia')
# 3 · drill
rot('rv_sabia_035','Um estilo de rap nasceu num bairro de Chicago e virou mundial',[
 ('VOCÊ SABIA?','Um estilo de rap nasceu num bairro de Chicago e hoje toca no mundo inteiro.',['c01_cena']),
 ('O LUGAR','Foi no começo dos anos 2010, no South Side, a zona sul de Chicago, onde jovens gravavam e soltavam os próprios clipes na internet.',['c01_cena','c02_cena']),
 ('O SOM','A batida é seca e escura, com o grave da 808 bem marcado e o chimbal acelerado, parente direto do trap.',['c03_808']),
 ('A VOZ','O jeito de rimar é direto, quase sem metáfora, com versos curtos e muita atitude.',['c04_cena']),
 ('O ESTOURO','Em 2012, um garoto de dezesseis anos lançou uma faixa gravada na casa da avó. Ela viralizou e ganhou até remix com Kanye West.',['c03_808','c04_cena']),
 ('O NOME','Ele se chama Chief Keef, e o estilo ficou conhecido como drill.',['c05_balaclava']),
 ('A TRAVESSIA','Do outro lado do oceano, rappers de Londres ouviram e criaram a sua versão, misturando com o grime.',['c02_cena']),
 ('O UK DRILL','O UK drill trouxe um grave que desliza e um ritmo mais quebrado, que depois voltou para os Estados Unidos.',['c03_808','c02_cena']),
 ('NO MUNDO','Hoje tem drill em Nova York, Paris e no Brasil, cada lugar com o seu sotaque.',['c01_cena']),
 ('E VOCÊ?','De um quarto em Chicago para o mundo em pouco mais de dez anos. Você curte drill ou prefere o trap? Comenta aqui.',['c05_balaclava']),
],'O drill nasceu em Chicago no começo dos anos 2010 e ganhou o mundo com I Don\'t Like (2012), de Chief Keef. Em Londres, virou UK drill, misturado ao grime, e voltou aos EUA com sotaque próprio.',
 ['NME (história do drill)','MusicRadar (guia do drill)','MasterClass (guia do drill)','PBS (drill no mundo)','Red Bull (UK drill)'],
 ['#drill','#ukdrill','#chicago','#vocesabia','#rapvoz'],
 extra={'Chicago':'Xicágo','South Side':'Sáuth Sáid','Chief Keef':'Tchíf Kíf','drill':'dríl','UK drill':'iú kei dríl','Kanye West':'Kânie Uést','grime':'gráim','trap':'trép','808':'oito zero oito','Paris':'Paris'},estrategia='D_revelacao_tardia')
# 4 · Duquesa
rot('rv_mulheres_034','Ela vendeu feijoada antes de virar uma das maiores vozes do rap',[
 ('MULHERES NO MIC','Ela já vendeu feijoada e trabalhou em telemarketing. Hoje lota shows pelo Brasil.',['c03_coroa']),
 ('A CIDADE','Ela nasceu em Feira de Santana, no interior da Bahia, em primeiro de maio de 2000.',['c02_cena']),
 ('O COMEÇO','Aos quinze anos, em 2015, fez a primeira participação numa música, com um grupo da cidade.',['c04_cena','c05_microfone']),
 ('O CORRE','Antes da música dar certo, cursou publicidade e trabalhou em loja de departamento. Ela mesma contou que enfrentou muito preconceito e deboche no caminho.',['c02_cena']),
 ('O SIGNO','Por ter nascido em maio, é de Touro, como a mãe. E transformou o signo num universo inteiro, com nome de disco, turnê e tudo.',['c03_coroa']),
 ('O PRIMEIRO DISCO','Em junho de 2023, lançou Taurus, com oito faixas, como 99 Problemas e Única.',['c05_microfone','c03_coroa']),
 ('O SEGUNDO','Em 2024 veio Taurus, Volume 2, pelo selo Boogie Naipe. Até o fim daquele ano, o disco já passava de 176 milhões de streams.',['c04_cena']),
 ('O NOME','O nome de registro é Jeysa Ribeiro. Mas o Brasil conhece como Duquesa.',['c01_duquesa']),
 ('SEM SAIR DA BAHIA','E ela fez questão de mostrar que dá para crescer fora do eixo Rio–São Paulo, falando de autoestima e de identidade da mulher negra.',['c01_duquesa','c02_cena']),
 ('E VOCÊ?','Da feijoada ao palco: qual música da Duquesa você mais ouve? Comenta aqui.',['c03_coroa']),
],'Duquesa (Jeysa Ribeiro) nasceu em Feira de Santana (BA) em 1º/05/2000, começou em 2015 e lançou Taurus (2023) e Taurus, Vol. 2 (2024), pelo selo Boogie Naipe, que passou de 176 milhões de streams.',
 ['Rolling Stone Brasil','Billboard Brasil','Alma Preta (15/12/2024)','O Povo'],
 ['#duquesa','#taurus','#rapbaiano','#mulheresnomic','#rapvoz'],
 extra={'Duquesa':'Duquêsa','Jeysa Ribeiro':'Djêisa Ribeiro','Feira de Santana':'Feira de Santana','Taurus':'Táurus','99 Problemas':'noventa e nove Problemas','Boogie Naipe':'Búgui Náipe','Mano Brown':'Mano Bráun','streams':'strím','telemarketing':'telemárketing'},estrategia='G_contraste')
# 5 · Taça das Favelas
rot('rv_quebrada_035','O maior campeonato de futebol entre favelas do mundo é brasileiro',[
 ('QUEBRADA QUE TRANSFORMA','O maior campeonato de futebol entre favelas do mundo nasceu no Rio, em 2012.',['c05_bola']),
 ('O COMEÇO','A primeira edição reuniu oitenta seleções formadas por moradores de favelas cariocas, num campo no bairro de Padre Miguel.',['c01_cena']),
 ('QUEM ORGANIZA','Por trás está a CUFA, a Central Única das Favelas, que tem entre os fundadores nomes do hip-hop, como a rapper Nega Gizza.',['c02_cena','c03_taca']),
 ('A PENEIRA','Cada favela monta sua seleção com peneiras abertas para jovens, meninos e meninas.',['c04_chuteira']),
 ('O CRESCIMENTO','Com o tempo, o torneio se espalhou: Minas Gerais, Paraná, São Paulo, Ceará, Santa Catarina e vários outros estados, cada um com a sua edição.',['c01_cena','c05_bola']),
 ('NO PACAEMBU','Em São Paulo, a primeira final foi no Pacaembu, com o estádio cheio e o Cafu como embaixador.',['c02_cena']),
 ('AS MENINAS','Nas edições estaduais, as meninas têm campeonato próprio. Em São Paulo, a final feminina abriu a decisão no estádio.',['c04_chuteira','c03_taca']),
 ('O RESULTADO','Segundo a CUFA, cerca de quinhentos jovens chegaram ao futebol profissional depois de passar pela competição, mudando a vida de muitas famílias.',['c03_taca']),
 ('O NOME','O nome do campeonato você já deve ter ouvido: é a Taça das Favelas.',['c03_taca','c05_bola']),
 ('E VOCÊ?','Bola, peneira e sonho na mesma quebrada. A sua comunidade já teve time na Taça das Favelas? Comenta aqui.',['c05_bola']),
],'A Taça das Favelas, organizada pela CUFA desde 2012, é considerada o maior torneio de futebol entre favelas do mundo. Começou no Rio, se espalhou pelo país e, segundo a CUFA, cerca de 500 jovens já chegaram ao futebol profissional por ela.',
 ['Meio & Mensagem (13/01/2012)','Lance! (Taça das Favelas Nacional)','Brasil de Fato (2024)','Gazeta Esportiva','Prefeitura de Jundiaí'],
 ['#tacadasfavelas','#cufa','#futebol','#quebradaquetransforma','#rapvoz'],
 extra={'Nega Gizza':'Nega Guíza','CUFA':'Cúfa','Padre Miguel':'Padre Miguel','Pacaembu':'Pacaembu','Cafu':'Cafú'},estrategia='F_consequencia')
