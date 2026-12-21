"""Gera o site público do Luz Sem Susto (pasta site/), servido pelo mesmo Worker do painel de publicação.
O ícone do app no TikTok, o favicon e a marca do topo saem da MESMA imagem (docs/mascote.jpg): exigência da revisão de 06/10/2026."""
from pathlib import Path
from PIL import Image

AQUI = Path(__file__).parent
SITE = AQUI / "site"
CONTATO = "ricardoromanini9@gmail.com"
DATA = "21 de dezembro de 2026"
VIDEOS = {
    "Segurança elétrica": [
        ("7fA3OvXtRyg", "DPS no quadro: o que é e por que sua casa precisa"),
        ("XGUSoJAf4wE", "5 sinais de sobrecarga na instalação elétrica da sua casa"),
        ("wOh7tFs_84s", "Tomada quente e cheiro de queimado: sinais de incêndio e o que fazer"),
        ("Jx_ZpOCy8Kg", "Por que a tomada tem três pinos"),
        ("8wc4QORkXwg", "DR: proteção contra choque em banheiro e cozinha"),
        ("49VZCDwW0lY", "Disjuntor desarma o tempo todo? Entenda o risco"),
    ],
    "Conta de luz e economia": [
        ("9zf0Jlcx9Q4", "Quanto gasta o chuveiro elétrico por mês?"),
        ("NkrxHz6xaEo", "Quanto gasta o ar-condicionado por mês?"),
        ("8we9DHf1_Wc", "Quando a Tarifa Branca pode reduzir sua conta"),
        ("uVimlwZC9aI", "Taxa mínima da conta de luz: o que você paga"),
        ("9t44a0WnslA", "Como ler a etiqueta do Inmetro antes de comprar"),
        ("0YPl54905Is", "Créditos de energia solar valem por 60 meses"),
    ],
}

base = Image.open(AQUI.parent / "docs" / "mascote.jpg").convert("RGB")
SITE.mkdir(exist_ok=True)
base.resize((1024, 1024), Image.LANCZOS).save(SITE / "icon-1024.png", optimize=True)
base.resize((192, 192), Image.LANCZOS).save(SITE / "icon-192.png", optimize=True)
base.resize((180, 180), Image.LANCZOS).save(SITE / "apple-touch-icon.png", optimize=True)
base.resize((64, 64), Image.LANCZOS).save(SITE / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])

(SITE / "estilo.css").write_text("""
:root{--fundo:#0E1A2B;--card:#16263d;--txt:#fff;--sub:#a9bccf;--dest:#FFC107}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--fundo);color:var(--txt);font:17px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
.w{max-width:1040px;margin:0 auto;padding:0 20px}a{color:var(--dest)}
.topo{border-bottom:1px solid #24364f}.topo .w{display:flex;flex-wrap:wrap;gap:10px 24px;align-items:center;justify-content:space-between;padding-block:12px}
.marca{display:flex;gap:12px;align-items:center;color:var(--txt);text-decoration:none;font-weight:800;font-size:1.15rem}
.marca img{width:44px;height:44px;border-radius:10px}nav{display:flex;flex-wrap:wrap;gap:6px 18px}nav a{color:var(--sub);text-decoration:none}nav a:hover{color:var(--dest)}
.heroi{display:grid;grid-template-columns:1.3fr 1fr;gap:36px;align-items:center;padding-block:56px}
.heroi img{width:100%;height:auto;border-radius:20px;display:block}h1{font-size:clamp(2rem,5vw,3.1rem);line-height:1.12;margin:0 0 16px;text-wrap:balance}
h2{font-size:1.6rem;margin:0 0 12px;line-height:1.25}h3{font-size:1.1rem;margin:28px 0 12px;color:var(--dest)}p{margin:0 0 14px}
section{padding-block:36px}.sub{color:var(--sub)}
.bt{display:inline-block;background:var(--dest);color:#0E1A2B;font-weight:700;text-decoration:none;padding:12px 20px;border-radius:10px;margin:4px 8px 4px 0}
.bt.s{background:transparent;color:var(--txt);border:1px solid #3a5273}
.grade{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:18px}
.v{background:var(--card);border-radius:14px;overflow:hidden;color:var(--txt);text-decoration:none;display:block}.v:hover{outline:2px solid var(--dest)}
.v img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block;background:#000}.v span{display:block;padding:12px 14px 16px;font-weight:600;line-height:1.35}
.cartao{background:var(--card);border-radius:16px;padding:24px}.doc{max-width:760px;padding-block:44px}.doc h2{margin-top:30px;font-size:1.25rem}
li{margin-bottom:6px}footer{border-top:1px solid #24364f;margin-top:32px;padding-block:24px;color:var(--sub);font-size:.95rem}
@media(max-width:760px){.heroi{grid-template-columns:1fr;padding-block:32px}.heroi img{max-width:340px}}
""", encoding="utf-8")


