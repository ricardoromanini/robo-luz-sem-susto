# Pedido de auditoria do TikTok (Content Posting API — Direct Post)

Preenchido em 30/09/2026 no portal developers.tiktok.com (app "Luz Sem Susto Robo", versão Production).
Demonstração gravada no Sandbox "testes" com a conta @luz.sem.susto privada (regra do TikTok para apps não auditados).

## Texto enviado (explicação dos produtos e escopos)

Luz Sem Susto Robo is an internal tool used only by the owner of the TikTok account @luz.sem.susto, an educational page about Brazilian electricity bills. We produce our own short videos; the owner reviews each one and then opens a private, signed link to our posting page (luz-sem-susto-painel.ricardoromanini9.workers.dev).
Login Kit / user.info.basic: the owner connects his TikTok account once; the posting page shows his nickname and avatar so he sees which account will receive the post.
Content Posting API / video.publish + video.upload: on the posting page the owner previews the video, edits the caption, must choose who can view it (no default, options from creator_info), sets comments/duet/stitch (off by default, disabled when not allowed), may disclose commercial content, sees the Music Usage Confirmation and taps "Post to TikTok". Only then the file is uploaded (FILE_UPLOAD, is_aigc=true) and the status is shown. Nothing is posted without this action.

## Depois da aprovação
- Trocar em paginas/energia-em-casa/config.yaml: plataformas.tiktok.modo_api de rascunho para painel.
- O robô passa a mandar no Telegram o link do painel; o dono escolhe a privacidade e toca em Publicar.
- Trocar as chaves do painel (TIKTOK_CLIENT_KEY/SECRET) pelas da versão Production e reconectar a conta (/conectar).

## Recusa de 06/10/2026 e novo pedido (ENVIADO em 21/12/2026, em análise)
Motivos: (1) ícone do app diferente do ícone/favicon do site; (2) Website URL precisa ser um site completo e público, com Privacidade e Termos acessíveis.
Corrigido: o endereço do painel agora abre um site completo (painel-tiktok/gerar_site.py), com o mesmo ícone do app no topo e na aba.

Campos a trocar na versão Production:
- App icon: painel-tiktok/site/icon-1024.png
- Website URL: https://luz-sem-susto-painel.ricardoromanini9.workers.dev/
- Privacy Policy URL: https://luz-sem-susto-painel.ricardoromanini9.workers.dev/privacidade
- Terms of Service URL: https://luz-sem-susto-painel.ricardoromanini9.workers.dev/termos

Texto (até 1000 caracteres):
Changes: the website is now a complete public site; its logo and favicon match the app icon; Privacy Policy and Terms are linked on every page. Luz Sem Susto Robo is a private tool used only by the owner to post his own videos to his own TikTok pages: @luz.sem.susto (shown in the demo), @engenhariaemcurtos and @curiosidadeemcurtos. There is no public login; the posting page opens from a private signed link.
Login Kit / user.info.basic: shows the connected account's name and avatar.
video.upload: sends an approved video to the account inbox as a draft.
video.publish: the owner previews the video, edits the caption, chooses who can view it (no default), sets comments/duet/stitch (off by default), may disclose commercial content, sees the Music Usage Confirmation and taps Post. Only then is the file sent, labelled as AI-generated. Nothing is posted without this action.

Atenção: mesmo aprovado, a regra do TikTok exige que o dono confirme cada postagem no painel (1 toque). O painel hoje só atende @luz.sem.susto; estender às outras duas contas antes de usar.
