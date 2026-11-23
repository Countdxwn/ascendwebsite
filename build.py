"""Builds index.html (English) and fr/index.html (French) from one template.
Run:  python build.py   (edit the TEXT / PRICES below, then rebuild)."""
from pathlib import Path
from string import Template

ROOT = Path(__file__).parent
PHONE = "+18668649281"
PHONE_SHOWN = "+1 866 864 9281"
EMAIL = "chris@tryascendmarketing.com"
PRIVACY_BASE = "https://jarvis-production-98b4550c.up.railway.app"
SITE = "https://tryascendmarketing.com"
PRICES = {"USD": {"single": 199, "intro": 99, "launch": 499, "monthly": 699},
          "CAD": {"single": 269, "intro": 135, "launch": 675, "monthly": 945}}

I = {  # inline icons (24x24, stroke = currentColor)
    "logo": '<svg viewBox="0 0 32 32" aria-hidden="true"><defs><linearGradient id="lg" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#3b82f6"/><stop offset=".6" stop-color="#8b5cf6"/><stop offset="1" stop-color="#c084fc"/></linearGradient></defs><rect width="32" height="32" rx="9" fill="url(#lg)"/><path d="M8 23 16 8l8 15h-4.2L16 15.6 12.2 23z" fill="#fff"/></svg>',
    "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
    "chat": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/></svg>',
    "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>',
    "image": '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="8.5" cy="8.5" r="1.5"/><path d="m21 15-5-5L5 21"/></svg>',
    "film": '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="2.2"/><path d="M7 2v20M17 2v20M2 12h20M2 7h5M2 17h5M17 17h5M17 7h5"/></svg>',
    "heart": '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1a5.5 5.5 0 0 0-7.8 7.8l1 1L12 21l7.8-7.8 1-1a5.5 5.5 0 0 0 0-7.6z"/></svg>',
    "play": '<svg viewBox="0 0 24 24" fill="#fff" aria-hidden="true"><path d="M7 4v16l13-8z"/></svg>',
    "spark": '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v4M12 17v4M3 12h4M17 12h4M5.6 5.6l2.8 2.8M15.6 15.6l2.8 2.8M5.6 18.4l2.8-2.8M15.6 8.4l2.8-2.8"/></svg>',
    "bolt": '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 2 3 14h9l-1 8 10-12h-9z"/></svg>',
}