def pagina(arq, titulo, corpo, lang="pt-BR", desc="Vídeos curtos sobre conta de luz, energia solar e segurança elétrica em casa."):
    (SITE / arq).write_text(f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titulo}</title><meta name="description" content="{desc}">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="stylesheet" href="/estilo.css"></head><body>
<header class="topo"><div class="w"><a class="marca" href="/"><img src="/icon-192.png" alt="">Luz Sem Susto</a>
<nav><a href="/#videos">Vídeos</a><a href="/#como">Como fazemos</a><a href="/app">Aplicativo (App)</a><a href="/privacidade">Privacidade</a><a href="/termos">Termos</a></nav></div></header>
<main>{corpo}</main>
<footer><div class="w">© 2026 Luz Sem Susto · Mantido por Ricardo Romanini · <a href="mailto:{CONTATO}">{CONTATO}</a><br>
<a href="/app">Aplicativo (App)</a> · <a href="/privacidade">Política de Privacidade (Privacy Policy)</a> · <a href="/termos">Termos de Uso (Terms of Service)</a></div></footer>
</body></html>""", encoding="utf-8")


videos = "".join(f"<h3>{t}</h3><div class='grade'>" + "".join(
    f"<a class='v' href='https://youtu.be/{i}' target='_blank' rel='noopener'><img loading='lazy' src='https://i.ytimg.com/vi/{i}/hqdefault.jpg' alt=''><span>{n}</span></a>"
    for i, n in lista) + "</div>" for t, lista in VIDEOS.items())

pagina("index.html", "Luz Sem Susto — conta de luz e segurança elétrica sem complicação", f"""
<div class="w heroi"><div><h1>Entenda sua conta de luz e use energia com segurança</h1>
<p class="sub">Vídeos curtos, em linguagem simples, sobre tarifas, bandeiras, energia solar e cuidados com a parte elétrica da sua casa.</p>
<a class="bt" href="#videos">Ver os vídeos</a><a class="bt s" href="https://www.tiktok.com/@luz.sem.susto" target="_blank" rel="noopener">TikTok</a><a class="bt s" href="https://www.instagram.com/luzsemsusto/" target="_blank" rel="noopener">Instagram</a></div>
<img src="/icon-1024.png" alt="Seu Faísca, o mascote da página, de capacete amarelo" width="1024" height="1024"></div>
<section id="videos" class="w"><h2>Vídeos</h2>{videos}</section>
<section id="como" class="w"><div class="cartao"><h2>Como fazemos os vídeos</h2>
<p>Os números vêm de fontes oficiais, como os dados abertos da ANEEL, a Lei 14.300 e as normas técnicas. Roteiro, narração e ilustrações são produzidos com apoio de inteligência artificial, e por isso os vídeos levam o rótulo de conteúdo gerado por IA.</p>
<p>Cada vídeo passa por uma checagem de fatos e de qualidade e só é publicado depois de aprovado por uma pessoa.</p>
<p>Nossas dicas não substituem um profissional: serviço elétrico deve ser feito por eletricista habilitado.</p></div></section>
<section class="w"><h2>Nosso aplicativo de publicação</h2><p>Para publicar no TikTok usamos um painel próprio, em que o dono confere o vídeo, escolhe quem pode ver e confirma a postagem. <a href="/app">Veja como funciona</a>.</p></section>""")

pagina("app.html", "Luz Sem Susto Robo — publishing app", """
<div class="w doc"><h1>Luz Sem Susto Robo</h1>
<p class="sub">The publishing app used by the owner of Luz Sem Susto to post our own approved videos to TikTok.</p>
<h2>Who uses it</h2><p>The app is a private tool. It is used only by Ricardo Romanini, for the pages he owns: @luz.sem.susto, @engenhariaemcurtos and @curiosidadeemcurtos. It is not offered to other people.</p>
<h2>How it works</h2><ol><li>We produce a short video, and the owner reviews and approves it.</li>
<li>The owner opens the posting page through a private, signed link that expires after a few days. There is no public login.</li>
<li>The page shows the connected TikTok account, a preview of the video and an editable caption.</li>
<li>The owner chooses who can view the video, whether to allow comments, Duet and Stitch, and whether to disclose commercial content.</li>
<li>Nothing is sent until the owner taps the post button. The video is labelled as AI-generated content.</li></ol>
<p>The app can also send an approved video to the account's TikTok inbox as a draft. In that case the owner finishes and publishes it in the TikTok app.</p>
<h2>TikTok permissions</h2><ul><li><strong>user.info.basic</strong>: shows the name and picture of the connected account.</li>
<li><strong>video.upload</strong>: sends a video to the account's TikTok inbox as a draft.</li>
<li><strong>video.publish</strong>: posts a video after the owner confirms.</li></ul>
<h2>Em português</h2><p>O aplicativo é uma ferramenta privada, usada só pelo dono das páginas acima para publicar os próprios vídeos. Nada é enviado ao TikTok sem a confirmação dele.</p>
<p><a href="/privacidade">Privacy Policy</a> · <a href="/termos">Terms of Service</a></p></div>""", lang="en", desc="How the Luz Sem Susto publishing app works.")

pagina("privacidade.html", "Política de Privacidade — Luz Sem Susto", f"""
<div class="w doc"><h1>Política de Privacidade</h1><p class="sub">Última atualização: {DATA}. <a href="#en">English version below</a>.</p>
<p>Esta política vale para este site e para o aplicativo "Luz Sem Susto Robo", ferramenta privada usada só pelo dono das páginas para publicar os próprios vídeos.</p>
<h2>Visitantes do site</h2><p>O site não tem cadastro, anúncios nem cookies de rastreamento. O provedor de hospedagem (Cloudflare) registra dados técnicos mínimos, como o endereço IP, por segurança. As miniaturas dos vídeos são carregadas do YouTube, que recebe os dados técnicos dessa conexão.</p>
<h2>Dados que o aplicativo acessa</h2><ul>
<li><strong>TikTok:</strong> nome, foto e identificador das contas do próprio dono, as opções de publicação dessas contas e a situação dos vídeos enviados.</li>
<li><strong>YouTube (Google):</strong> envio de vídeos ao canal da página e leitura das estatísticas desses vídeos.</li>
<li><strong>Facebook e Instagram (Meta):</strong> publicação de vídeos na Página e no perfil da marca e leitura das métricas desses posts.</li></ul>
<p>O aplicativo não coleta, vende nem compartilha dados de seguidores, espectadores ou outras pessoas.</p>
<h2>Armazenamento e exclusão</h2><p>As chaves de acesso ficam em armazenamento restrito ao dono e são usadas apenas para publicar. O acesso pode ser revogado a qualquer momento nas configurações de segurança do TikTok, em <a href="https://myaccount.google.com/permissions">myaccount.google.com/permissions</a> (Google) ou nas integrações do Facebook. Pedidos de exclusão são atendidos em até 30 dias pelo contato abaixo.</p>
<h2>Regras das plataformas</h2><p>O uso de informações das APIs do Google segue a <a href="https://developers.google.com/terms/api-services-user-data-policy">Política de Dados do Usuário dos Serviços de API do Google</a>, incluindo os requisitos de Uso Limitado. Valem também a <a href="https://policies.google.com/privacy">Política de Privacidade do Google</a> e a <a href="https://www.tiktok.com/legal/privacy-policy">Política de Privacidade do TikTok</a>.</p>
<h2>Contato</h2><p><a href="mailto:{CONTATO}">{CONTATO}</a></p>
<h2 id="en">Privacy Policy (English)</h2><p>This policy covers this website and the "Luz Sem Susto Robo" app, a private tool used only by the owner of the pages to publish his own videos.</p>
<p>The website has no sign-up, ads or tracking cookies. Our hosting provider (Cloudflare) keeps minimal technical logs for security, and video thumbnails are loaded from YouTube.</p>
<p>From TikTok, the app reads the name, picture and identifier of the owner's own accounts, their posting options and the status of the videos sent. It does not collect, sell or share data about followers, viewers or anyone else.</p>
<p>Access keys are kept in storage restricted to the owner and are used only for publishing. Access can be revoked at any time in TikTok's security settings. Deletion requests are handled within 30 days through the contact above.</p></div>""")

