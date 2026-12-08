import sys; sys.path.insert(0,'/home/claude/rv/lote2'); from base import rot
X={'Trick Daddy':'Trík Dédi','Trick':'Trík','Trina':'Trína','Dirty South Classics':'Dârti Sáuth Clássics','Vice City':'Váice Síti','Leonida':'Leoníida','Miami':'Maiâmi','DJ Khaled':'Di-djêi Kháled','Rick Ross':'Rík Róss','Pitbull':'Pitbúl','Gucci Mane':'Gútchi Mêin','Lil Wayne':'Lil Uêin','T.I.':'Tí Ái','Three 6 Mafia':'Thrí Six Máfia','Rockstar':'Róckstar','GTA VI':'gê tê á seis','The Tap In':'Dâ Tép In','Born N Raised':'Bórn ên Rêizd','Atlanta':'Atlânta','Memphis':'Mémfis','Nova Orleans':'Nova Orleãns'}
rot('rv_gta_002','Quem comanda a rádio de rap do GTA VI? Dois nomes reais de Miami',[
 ('RAP & GTA · EP. 2','Quem comanda a rádio de rap do GTA VI? Dois nomes reais de Miami.',['c03_radio']),
 ('A RÁDIO','A estação se chama Dirty South Classics. Só toca clássicos do rap do sul dos Estados Unidos.',['c03_radio','c05_caixa']),
 ('PISTA 1','Primeira pista: o jogo se passa em Leonida, a versão da Rockstar para a Flórida. E Vice City é a Miami do GTA.',['c02_cena']),
 ('A PLAYLIST','São 39 músicas, a maioria dos anos noventa e dois mil, de Atlanta, Memphis, Nova Orleans e Miami.',['c05_caixa']),
 ('NO MAPA','Tem T.I., Lil Wayne e Three 6 Mafia, o rap do sul inteiro numa estação só.',['c04_cena','c05_caixa']),
 ('PISTA 2','Segunda pista: um dos locutores está em Born N Raised, faixa do DJ Khaled com Rick Ross e Pitbull, todos ligados a Miami.',['c04_cena']),
 ('PISTA 3','E a outra metade da dupla é uma rapper que gravou com ele ainda nos anos noventa.',['c02_cena','c04_cena']),
 ('A RESPOSTA','São Trick Daddy, que no jogo atende só por Trick, e Trina, fazendo ela mesma. Dois nomes da história do rap de Miami.',['c01_trick_trina']),
 ('BÔNUS','A rádio ainda tem um programa extra, o The Tap In, com participação do Gucci Mane.',['c01_trick_trina','c03_radio']),
 ('E VOCÊ?','E aí, qual clássico do rap do sul não pode faltar nessa rádio? Deixa a sua lista nos comentários.',['c02_cena']),
],'No GTA VI (lançado em 19/11/2026), a rádio Dirty South Classics é apresentada por Trick Daddy e Trina, dois nomes do rap de Miami. São 39 músicas do rap do sul dos EUA, de Atlanta a Nova Orleans, e ainda o programa The Tap In, com Gucci Mane.',
 ['Rockstar Games (site oficial do GTA VI, 08/10/2026)','Video Games Chronicle (DJs e apresentadores do GTA 6)','GamePro (lista da Dirty South Classics)','Revolt (anúncio dos locutores)'],
 ['#gta6','#gtavi','#trickdaddy','#trina','#rap','#rapnogta','#rapvoz'], extra=X, estrategia='B_pergunta_pistas')