TEXT = {
    "en": dict(
        lang="en", other_href="/fr/", other_label="FR", other_name="Français", home="/",
        title="Ascend Marketing — Cinematic video ads for local businesses",
        desc="We make cinematic video ads for local businesses. We make it first — you pay only if you love it.",
        tag="Video agency", nav_how="How it works", nav_pricing="Pricing", nav_faq="FAQ", nav_contact="Contact", nav_about="About",
        nav_cta="Get in touch",
        eyebrow="Now taking new clients in Quebec &amp; beyond",
        h1a="Cinematic video ads", h1b="for local businesses.",
        lead="Scroll-stopping ads for Instagram, Facebook, TikTok and YouTube, made from your own photos. We make it first — <strong>you pay only if you love it.</strong>",
        cta1="Call or text us", cta2="See pricing",
        trust1="No upfront payment", trust2="English &amp; French", trust3="Ready for every platform",
        scene1="Fresh out of the oven.", scene1s="Bakery · 0:15", scene2="Your next look starts here.", scene2s="Salon · 0:20", scene3="Open late. Every night.", scene3s="Restaurant · 0:15",
        chip1b="Pay only if you love it", chip1s="Zero risk for you", chip2b="Free images first", chip2s="Made from your photos",
        how_k="How it works", how_h="From your photos to a cinematic ad.", how_p="No shoot, no contract, no awkward sales call. Here's the whole process.",
        s1h="Free images, on us", s1p="We take the photos from your website and social pages and turn them into polished, ready-to-post images. Free to keep, no strings attached.",
        s2h="We make your video ad", s2p="Like what you see? We turn your business into a short cinematic ad: motion, music and a clear message, sized for every platform.",
        s3h="Pay only if you love it", s3p="You watch it first. If you love it, it's yours. If not, you owe us nothing. Simple as that.",
        what_k="What you get", what_h="Ads that look like they cost ten times more.",
        what_p="Cinematic visuals used to need a film crew. We use the latest AI video tools, guided by real people with an eye for what sells.",
        w1="Short, punchy ads built to stop the scroll", w2="Vertical, square and widescreen versions for every platform",
        w3="Your brand, your products, your colours", w4="In English, French, or both",
        f1="Stories &amp; Reels", f2="Feed", f3="YouTube &amp; web",
        pr_k="Pricing", pr_h="Simple prices. Zero risk.", pr_p="Your first ad is made before you pay anything.",
        p1h="Single ad", p1n="First ad: @INTRO@ — only if you love it", p1a="One cinematic video ad", p1b="Sized for every platform", p1c="We make it first, you decide",
        p2h="Launch pack", p2n="3 videos", p2a="3 cinematic video ads", p2b="A consistent look across your ads", p2c="Ideal for a launch or a season",
        p3h="Monthly", p3n="4 videos every month", p3a="4 fresh ads every month", p3b="Stay visible all year", p3c="One simple monthly price",
        per_month="/mo", popular="Best value", choose="Get started",
        
        
        
        
        about_k="Who we are", about_h="A small studio with a big-screen eye.",
        about_p="Ascend Marketing is a Quebec-based video studio that helps local businesses look as good as the big brands. We pair a real creative eye with the latest AI video tools, so cinematic ads are no longer just for companies with film-crew budgets.",
        v1h="Made in Quebec", v1p="We're a local business ourselves. We work in English and French with shops, restaurants, salons and studios across Canada, the US and beyond.",
        v2h="Creative first", v2p="AI does the heavy lifting; people make the calls. Every ad is planned, reviewed and polished before you ever see it.",
        v3h="Built on trust", v3p="That's why we make your first ad before you pay. If it doesn't make you proud of your business, you don't owe us a cent.",
        faq_k="FAQ", faq_h="Questions, answered.",
        q1="Do I really pay nothing upfront?", a1="Yes. For your first single ad, we make it first. You only pay if you love it, at the intro price. If it isn't right for you, you owe nothing.",
        q2="What do you need from me?", a2="Usually nothing to start: we work from the photos already on your website and social pages. If you want something specific, just tell us.",
        q3="Where can I use the videos?", a3="Anywhere you advertise: Instagram, Facebook, TikTok, YouTube, your website, even a screen in your shop. We deliver the sizes you need.",
        q4="Who am I talking to when I call or text?", a4="JARVIS, our AI assistant, answers first so you're never left waiting, and our team follows up personally on anything that matters.",
        q5="Do you work outside Quebec?", a5="Yes. We're based in Quebec and work with local businesses across Canada, the US and beyond, in English or French.",
        ct_h="Let's make your business look cinematic.", ct_p="Call, text or email us. We'll start with free images made from your own photos.",
        ct_call="Call", ct_text="Text us", ct_mail="Email",
        ct_small="Calls and texts are answered first by JARVIS, our AI assistant. Calls may be recorded. Reply STOP to any text to opt out.",
        privacy="Privacy policy", privacy_href="/privacy", rights="All rights reserved.",
    ),
    "fr": dict(
        lang="fr", other_href="/", other_label="EN", other_name="English", home="/fr/",
        title="Ascend Marketing — Publicités vidéo cinématiques pour entreprises locales",
        desc="Nous créons des publicités vidéo cinématiques pour les entreprises locales. On la fait d'abord — vous payez seulement si vous l'adorez.",
        tag="Agence vidéo", nav_how="Comment ça marche", nav_pricing="Tarifs", nav_faq="FAQ", nav_contact="Contact", nav_about="À propos",
        nav_cta="Nous joindre",
        eyebrow="Nouveaux clients au Québec et ailleurs",
        h1a="Des publicités vidéo cinématiques", h1b="pour les entreprises d'ici.",
        lead="Des pubs qui arrêtent le défilement sur Instagram, Facebook, TikTok et YouTube, créées à partir de vos propres photos. On la fait d'abord — <strong>vous payez seulement si vous l'adorez.</strong>",
        cta1="Appelez ou textez-nous", cta2="Voir les tarifs",
        trust1="Aucun paiement à l'avance", trust2="Français et anglais", trust3="Prêt pour toutes les plateformes",
        scene1="Tout chaud, sorti du four.", scene1s="Boulangerie · 0:15", scene2="Votre nouveau look commence ici.", scene2s="Salon · 0:20", scene3="Ouvert tard. Tous les soirs.", scene3s="Restaurant · 0:15",
        chip1b="Payez seulement si vous l'adorez", chip1s="Aucun risque pour vous", chip2b="Images gratuites d'abord", chip2s="Faites à partir de vos photos",
        how_k="Comment ça marche", how_h="De vos photos à une pub cinématique.", how_p="Pas de tournage, pas de contrat, pas d'appel de vente gênant. Voici tout le processus.",
        s1h="Des images gratuites", s1p="On prend les photos de votre site web et de vos réseaux sociaux et on les transforme en images soignées, prêtes à publier. Gratuites, sans engagement.",
        s2h="On crée votre pub vidéo", s2p="Vous aimez? On transforme votre entreprise en courte pub cinématique : mouvement, musique et message clair, dans tous les formats.",
        s3h="Payez seulement si vous l'adorez", s3p="Vous la regardez d'abord. Si vous l'adorez, elle est à vous. Sinon, vous ne nous devez rien. C'est aussi simple que ça.",
        what_k="Ce que vous obtenez", what_h="Des pubs qui ont l'air de coûter dix fois plus.",
        what_p="Avant, il fallait une équipe de tournage. Nous utilisons les meilleurs outils vidéo d'IA, guidés par de vraies personnes qui savent ce qui vend.",
        w1="Des pubs courtes et percutantes, faites pour arrêter le défilement", w2="Formats vertical, carré et panoramique pour chaque plateforme",
        w3="Votre marque, vos produits, vos couleurs", w4="En français, en anglais, ou les deux",
        f1="Stories et Reels", f2="Fil d'actualité", f3="YouTube et web",
        pr_k="Tarifs", pr_h="Des prix simples. Zéro risque.", pr_p="Votre première pub est créée avant que vous payiez quoi que ce soit.",
        p1h="Pub unique", p1n="Première pub : @INTRO@ — seulement si vous l'adorez", p1a="Une pub vidéo cinématique", p1b="Dans tous les formats", p1c="On la fait d'abord, vous décidez",
        p2h="Forfait lancement", p2n="3 vidéos", p2a="3 pubs vidéo cinématiques", p2b="Un style cohérent d'une pub à l'autre", p2c="Idéal pour un lancement ou une saison",
        p3h="Mensuel", p3n="4 vidéos chaque mois", p3a="4 nouvelles pubs chaque mois", p3b="Restez visible toute l'année", p3c="Un prix mensuel simple",
        per_month="/mois", popular="Meilleure valeur", choose="Commencer",
        
        
        
        
        about_k="Qui sommes-nous", about_h="Un petit studio avec un regard de grand écran.",
        about_p="Ascend Marketing est un studio vidéo québécois qui aide les entreprises locales à paraître aussi bien que les grandes marques. Nous combinons un vrai sens créatif et les meilleurs outils vidéo d'IA, pour que les pubs cinématiques ne soient plus réservées aux entreprises avec des budgets de tournage.",
        v1h="Fait au Québec", v1p="Nous sommes nous-mêmes une entreprise locale. Nous travaillons en français et en anglais avec des boutiques, restaurants, salons et studios au Canada, aux États-Unis et ailleurs.",
        v2h="La création d'abord", v2p="L'IA fait le gros du travail; des humains prennent les décisions. Chaque pub est planifiée, révisée et peaufinée avant que vous la voyiez.",
        v3h="Bâti sur la confiance", v3p="C'est pourquoi on crée votre première pub avant que vous payiez. Si elle ne vous rend pas fier de votre entreprise, vous ne nous devez pas un sou.",
        faq_k="FAQ", faq_h="Vos questions, nos réponses.",
        q1="Je ne paie vraiment rien à l'avance?", a1="Oui. Pour votre première pub unique, on la fait d'abord. Vous payez seulement si vous l'adorez, au prix de lancement. Si elle ne vous convient pas, vous ne devez rien.",
        q2="De quoi avez-vous besoin de ma part?", a2="Habituellement rien pour commencer : on travaille à partir des photos déjà sur votre site web et vos réseaux sociaux. Si vous voulez quelque chose de précis, dites-le-nous.",
        q3="Où puis-je utiliser les vidéos?", a3="Partout où vous faites de la publicité : Instagram, Facebook, TikTok, YouTube, votre site web, même un écran en boutique. On vous livre les formats dont vous avez besoin.",
        q4="À qui je parle quand j'appelle ou que je texte?", a4="JARVIS, notre assistant IA, répond en premier pour que vous n'attendiez jamais, et notre équipe fait un suivi personnel pour tout ce qui compte.",
        q5="Travaillez-vous à l'extérieur du Québec?", a5="Oui. Nous sommes basés au Québec et travaillons avec des entreprises locales au Canada, aux États-Unis et ailleurs, en français ou en anglais.",
        ct_h="Donnons à votre entreprise une allure de cinéma.", ct_p="Appelez, textez ou écrivez-nous. On commence par des images gratuites faites à partir de vos photos.",
        ct_call="Appeler", ct_text="Texter", ct_mail="Courriel",
        ct_small="Les appels et textos sont d'abord traités par JARVIS, notre assistant IA. Les appels peuvent être enregistrés. Répondez STOP à un texto pour vous désabonner.",
        privacy="Politique de confidentialité", privacy_href="/confidentialite", rights="Tous droits réservés.",
    ),
}

