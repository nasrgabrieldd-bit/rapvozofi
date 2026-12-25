# Rotina diária do YouTube (RapVoz)

Meta do Gabriel: **todo dia, pelo menos 4 Shorts e 2 vídeos longos públicos no YouTube.** O TikTok continua no Schedule & Chill (S&C) do jeito que está e nunca é mexido por esta rotina.

> **Atenção (25/12/2026):** a fila de YouTube do S&C foi reorganizada em 25/12 00h44 por outra sessão (`producao_longos/plano_fila_yt.json`): 2 envios a cada 2 dias, às 12h e 17h (públicos 13h e 18h), mais longos novos fora da rotina (ex.: S&C 34696). Os horários 05:06/05:08/05:10 da tabela abaixo não valem mais para esses posts. Até o Gabriel confirmar o plano novo, a rotina não aplica o plano B a posts movidos por esse plano (não é falha de cota) e não põe no Buffer itens que estejam na fila do S&C (`canal_yt` "sc").

## Como os envios estão divididos (desde 09/12/2026)

| O quê | Ferramenta | Horário de envio | Fica público |
|---|---|---|---|
| Short 1 e 2 do dia | Buffer (canal "Rap Voz" 6b18d21d5ead0a865d663830, org 6b18d20a47ed1e7692870f32) | 13h e 18h (público na hora) | 13h e 18h |
| Longo A | S&C conta 478 | 05:06 (privado) | 13h (ou 15h se for especial) |
| Longo B | S&C conta 478 | 05:08 (privado) | 17h |
| Short 3 do dia | S&C conta 478 | 05:10 (privado) | 16h |

Limites que motivaram isso:
- **O próprio canal do YouTube aceita só ~5 envios em 24 horas corridas** (somando S&C, Buffer e Studio). Acima disso o Buffer dá erro "The daily posting limit for this channel has been reached" e o post se perde. Por isso o plano é 5 por dia: 2 longos + 3 Shorts. Os Shorts das 15h ficam com status "sem_vaga" no json. Quando o Gabriel liberar os recursos avançados no YouTube Studio (limite maior), voltar para 3 Shorts no Buffer (13h, 15h, 18h).
- S&C: a cota de envio do YouTube é dividida entre todos os usuários e renova ~05:05 de Brasília. Na prática o canal consegue **~3 envios por dia, logo depois de 05:05**. Envio marcado para depois disso é empurrado para 05:05 do dia seguinte e, após 3 dias, falha.
- Buffer (grátis): **no máximo 3 posts de YouTube por dia** e **10 posts na fila** ao todo. Não põe playlist nem miniatura.

Arquivos:
- `youtube/shorts_buffer.json`: fila de Shorts. `canal_yt` = "buffer" ou "sc". Itens "buffer" têm `buffer_due`, `buffer_post`, `video_url`; itens "sc" têm `sc_youtube_post` e `yt_publica`.
- `youtube/publicacao.json`: longos (`post_id` do S&C, `sobe_privado`, `fica_publico`).

## O que a rotina faz (tarefa agendada às 05:4x)

1. **Envios de hoje no S&C.** Para cada post do S&C com YouTube (conta 478) marcado para hoje entre 05:00 e 05:20, chame `get_post`. Publicado = ok. Se ainda estiver pendente com horário movido para amanhã, ou com falha:
   - Tente o plano B pelo Composio (conta `youtube_awest-staver`, a única do canal Rap Voz): `YOUTUBE_UPLOAD_VIDEO` como privado, com o mesmo título, descrição, tags e categoria; depois defina `publishAt` para o horário previsto (status privado). URL do vídeo: Shorts em `https://raw.githubusercontent.com/nasrgabrieldd-bit/rapvozofi/main/videos/<vid>.mp4` quando existir; senão procure o arquivo na biblioteca do S&C (`browse_media`) e use o link files.schedulenchill.com.
   - Só se o Composio confirmar o envio: apague o post do S&C (`delete_post`, é reversível) para ele não subir de novo amanhã, e anote o videoId no json.
   - Se o Composio também falhar (cota), avise o Gabriel na hora (notificação) dizendo qual vídeo e o horário em que deveria ficar público, para ele subir pelo YouTube Studio.
2. **Conferir ontem.** Conte o que ficou público ontem: posts do Buffer com status `sent` (list_posts com dueAt de ontem) + posts S&C conta 478 publicados. Meta atual: 3 Shorts e 2 longos (limite do canal). Registre em `youtube/conferencia.md` (uma linha por dia).
3. **Reabastecer o Buffer.** Veja quantos posts estão agendados (list_posts status scheduled). Enquanto houver menos de 10, pegue o próximo item da fila com `canal_yt` "buffer" e status "pendente" (ordem de `buffer_due`, só horários no futuro e no máximo 2 por dia no Buffer, às 13h e 18h; o item das 15h vira "sem_vaga" e tem o YouTube tirado do S&C):
   - `upload_asset` com o `video_url` (ou link da biblioteca do S&C) e `create_post` (customScheduled, dueAt com -03:00, metadata.youtube {type short, title, categoryId do item, privacy public, madeForKids false, isAiGenerated true}; texto = description do item, # normal, nunca %23).
   - Depois de criado, tire o YouTube do post S&C correspondente: `update_post(post_id=sc_post, account_ids=[477])`. Confira que a resposta mostra só TikTok.
   - Grave `buffer_post` e status "agendado_buffer".
4. **Dias com menos de 4 Shorts.** Para os próximos 7 dias, conte Shorts previstos (Buffer + S&C). Se algum dia tiver menos de 4, avise o Gabriel (falta produzir vídeo). Se um dia tiver mais de 3 itens "buffer", passe o excedente para o slot S&C das 05:10/16h de um dia sem 4º Short (duplicate_post do post original, conta só 478, privado com publish_at 16h, título/descrição/tags/categoria/playlist do item).
5. Commit e push dos json (mensagem terminando com as linhas de coautoria) e um aviso curto ao Gabriel: o que saiu ontem (x/4 Shorts, y/2 longos), qualquer falha e o que foi feito.

Regras: nunca dizer que algo foi publicado sem confirmação da API; não mexer em post do TikTok; não apagar nada que não seja o post do S&C já substituído pelo Composio; senhas e tokens nunca no repositório.
