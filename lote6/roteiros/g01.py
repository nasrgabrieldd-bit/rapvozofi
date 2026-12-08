import sys; sys.path.insert(0,'/home/claude/rv/lote2'); from base import rot
X={'Young Maylay':'Iâng Mêilêi','Maylay':'Mêilêi','Chris Bellard':'Críss Belárd','San Andreas':'San Andréas','Grand Theft Auto':'Grând Théft Óto','GTA':'gê tê á','CJ':'ci djêi','Carl Johnson':'Cárl Djónson','Rockstar':'Róckstar','DJ Pooh':'di-djêi Pú','Los Angeles':'Los Ânjeles','The Original Mixtape':'Dâ Oríginal Mikstêip','mixtape':'mikstêip','Samuel L. Jackson':'Sâmuel Él Djéksson','Ice-T':'Áice Tí','Chuck D':'Tchâk Dí','GameSpot':'Gueim Spót','Franklin':'Fránklin'}
rot('rv_gta_001','O CJ do San Andreas era rapper de verdade',[
 ('RAP & GTA · EP. 1','O CJ do San Andreas era rapper de verdade. E ele ganhou o papel por causa de uma ligação.',['c01_maylay']),
 ('QUEM É','O nome dele é Chris Bellard, o Young Maylay, um rapper de Los Angeles que estava começando a carreira.',['c01_maylay','c02_cena']),
 ('A LIGAÇÃO','Ele estava trabalhando em Nova York quando ligou para o produtor DJ Pooh, e os dois ficaram conversando sobre música.',['c04_fita']),
 ('NO VIVA-VOZ','O que ele não sabia: a ligação estava no viva-voz, numa reunião com a equipe da Rockstar, a produtora do jogo.',['c03_cena']),
 ('O TESTE','Gostaram da voz. Ele foi chamado para um teste e, algumas semanas depois, ganhou o papel principal.',['c03_cena','c01_maylay']),
 ('VOZ E CORPO','No jogo de 2004, Maylay fez a voz e também a captura de movimentos do CJ, o Carl Johnson.',['c05_bike']),
 ('ELENCO DE PESO','O resto do elenco tinha nomes como Samuel L. Jackson, Ice-T e Chuck D. E o protagonista era um rapper quase desconhecido.',['c02_cena']),
 ('A MIXTAPE','Em 2005, ele lançou a San Andreas The Original Mixtape, aproveitando a fama do personagem.',['c04_fita']),
 ('E TEM MAIS','E essa não é a única ligação de família entre o rap e o GTA. Essa história fica para outro episódio.',['c05_bike','c01_maylay']),
 ('E VOCÊ?','Você sabia que o CJ era rapper? Comenta aqui qual missão do San Andreas você nunca esqueceu.',['c02_cena']),
],'Young Maylay (Chris Bellard), rapper de Los Angeles, foi escolhido para dar voz e movimentos ao CJ de GTA San Andreas (2004) depois de uma ligação com DJ Pooh que estava no viva-voz numa reunião da Rockstar.',
 ['GameSpot (elenco de San Andreas, 2004)','Gameranx (2025)','Rolling Stone (20 anos de San Andreas)','IMDb (créditos do jogo)'],
 ['#gta','#sanandreas','#cj','#rap','#rapnogta','#rapvoz'], extra=X, estrategia='S_G_contraste')
