# Feed do Instagram @rapvoz: como publicar

Duas publicações por dia no **feed principal** (grade), sempre alternando:
- **11h**: post de **frase** (fundo preto, `tipo: "frase"`)
- **21h**: **foto** de frase na rua (`tipo: "foto"`)

Os Reels continuam em outra tarefa (13h e 18h, só na aba Reels). Esta tarefa não mexe neles.

## Regra de ouro
**Só publica item que o Gabriel APROVOU no painel "Fila do feed RapVoz".** Sem aprovação, não publica, nem se a fila estiver vazia.

## Onde está cada coisa
- `feed/itens.json`: todos os posts (id, tipo, img, legenda, data/hora planejadas).
- `feed/img/<id>.jpg`: imagem final (JPG, até 1080×1350). URL pública:
  `https://raw.githubusercontent.com/nasrgabrieldd-bit/rapvozofi/main/feed/img/<id>.jpg`
- `feed/publicados.json`: lista do que já saiu (`id`, `ig_media_id`, `permalink`, `publicado_em`).
- Aprovações: banco de dados do painel (artefato slug `45197b80-8a73-4cc7-92f2-dc65bb39d9b9`, coleção `revisao`, um documento por id com `status` "aprovado" ou "recusado" e `obs`).
  Ler com a ferramenta de artefatos `db_list` (slug acima, collection `revisao`).
  Se essa ferramenta não existir na sessão, use `feed/aprovados.json` (lista de ids aprovados, mantida pelo Claude na conversa principal). Se nenhum dos dois estiver disponível, **não publique** e avise.

## Passo a passo de cada execução
1. Descubra o turno pelo horário de Brasília: antes das 15h = frase; depois = foto.
2. Se já saiu um item desse tipo hoje (veja `publicados.json`), não publique.
3. Escolha, na ordem de `itens.json` (ordem por `data`+`hora` primeiro, depois os sem data), o **primeiro** item do tipo do turno com status "aprovado" e que não esteja em `publicados.json`.
   - Se o item tiver `obs` pedindo mudança (ex.: "trocar hashtag", "legenda: ..."), aplique só mudanças simples e claras na legenda; se a observação for ambígua, pule o item e avise.
4. Confira `curl -sI` da URL raw da imagem (HTTP 200).
5. Publique pelo Composio, conta **`instagram_beeway-gabi`** (o @rapvoz, ig_user_id `29072264165806303`; nunca outra conta):
   a) `INSTAGRAM_POST_IG_USER_MEDIA` com `ig_user_id`, `image_url` = URL raw, `caption` = legenda do item (# normal, nunca %23; manter as linhas em branco).
   b) `INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH` com o `creation_id`.
   c) `INSTAGRAM_GET_IG_MEDIA` com `fields=id,permalink,timestamp,media_type,caption` para confirmar.
6. Acrescente em `publicados.json`, commit e push (mensagem terminando em `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`).
7. Aviso curto ao Gabriel: o que saiu, o link, quantos aprovados ainda restam de cada tipo. Se restarem menos de 4 aprovados de um tipo, avise para ele aprovar mais no painel.

Nunca diga que publicou sem a confirmação do passo 5c. Nunca publique mais de 1 item por execução.
