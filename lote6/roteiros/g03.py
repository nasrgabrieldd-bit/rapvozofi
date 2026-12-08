import sys; sys.path.insert(0,'/home/claude/rv/lote2'); from base import rot
X={'Dr. Dre':'Dóctor Drê','Dre':'Drê','GTA Online':'gê tê á Ónlaine','GTA V':'gê tê á cinco','GTA':'gê tê á','The Contract':'Dâ Côntract','Franklin':'Fránklin','Snoop Dogg':'Snúp Dóg','Eminem':'Éminem','Anderson .Paak':'Ânderson Pák','Busta Rhymes':'Bâsta Ráimes','Nipsey Hussle':'Nípsi Râssel','Compton':'Cômpton','Rockstar':'Róckstar','Los Santos':'Los Sântos'}
rot('rv_gta_003','Em 2021, músicas inéditas do Dr. Dre estrearam dentro de um videogame',[
 ('RAP & GTA · EP. 3','Em 2021, músicas inéditas do Dr. Dre estrearam dentro de um videogame.',['c01_dre']),
 ('SEIS ANOS','O último álbum dele era Compton, de 2015. Seis anos sem faixa nova com o nome dele.',['c02_cena']),
 ('A PISTA','Em outubro de 2021, o Snoop Dogg avisou numa entrevista que o Dre estava fazendo música para o GTA.',['c04_cena']),
 ('O ANÚNCIO','Em dezembro veio The Contract, uma expansão grátis do GTA Online, com o próprio Dr. Dre no elenco.',['c01_dre','c04_cena']),
 ('A MISSÃO','Na história, o celular do Dre some, cheio de músicas inéditas. E quem vai atrás é o Franklin, do GTA V.',['c03_hd']),
 ('O FRANKLIN','Anos depois do GTA V, o Franklin agora tem uma agência que resolve problemas de famosos em Los Santos.',['c02_cena','c03_hd']),
 ('O DETALHE','Mas tem um detalhe: no lançamento, as faixas não estavam nos aplicativos de música. Só dava para ouvir jogando.',['c05_fone']),
 ('A ESTREIA','No dia 15 de dezembro de 2021, a expansão saiu com seis faixas novas do Dr. Dre.',['c05_fone','c01_dre']),
 ('OS CONVIDADOS','Nelas aparecem Eminem, Snoop Dogg, Busta Rhymes, Anderson .Paak e Nipsey Hussle. Só depois disso as músicas chegaram aos aplicativos de streaming.',['c03_hd','c02_cena']),
 ('E VOCÊ?','E quem ajudou a levar o Dre para o GTA é assunto de outro episódio. Você jogou essa missão? Conta nos comentários.',['c01_dre']),
],'Em 15/12/2021, a expansão The Contract do GTA Online trouxe seis faixas inéditas do Dr. Dre, com Eminem, Snoop Dogg, Busta Rhymes, Anderson .Paak e Nipsey Hussle. Na história, Franklin, do GTA V, recupera o celular do Dre cheio de músicas inéditas. Só depois as faixas chegaram ao streaming.',
 ['Pitchfork via uDiscover Music (seis faixas, 2021)','PC Gamer (anúncio de The Contract, 2021)','DJ Mag (lançamento, 15/12/2021)','AllHipHop (faixas só no jogo, 2021)','Screen Rant (faixas no streaming)'],
 ['#gta','#gtaonline','#drdre','#franklin','#rap','#rapnogta','#rapvoz'], extra=X, estrategia='F_consequencia')
