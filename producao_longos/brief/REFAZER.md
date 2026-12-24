# Refazer roteiro longo (RapVoz) — instruções comuns

Os roteiros originais dos 5 longos foram perdidos. As IMAGENS já foram geradas pelo Codex a partir de /home/claude/longos2/pedidos/pedido_codex_LN.txt. O novo roteiro TEM de encaixar nessas imagens: use os mesmos códigos LN_1..LN_k com o mesmo assunto descrito no pedido, na ordem aproximada do pedido, e use cada um pelo menos uma vez (pode reutilizar).

Leia antes: /home/claude/longos2/brief/LONGO_BRIEF.md (formato e regras, obrigatório), /home/claude/longos2/brief/RETENCAO.md, /home/claude/longos2/brief/DIVERSIDADE.md e o seu pedido_codex_LN.txt (lista de imagens + referências). A ideia original do vídeo está em /home/claude/longos2/brief/LONGOS_IDEIAS.md.

Regras extra (aprendidas):
- 3.500 a 3.900 palavras de narração (≈ 20–23 min). Menos de 3.400 = reprovado.
- Narração limpa: o texto falado NÃO pode ter notas de direção. Proibido "[motion: …]", "[CORTE SECO …]", "+", "+ título …" no meio do parágrafo. Cada parágrafo termina com UMA ou DUAS tags permitidas: [CODEX: LN_k …], [BANCO: busca em inglês], [PRINT: veículo · URL], [GRÁFICO: tipo · dados], [FICHA: NOME · descrição]. Nada mais entre colchetes.
- Use os capítulos indicados abaixo (mesmos títulos), porque as imagens e a descrição do YouTube seguem eles.
- Datas de hoje: 24/12/2026. Busque fatos recentes (2025–2026) e confira que continuam valendo.
- Ferramentas grátis apenas: WebSearch (mode "standard") e WebFetch. Nada pago, nada de Composio. Wikipedia e wikis não são fonte. O Povo não usar.
- Nunca falar mal de ninguém; sem crime/polícia/prisão/escândalo; sem letra de música (nem um verso); sem juízo de valor pejorativo; nada racista, homofóbico, xenofóbico, machista, de preconceito regional/religioso/de classe.
- Números por extenso. Seção "Pronúncia (TTS)" com grafias fonéticas para nomes estrangeiros e siglas.
- Entregue as seções: título, frase da capa, duração, Capítulos, Pronúncia (TTS), Narração, Prints de matéria, Buscas de banco (Pexels, 20–25 em inglês, ligadas às tags BANCO), Fontes (checagem: cada fato → 2 URLs, ou 1 com "segundo X" no texto), Riscos e decisões. NÃO repita o pedido de imagens nem as referências.
- Depois de escrever, faça VOCÊ MESMO uma revisão: conte as palavras da narração (só texto falado, sem tags) com Python e confira que cada número e data da narração aparece na seção Fontes.

Salve em /home/claude/longos2/LN.md e responda em 4 linhas: palavras, capítulos, imagens usadas (de quantas), riscos.