PAGE = Template(r"""<!doctype html>
<html lang="$lang" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>$title</title>
<meta name="description" content="$desc">
<meta name="theme-color" content="#070a14">
<link rel="canonical" href="$canonical">
<link rel="alternate" hreflang="en" href="$site/">
<link rel="alternate" hreflang="fr" href="$site/fr/">
<meta property="og:title" content="$title">
<meta property="og:description" content="$desc">
<meta property="og:type" content="website">
<meta property="og:url" content="$canonical">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap">
<link rel="stylesheet" href="/assets/style.css">
</head>
<body>
<header class="top">
  <div class="wrap">
    <a class="brand" href="$home" aria-label="Ascend Marketing">$logo<span>Ascend Marketing<small>$tag</small></span></a>
    <nav class="nav" aria-label="Main">
      <div class="links">
        <a href="#how">$nav_how</a><a href="#pricing">$nav_pricing</a><a href="#about">$nav_about</a><a href="#faq">$nav_faq</a><a href="#contact">$nav_contact</a>
      </div>
      <a class="lang" href="$other_href" hreflang="$other_label" title="$other_name">$other_label</a>
      <a class="btn primary" href="#contact">$nav_cta</a>
    </nav>
  </div>
</header>

<main>
<section class="hero">
  <div class="glow g1"></div><div class="glow g2"></div><div class="glow g3"></div>
  <div class="wrap hero-grid">
    <div>
      <span class="eyebrow reveal"><i></i>$eyebrow</span>
      <h1 class="reveal" style="--d:.08s">$h1a <span class="gradient">$h1b</span></h1>
      <p class="lead reveal" style="--d:.16s">$lead</p>
      <div class="cta reveal" style="--d:.24s">
        <a class="btn primary" href="tel:$phone">$i_phone$cta1</a>
        <a class="btn ghost" href="#pricing">$cta2</a>
      </div>
      <div class="trust reveal" style="--d:.32s">
        <span>$i_check$trust1</span><span>$i_check$trust2</span><span>$i_check$trust3</span>
      </div>
    </div>
    <div class="reveal" style="--d:.2s">
      <div class="player">
        <div class="screen bars" aria-hidden="true">
          <div class="scene s1"><b>$scene1</b><em>$scene1s</em></div>
          <div class="scene s2"><b>$scene2</b><em>$scene2s</em></div>
          <div class="scene s3"><b>$scene3</b><em>$scene3s</em></div>
          <div class="rec"><i></i>REC</div>
          <div class="play">$i_play</div>
          <div class="timeline"><i></i></div>
        </div>
        <div class="chip a"><span class="dot">$i_heart</span><span><b>$chip1b</b><span>$chip1s</span></span></div>
        <div class="chip b"><span class="dot">$i_image</span><span><b>$chip2b</b><span>$chip2s</span></span></div>
      </div>
    </div>
  </div>
</section>

<section id="how">
  <div class="wrap">
    <div class="center reveal"><span class="kicker">$how_k</span><h2>$how_h</h2><p class="sub">$how_p</p></div>
    <div class="steps">
      <article class="card step reveal"><div class="icon">$i_image</div><h3>$s1h</h3><p>$s1p</p></article>
      <article class="card step reveal" style="--d:.1s"><div class="icon">$i_film</div><h3>$s2h</h3><p>$s2p</p></article>
      <article class="card step reveal" style="--d:.2s"><div class="icon">$i_heart</div><h3>$s3h</h3><p>$s3p</p></article>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap split">
    <div class="reveal">
      <span class="kicker">$what_k</span><h2>$what_h</h2><p class="sub">$what_p</p>
      <ul class="list"><li>$i_check<span>$w1</span></li><li>$i_check<span>$w2</span></li><li>$i_check<span>$w3</span></li><li>$i_check<span>$w4</span></li></ul>
    </div>
    <div class="formats reveal" style="--d:.15s" aria-hidden="true">
      <div class="fmt f916">9:16 · $f1</div><div class="fmt f11">1:1 · $f2</div><div class="fmt f169">16:9 · $f3</div>
    </div>
  </div>
</section>

<section id="pricing">
  <div class="wrap center">
    <div class="reveal"><span class="kicker">$pr_k</span><h2>$pr_h</h2><p class="sub">$pr_p</p>
      <div class="toggle" role="group" aria-label="Currency">
        <button type="button" data-currency="USD" aria-pressed="$usd_on">USD</button>
        <button type="button" data-currency="CAD" aria-pressed="$cad_on">CAD</button>
      </div>
    </div>
    <div class="plans">
      <article class="card plan reveal">
        <h3>$p1h</h3>
        <div class="price">$$<span data-amount data-usd="$usd_single" data-cad="$cad_single">$single</span><span class="cur">$cur</span></div>
        <div class="note">$p1n</div>
        <ul><li>$i_check$p1a</li><li>$i_check$p1b</li><li>$i_check$p1c</li></ul>
        <a class="btn ghost" href="#contact">$choose</a>
      </article>
      <article class="card plan featured reveal" style="--d:.1s">
        <span class="badge">$popular</span>
        <h3>$p2h</h3>
        <div class="price">$$<span data-amount data-usd="$usd_launch" data-cad="$cad_launch">$launch</span><span class="cur">$cur</span></div>
        <div class="note">$p2n</div>
        <ul><li>$i_check$p2a</li><li>$i_check$p2b</li><li>$i_check$p2c</li></ul>
        <a class="btn primary" href="#contact">$choose</a>
      </article>
      <article class="card plan reveal" style="--d:.2s">
        <h3>$p3h</h3>
        <div class="price">$$<span data-amount data-usd="$usd_monthly" data-cad="$cad_monthly">$monthly</span><small>$per_month</small><span class="cur">$cur</span></div>
        <div class="note">$p3n</div>
        <ul><li>$i_check$p3a</li><li>$i_check$p3b</li><li>$i_check$p3c</li></ul>
        <a class="btn ghost" href="#contact">$choose</a>
      </article>
    </div>
  </div>
</section>

<section class="band" id="about">
  <div class="wrap">
    <div class="center reveal"><span class="kicker">$about_k</span><h2>$about_h</h2><p class="sub">$about_p</p></div>
    <div class="steps about">
      <article class="card reveal"><div class="icon">$i_spark</div><h3>$v1h</h3><p>$v1p</p></article>
      <article class="card reveal" style="--d:.1s"><div class="icon">$i_film</div><h3>$v2h</h3><p>$v2p</p></article>
      <article class="card reveal" style="--d:.2s"><div class="icon">$i_heart</div><h3>$v3h</h3><p>$v3p</p></article>
    </div>
  </div>
</section>

<section id="faq">
  <div class="wrap">
    <div class="center reveal"><span class="kicker">$faq_k</span><h2>$faq_h</h2></div>
    <div class="faq">
      <details class="reveal"><summary>$q1</summary><p>$a1</p></details>
      <details class="reveal"><summary>$q2</summary><p>$a2</p></details>
      <details class="reveal"><summary>$q3</summary><p>$a3</p></details>
      <details class="reveal"><summary>$q4</summary><p>$a4</p></details>
      <details class="reveal"><summary>$q5</summary><p>$a5</p></details>
    </div>
  </div>
</section>

<section id="contact">
  <div class="wrap">
    <div class="contact reveal">
      <h2>$ct_h</h2>
      <p class="sub" style="margin:0 auto">$ct_p</p>
      <div class="cta">
        <a class="btn primary" href="tel:$phone">$i_phone$ct_call $phone_shown</a>
        <a class="btn ghost" href="sms:$phone">$i_chat$ct_text</a>
        <a class="btn ghost" href="mailto:$email">$i_mail$ct_mail</a>
      </div>
      <p class="small">$ct_small</p>
    </div>
  </div>
</section>
</main>

<footer>
  <div class="wrap">
    <span>© <span id="year">2026</span> Ascend Marketing. $rights</span>
    <nav aria-label="Footer">
      <a href="tel:$phone">$phone_shown</a>
      <a href="mailto:$email">$email</a>
      <a href="$privacy_base$privacy_href">$privacy</a>
    </nav>
  </div>
</footer>
<script src="/assets/site.js" defer></script>
</body>
</html>
""")


def build() -> None:
    for code, t in TEXT.items():
        default_cur = "CAD" if code == "fr" else "USD"
        p = PRICES[default_cur]
        values = dict(t)
        intro = (f'$<span data-amount data-usd="{PRICES["USD"]["intro"]}" '
                 f'data-cad="{PRICES["CAD"]["intro"]}">{p["intro"]}</span>')
        values["p1n"] = t["p1n"].replace("@INTRO@", intro)
        values.update({f"i_{k}": v for k, v in I.items()})
        values.update(
            logo=I["logo"], phone=PHONE, phone_shown=PHONE_SHOWN, email=EMAIL, site=SITE,
            privacy_base=PRIVACY_BASE, canonical=SITE + t["home"], cur=default_cur,
            usd_on=str(default_cur == "USD").lower(), cad_on=str(default_cur == "CAD").lower(),
            single=p["single"], launch=p["launch"], monthly=p["monthly"],
            **{f"{c.lower()}_{k}": v for c, d in PRICES.items() for k, v in d.items()},
        )
        out = ROOT / ("index.html" if code == "en" else "fr/index.html")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(PAGE.substitute(values), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    build()