pagina("termos.html", "Termos de Uso — Luz Sem Susto", f"""
<div class="w doc"><h1>Termos de Uso</h1><p class="sub">Última atualização: {DATA}. <a href="#en">English version below</a>.</p>
<h2>Conteúdo</h2><p>O conteúdo é informativo e educativo. As tarifas citadas são as homologadas pela ANEEL, sem impostos e sem bandeira, salvo indicação diferente. O valor final da sua conta pode variar.</p>
<p>As dicas de segurança não substituem um profissional: serviço elétrico deve ser feito por eletricista habilitado.</p>
<h2>Inteligência artificial</h2><p>Roteiros, narração e ilustrações são produzidos com apoio de inteligência artificial e aprovados por uma pessoa antes da publicação.</p>
<h2>Aplicativo "Luz Sem Susto Robo"</h2><p>É uma ferramenta privada, usada só pelo dono para publicar nas páginas dele, sem oferta a terceiros. O uso segue os <a href="https://www.tiktok.com/legal/terms-of-service">Termos de Serviço do TikTok</a>, os <a href="https://www.youtube.com/t/terms">Termos do YouTube</a> e os termos da Meta.</p>
<h2>Contato</h2><p><a href="mailto:{CONTATO}">{CONTATO}</a></p>
<h2 id="en">Terms of Service (English)</h2><p>Our content is informational and educational and does not replace a licensed electrician. Scripts, narration and illustrations are produced with the help of artificial intelligence and approved by a person before publication.</p>
<p>The "Luz Sem Susto Robo" app is a private tool used only by the owner to publish to his own pages. It is not offered to third parties. Its use follows TikTok's Terms of Service.</p></div>""")
