import sys; sys.path.insert(0,'/home/claude/rv/lote2'); from base import rot
X={'GTA VI':'gê tê á seis','GTA':'gê tê á','The Album':'Dâ Álbum','Grand Theft Auto VI':'Grând Théft Óto seis','Atlantic Records':'Atlântic Récords','Travis Scott':'Trévis Scót','RHYNO':'Ráino','Yung Lean':'Iâng Lín','Future':'Fiútcher','Metro Boomin':'Métrou Búmin',"That's It":'Dérts Ít','Playboi Carti':'Plêiboi Cárti','Gunna':'Gâna','Take-Two':'Têik Tchú','Rockstar':'Róckstar','Dua Lipa':'Dúa Lípa','Justice':'Djâstiss'}
rot('rv_gta_008','34 músicas feitas para o GTA VI saíram num disco de verdade',[
 ('RAP & GTA · EP. 8','Trinta e quatro músicas feitas para o GTA VI saíram num disco de verdade.',['c03_cd']),
 ('O RECORDE','Primeiro, o tamanho da coisa: segundo a Take-Two, o jogo vendeu 3,79 bilhões de dólares só no primeiro dia.',['c01_cena']),
 ('O ANÚNCIO','Dois meses antes, em 17 de setembro, a Rockstar anunciou Grand Theft Auto VI The Album, feito com a Atlantic Records.',['c02_cena']),
 ('O FORMATO','Não é coletânea de sucessos antigos. São trinta e quatro faixas novas, exclusivas, em streaming, vinil e CD.',['c05_vinil','c03_cd']),
 ('OS PRIMEIROS','No dia do anúncio, seis músicas já estavam disponíveis. E antes do jogo sair vieram outros singles, como RHYNO, do Travis Scott.',['c04_cena']),
 ('O TRIO','E também That\'s It, do sueco Yung Lean com dois nomes grandes do rap americano, Future e Metro Boomin.',['c04_cena','c05_vinil']),
 ('A LISTA','Dias antes do jogo, fotos do vinil vazaram e a lista completa veio a público. No rap, tem ainda Playboi Carti e Gunna.',['c02_cena','c03_cd']),
 ('NO MESMO DIA','O disco chegou junto com o jogo, em novembro. Quem não joga também pode ouvir a trilha.',['c01_cena']),
 ('A MUDANÇA','A lógica mudou: antes, o GTA usava músicas que já existiam. Agora, artistas grandes lançam música nova pelo jogo.',['c05_vinil','c04_cena']),
 ('E VOCÊ?','E você, já ouviu o disco do GTA VI? Comenta qual faixa entrou na sua playlist.',['c03_cd']),
],'Grand Theft Auto VI: The Album, feito pela Rockstar com a Atlantic Records, foi anunciado em 17/09/2026 com 34 faixas novas e exclusivas e saiu junto com o jogo, em novembro. Tem Travis Scott, Yung Lean com Future e Metro Boomin, Playboi Carti e Gunna. O jogo vendeu US$ 3,79 bilhões no primeiro dia, segundo a Take-Two.',
 ['Red Bull (anúncio do álbum)','Revolt (34 faixas, 2026)','DJ Mag (lista completa, 16/11/2026)','Anadolu Agency (vendas do primeiro dia, 23/11/2026)'],
 ['#gta6','#gtavi','#travisscott','#rap','#trilhasonora','#rapnogta','#rapvoz'], extra=X, estrategia='F_consequencia')
