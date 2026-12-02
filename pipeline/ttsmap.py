import re, json, os, glob
from PIL import Image
QMAP={'raiz':('raiz','#FFD500'),'faixa':('por_tras_da_faixa','#E93335'),'sabia':('voce_sabia','#32E65A'),
'quebrada':('quebrada_que_transforma','#0057FF'),'bronx':('do_bronx_pro_mundo','#E53935'),'mulheres':('mulheres_no_mic','#7C3AED')}
KIT='/home/claude/kit_rapvoz/rapvoz_identidade/'
IMG='/home/claude/entrega2/'
LOOPS={'rv_sabia_001','rv_bronx_001','rv_sabia_002','rv_bronx_002','rv_mulheres_003'}
TTS=[(r'\bhip[- ]hop\b','rip róp'),(r'\bRapVoz\b','Répi Vóz'),(r"\bMC's\b",'emecês'),(r'\bMCs\b','emecês'),(r'\bMC\b','emecê'),
(r'\bDJs?\b','di-djêi'),(r'\bbreaking\b','brêiquin'),(r'\bbreaks?\b','brêiqui'),(r'\bB-Boy\b','bi-bói'),(r'\bB-Girl\b','bi-gârl'),
(r'\brappers\b','répers'),(r'\brapper\b','répper'),(r"\bRapper's Delight\b",'Répers Dilait'),(r'\brap\b','rép'),(r'\bRap\b','Rép'),
(r'\bKendrick Lamar\b','Kéndrick Lamár'),(r'\bDAMN\.','Dém.'),(r'\bPulitzer\b','Púlitzer'),(r'\bCompton\b','Cómpton'),(r'\bGrammys?\b','Grémis'),
(r'\bThe Miseducation of Lauryn Hill\b','De Misedjiukêichon óv Lórin Ril'),(r'\bLauryn Hill\b','Lórin Ril'),(r'\bLauryn\b','Lórin'),(r'\bFugees\b','Fudjís'),
(r'\bMissy Elliott\b','Míssi Éliot'),(r'\bMissy\b','Míssi'),(r'\bPortsmouth\b','Pórtsmuf'),(r'\bBarclays Center\b','Bárcleis Cênter'),(r'\bBrooklyn\b','Brúclin'),
(r'\bQueen Latifah\b','Cuín Latífa'),(r'\bTimbaland\b','Tímbalend'),(r'\bGet Ur Freak On\b','Guét iór Frík Ón'),(r'\bThe Rain\b','De Rêin'),
(r'\bWillie Nelson\b','Uíli Nélson'),(r'\bSheryl Crow\b','Chéril Crôu'),(r'\bKate Bush\b','Kêit Búch'),(r'\bRock and Roll\b','Róck end Rôl'),
(r'\bHall da Fama\b','Ról da Fama'),(r'\bPlace de la Concorde\b','Plás de la Concórd'),(r'\bPhil Wizard\b','Fil Uízard'),(r'\bPhilip\b','Fílip'),
(r'\bDany Dann\b','Dâni Dan'),(r'\bLos Angeles\b','Los Ândjeles'),(r'\bSugarhill Gang\b','Chúgar Ril Guéng'),(r'\bSedgwick Avenue\b','Sédjuik Évenu'),
(r'\bCindy Campbell\b','Cíndi Câmbel'),(r'\bCindy\b','Cíndi'),(r'\bClive Campbell\b','Cláiv Câmbel'),(r'\bKool Herc\b','Kúl Rérc'),(r'\bHerc\b','Rérc'),
(r'\bCoke La Rock\b','Côuk La Róck'),(r'\brhythm and poetry\b','rídam end pôuetri'),(r'\bBelchior\b','Belquiór'),(r'\bPabllo Vittar\b','Pablo Vitar'),
(r'\bAmarElo\b','Amarelo'),(r'\bVL 2\b','vê éle dois'),(r'\bCUFA\b','Cúfa'),(r'\bAthayde\b','Ataíde'),(r'\bMV Bill\b','eme vê Bil'),
(r'\bNega Gizza\b','Nêga Guíza'),(r'\bNegra Li\b','Nêgra Lí'),(r'\bRZO\b','érre zê ó'),(r'\bDjonga\b','Djônga'),(r'\bLiniker\b','Líniker'),
(r'\bGloria Groove\b','Glória Grúv'),(r'\bComvest\b','Comvést'),(r'\bAlphonsus\b','Alfônsus'),(r'\bGuimaraens\b','Guimarães'),(r'\bLeminski\b','Lemínski'),
(r"\bBrô\b",'Brô'),(r'\bKaiowá\b','Caiouá'),(r'\bAlok\b','Alóqui'),(r'\bKelvin\b','Kélvin'),(r'\bCharlie\b','Chárli'),(r'\bRock in Rio\b','Róck in Ríu'),
(r'\bSunset\b','Sânset'),(r'\bMC Jack\b','emecê Djék'),(r'\bBlack\b','Bléc'),(r'\bFunk\b','Fânqui'),(r'\bthe Rapper\b','de Répper'),
(r'\bVictor Montalvo\b','Víctor Montalvo'),(r'\bB-Boy Victor\b','bi-bói Víctor'),(r'\bmixtape\b','mikstêip'),(r'\bsample\b','sêmpou'),
(r'\bJogos Olímpicos\b','Jogos Olímpicos'),(r'\bShow\b','Chou'),(r'\bTata\b','Tata'),(r'\bNova Jersey\b','Nova Djérsei'),
]
def tts(s):
    for a,b in TTS: s=re.sub(a,b,s)
    s=s.replace('"','').replace('“','').replace('”','')
    return s
