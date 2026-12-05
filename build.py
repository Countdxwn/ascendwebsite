"""Builds index.html: one page, English in the HTML, French swapped in by the EN/FR toggle.
Run:  python build.py   (edit EN / FR / PRICES below, then rebuild)."""
import json
from pathlib import Path
from string import Template

ROOT = Path(__file__).parent
PHONE = "+18668649281"
PHONE_SHOWN = "+1 866 864 9281"
EMAIL = "chris@tryascendmarketing.com"
PRIVACY_BASE = "https://go.tryascendmarketing.com"
SITE = "https://tryascendmarketing.com"
PRICES = {"USD": {"single": 199, "intro": 99, "launch": 499, "monthly": 699, "ph10": 149, "ph25": 299},
          "CAD": {"single": 269, "intro": 135, "launch": 675, "monthly": 945, "ph10": 199, "ph25": 399}}

STROKE = 'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"'
WHITE = 'fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"'
I = {
    "logo": '<svg viewBox="0 0 32 32" aria-hidden="true"><defs><linearGradient id="lg" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#3b82f6"/><stop offset=".6" stop-color="#8b5cf6"/><stop offset="1" stop-color="#c084fc"/></linearGradient></defs><rect width="32" height="32" rx="9" fill="url(#lg)"/><path d="M8 23 16 8l8 15h-4.2L16 15.6 12.2 23z" fill="#fff"/></svg>',
    "phone": f'<svg viewBox="0 0 24 24" {STROKE}><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
    "chat": f'<svg viewBox="0 0 24 24" {STROKE}><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>',
    "mail": f'<svg viewBox="0 0 24 24" {STROKE}><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/></svg>',
    "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>',
    "image": f'<svg viewBox="0 0 24 24" {WHITE}><rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="8.5" cy="8.5" r="1.5"/><path d="m21 15-5-5L5 21"/></svg>',
    "film": f'<svg viewBox="0 0 24 24" {WHITE}><rect x="2" y="2" width="20" height="20" rx="2.2"/><path d="M7 2v20M17 2v20M2 12h20M2 7h5M2 17h5M17 17h5M17 7h5"/></svg>',
    "heart": f'<svg viewBox="0 0 24 24" {WHITE}><path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1a5.5 5.5 0 0 0-7.8 7.8l1 1L12 21l7.8-7.8 1-1a5.5 5.5 0 0 0 0-7.6z"/></svg>',
    "pin": f'<svg viewBox="0 0 24 24" {WHITE}><path d="M21 10c0 7-9 13-9 13S3 17 3 10a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>',
    "play": '<svg viewBox="0 0 24 24" fill="#fff" aria-hidden="true"><path d="M7 4v16l13-8z"/></svg>',
    "moon": f'<svg class="moon" viewBox="0 0 24 24" {STROKE}><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>',
    "sun": f'<svg class="sun" viewBox="0 0 24 24" {STROKE}><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>',
}

EN = dict(
    title="Ascend Marketing — Cinematic video ads for local businesses",
    desc="We make cinematic video ads for local businesses. We make it first — you pay only if you love it.",
    tag="Video studio", nav_how="How it works", nav_pricing="Pricing", nav_about="About", nav_faq="FAQ",
    nav_contact="Contact", nav_cta="Get in touch",
    eyebrow="Now taking new clients in Quebec &amp; beyond",
    h1a="Cinematic video ads", h1b="for local businesses.",
    lead="Scroll-stopping ads for Instagram, Facebook, TikTok and YouTube, made from your own photos. We make it first — <strong>you pay only if you love it.</strong>",
    cta1="Get your free images", cta2="See pricing",
    trust1="No upfront payment", trust2="English &amp; French", trust3="Ready for every platform",
    scene1="Fresh out of the oven.", scene1s="Bakery · 0:15", scene2="Your next look starts here.", scene2s="Salon · 0:20", scene3="Open late. Every night.", scene3s="Restaurant · 0:15",
    chip1b="Pay only if you love it", chip1s="Zero risk for you", chip2b="Free images first", chip2s="Made from your photos",
    how_k="How it works", how_h="From your photos to a cinematic ad.", how_p="No shoot, no contract, no awkward sales call. Here's the whole process.",
    s1h="Free images, on us", s1p="We take the photos from your website and social pages and turn them into polished, ready-to-post images. Free to keep, no strings attached.",
    s2h="We make your video ad", s2p="Like what you see? We turn your business into a short cinematic ad: motion, music and a clear message, sized for every platform.",
    s3h="Pay only if you love it", s3p="You watch it first. If you love it, it's yours. If not, you owe us nothing. Simple as that.",
    what_k="What you get", what_h="Ads that look like they cost ten times more.",
    what_p="The cinematic look used to take a film crew and a big budget. We bring it to local businesses at a price that actually makes sense.",
    w1="Short, punchy ads built to stop the scroll", w2="Vertical, square and widescreen versions for every platform",
    w3="Your brand, your products, your colours", w4="In English, French, or both",
    f1="Stories &amp; Reels", f2="Feed", f3="YouTube &amp; web",
    pr_k="Pricing", pr_h="Simple prices. Zero risk.", pr_p="Your first ad is made before you pay anything.",
    p1h="Single ad", p1n="First ad: @INTRO@ — only if you love it", p1a="One cinematic video ad", p1b="Sized for every platform", p1c="We make it first, you decide",
    p2h="Launch pack", p2n="3 videos", p2a="3 cinematic video ads", p2b="A consistent look across your ads", p2c="Ideal for a launch or a season",
    p3h="Monthly", p3n="4 videos every month", p3a="4 fresh ads every month", p3b="Stay visible all year", p3c="One simple monthly price",
    per_month="/mo", popular="Best value", choose="Get started",
    ph_h="Professional photos", ph_p="More images like your free ones, for your website, product pages, menu and social media.",
    ph_10="10 photos", ph_25="25 photos",
    about_k="Who we are", about_h="A small studio with a big-screen eye.",
    about_p="Ascend Marketing is a Quebec-based video studio that helps local businesses look as good as the big brands. We believe a cinematic ad shouldn't be reserved for companies with film-crew budgets.",
    v1h="Made in Quebec", v1p="We're a local business ourselves. We work in English and French with shops, restaurants, salons and studios across Canada, the US and beyond.",
    v2h="Creative first", v2p="Every ad is planned, crafted and polished with care before you ever see it. If it isn't good enough for our own reel, it isn't good enough for you.",
    v3h="Built on trust", v3p="That's why we make your first ad before you pay. If it doesn't make you proud of your business, you don't owe us a cent.",
    faq_k="FAQ", faq_h="Questions, answered.",
    q1="Do I really pay nothing upfront?", a1="Yes. For your first single ad, we make it first. You only pay if you love it, at the intro price. If it isn't right for you, you owe nothing.",
    q2="What do you need from me?", a2="Usually nothing to start: we work from the photos already on your website and social pages. If you want something specific, just tell us.",
    q3="Where can I use the videos?", a3="Anywhere you advertise: Instagram, Facebook, TikTok, YouTube, your website, even a screen in your shop. We deliver the sizes you need.",
    q4="Who answers when I call or text?", a4="Max, our virtual assistant, answers first so you're never left waiting, and our team follows up personally on anything that matters.",
    q5="Do you work outside Quebec?", a5="Yes. We're based in Quebec and work with local businesses across Canada, the US and beyond, in English or French.",
    ct_h="Let's make your business look cinematic.", ct_p="Call, text or email us. We'll start with free images made from your own photos.",
    ct_call="Call", ct_text="Text us", ct_mail="Email",
    ct_small="Calls and texts are answered first by Max, our AI assistant. Calls may be recorded. Message frequency varies; message and data rates may apply. Reply HELP for help, STOP to opt out.",
    privacy="Privacy policy", terms="Terms of Service", rights="All rights reserved.",
    fm_h="Get your free images", fm_name="Your name", fm_business="Business name", fm_email="Email",
    fm_phone="Phone", fm_website="Website or Instagram", fm_message="Anything we should know?",
    fm_consent="I agree that Ascend Marketing may contact me by email or phone about my request. I can opt out at any time.",
    fm_sms='Optional: text me about my request. I agree to receive conversational text messages from Ascend Marketing at the phone number above (answered by Max, our AI assistant). Message frequency varies. Message and data rates may apply. Reply HELP for help, STOP to opt out. Consent is not a condition of purchase. <a href="https://go.tryascendmarketing.com/terms" target="_blank" rel="noopener">Terms</a> · <a href="https://go.tryascendmarketing.com/privacy" target="_blank" rel="noopener">Privacy</a>',
    fm_send="Send", fm_ok="Thanks! We've got your request — we'll be in touch very soon.",
    fm_err_fields="Please add your name, an email or phone number, and tick the first box.",
    fm_err_sms="With only a phone number, we can only answer by text: tick the text-message box or add an email.",
    fm_err_net="Something went wrong. Please call or text us instead.",
    fm_err_rate="Too many requests. Please try again a bit later, or call us.",
    lang_btn="FR", lang_label="Passer au français", theme_label="Switch light/dark theme", cur_label="Currency",
)
FR = dict(
    title="Ascend Marketing — Publicités vidéo cinématiques pour entreprises locales",
    desc="Nous créons des publicités vidéo cinématiques pour les entreprises locales. On la fait d'abord — vous payez seulement si vous l'adorez.",
    tag="Studio vidéo", nav_how="Comment ça marche", nav_pricing="Tarifs", nav_about="À propos", nav_faq="FAQ",
    nav_contact="Contact", nav_cta="Nous joindre",
    eyebrow="Nouveaux clients au Québec et ailleurs",
    h1a="Des publicités vidéo cinématiques", h1b="pour les entreprises d'ici.",
    lead="Des pubs qui arrêtent le défilement sur Instagram, Facebook, TikTok et YouTube, créées à partir de vos propres photos. On la fait d'abord — <strong>vous payez seulement si vous l'adorez.</strong>",
    cta1="Recevez vos images gratuites", cta2="Voir les tarifs",
    trust1="Aucun paiement à l'avance", trust2="Français et anglais", trust3="Prêt pour toutes les plateformes",
    scene1="Tout chaud, sorti du four.", scene1s="Boulangerie · 0:15", scene2="Votre nouveau look commence ici.", scene2s="Salon · 0:20", scene3="Ouvert tard. Tous les soirs.", scene3s="Restaurant · 0:15",
    chip1b="Payez seulement si vous l'adorez", chip1s="Aucun risque pour vous", chip2b="Images gratuites d'abord", chip2s="Faites à partir de vos photos",
    how_k="Comment ça marche", how_h="De vos photos à une pub cinématique.", how_p="Pas de tournage, pas de contrat, pas d'appel de vente gênant. Voici tout le processus.",
    s1h="Des images gratuites", s1p="On prend les photos de votre site web et de vos réseaux sociaux et on les transforme en images soignées, prêtes à publier. Gratuites, sans engagement.",
    s2h="On crée votre pub vidéo", s2p="Vous aimez? On transforme votre entreprise en courte pub cinématique : mouvement, musique et message clair, dans tous les formats.",
    s3h="Payez seulement si vous l'adorez", s3p="Vous la regardez d'abord. Si vous l'adorez, elle est à vous. Sinon, vous ne nous devez rien. C'est aussi simple que ça.",
    what_k="Ce que vous obtenez", what_h="Des pubs qui ont l'air de coûter dix fois plus.",
    what_p="Avant, l'allure cinéma demandait une équipe de tournage et un gros budget. Nous l'offrons aux entreprises locales, à un prix qui a du bon sens.",
    w1="Des pubs courtes et percutantes, faites pour arrêter le défilement", w2="Formats vertical, carré et panoramique pour chaque plateforme",
    w3="Votre marque, vos produits, vos couleurs", w4="En français, en anglais, ou les deux",
    f1="Stories et Reels", f2="Fil d'actualité", f3="YouTube et web",
    pr_k="Tarifs", pr_h="Des prix simples. Zéro risque.", pr_p="Votre première pub est créée avant que vous payiez quoi que ce soit.",
    p1h="Pub unique", p1n="Première pub : @INTRO@ — seulement si vous l'adorez", p1a="Une pub vidéo cinématique", p1b="Dans tous les formats", p1c="On la fait d'abord, vous décidez",
    p2h="Forfait lancement", p2n="3 vidéos", p2a="3 pubs vidéo cinématiques", p2b="Un style cohérent d'une pub à l'autre", p2c="Idéal pour un lancement ou une saison",
    p3h="Mensuel", p3n="4 vidéos chaque mois", p3a="4 nouvelles pubs chaque mois", p3b="Restez visible toute l'année", p3c="Un prix mensuel simple",
    per_month="/mois", popular="Meilleure valeur", choose="Commencer",
    ph_h="Photos professionnelles", ph_p="D'autres images comme vos images gratuites, pour votre site web, vos pages produits, votre menu et vos réseaux sociaux.",
    ph_10="10 photos", ph_25="25 photos",
    about_k="Qui sommes-nous", about_h="Un petit studio avec un regard de grand écran.",
    about_p="Ascend Marketing est un studio vidéo québécois qui aide les entreprises locales à paraître aussi bien que les grandes marques. Selon nous, une pub cinématique ne devrait pas être réservée aux entreprises avec des budgets de tournage.",
    v1h="Fait au Québec", v1p="Nous sommes nous-mêmes une entreprise locale. Nous travaillons en français et en anglais avec des boutiques, restaurants, salons et studios au Canada, aux États-Unis et ailleurs.",
    v2h="La création d'abord", v2p="Chaque pub est planifiée, réalisée et peaufinée avec soin avant que vous la voyiez. Si elle n'est pas assez bonne pour notre propre démo, elle ne l'est pas pour vous.",
    v3h="Bâti sur la confiance", v3p="C'est pourquoi on crée votre première pub avant que vous payiez. Si elle ne vous rend pas fier de votre entreprise, vous ne nous devez pas un sou.",
    faq_k="FAQ", faq_h="Vos questions, nos réponses.",
    q1="Je ne paie vraiment rien à l'avance?", a1="Oui. Pour votre première pub unique, on la fait d'abord. Vous payez seulement si vous l'adorez, au prix de lancement. Si elle ne vous convient pas, vous ne devez rien.",
    q2="De quoi avez-vous besoin de ma part?", a2="Habituellement rien pour commencer : on travaille à partir des photos déjà sur votre site web et vos réseaux sociaux. Si vous voulez quelque chose de précis, dites-le-nous.",
    q3="Où puis-je utiliser les vidéos?", a3="Partout où vous faites de la publicité : Instagram, Facebook, TikTok, YouTube, votre site web, même un écran en boutique. On vous livre les formats dont vous avez besoin.",
    q4="Qui répond quand j'appelle ou que je texte?", a4="Max, notre assistant virtuel, répond en premier pour que vous n'attendiez jamais, et notre équipe fait un suivi personnel pour tout ce qui compte.",
    q5="Travaillez-vous à l'extérieur du Québec?", a5="Oui. Nous sommes basés au Québec et travaillons avec des entreprises locales au Canada, aux États-Unis et ailleurs, en français ou en anglais.",
    ct_h="Donnons à votre entreprise une allure de cinéma.", ct_p="Appelez, textez ou écrivez-nous. On commence par des images gratuites faites à partir de vos photos.",
    ct_call="Appeler", ct_text="Texter", ct_mail="Courriel",
    ct_small="Les appels et textos sont d'abord traités par Max, notre assistant IA. Les appels peuvent être enregistrés. La fréquence des messages varie; des frais de messagerie et de données peuvent s'appliquer. Répondez AIDE pour de l'aide, STOP pour vous désabonner.",
    privacy="Politique de confidentialité", terms="Conditions d'utilisation", rights="Tous droits réservés.",
    fm_h="Recevez vos images gratuites", fm_name="Votre nom", fm_business="Nom de l'entreprise", fm_email="Courriel",
    fm_phone="Téléphone", fm_website="Site web ou Instagram", fm_message="Quelque chose à nous dire?",
    fm_consent="J'accepte qu'Ascend Marketing me contacte par courriel ou téléphone au sujet de ma demande. Je peux me désabonner en tout temps.",
    fm_sms="Facultatif : textez-moi au sujet de ma demande. J'accepte de recevoir des textos conversationnels d'Ascend Marketing au numéro ci-dessus (traités par Max, notre assistant IA). La fréquence des messages varie. Des frais de messagerie et de données peuvent s'appliquer. Répondez AIDE pour de l'aide, STOP pour vous désabonner. Le consentement n'est pas une condition d'achat. <a href=\"https://go.tryascendmarketing.com/conditions\" target=\"_blank\" rel=\"noopener\">Conditions</a> · <a href=\"https://go.tryascendmarketing.com/confidentialite\" target=\"_blank\" rel=\"noopener\">Confidentialité</a>",
    fm_send="Envoyer", fm_ok="Merci! Nous avons bien reçu votre demande — on vous revient très bientôt.",
    fm_err_fields="Ajoutez votre nom, un courriel ou un numéro de téléphone, et cochez la première case.",
    fm_err_sms="Avec seulement un numéro de téléphone, on ne peut répondre que par texto : cochez la case des textos ou ajoutez un courriel.",
    fm_err_net="Un problème est survenu. Appelez-nous ou textez-nous plutôt.",
    fm_err_rate="Trop de demandes. Réessayez un peu plus tard, ou appelez-nous.",
    lang_btn="EN", lang_label="Switch to English", theme_label="Changer le thème clair/sombre", cur_label="Devise",
)
assert EN.keys() == FR.keys(), EN.keys() ^ FR.keys()

PAGE = (ROOT / "page.html.tmpl").read_text(encoding="utf-8")


def _intro() -> str:
    usd, cad = PRICES["USD"]["intro"], PRICES["CAD"]["intro"]
    return f'$<span data-amount data-usd="{usd}" data-cad="{cad}">{usd}</span>'


def build() -> None:
    en = {k: v.replace("@INTRO@", _intro()) for k, v in EN.items()}
    fr = {k: v.replace("@INTRO@", _intro()) for k, v in FR.items()}
    values = dict(en)
    values.update({f"i_{k}": v for k, v in I.items()})
    values.update(phone=PHONE, phone_shown=PHONE_SHOWN, email=EMAIL, site=SITE,
                  lead_url=PRIVACY_BASE + "/lead",
                  privacy_base=PRIVACY_BASE,
                  **{f"{c.lower()}_{k}": v for c, d in PRICES.items() for k, v in d.items()})
    # "</" can't appear inside the JSON <script> block.
    values["i18n_json"] = json.dumps({"en": en, "fr": fr}, ensure_ascii=False).replace("</", "<\\/")
    (ROOT / "index.html").write_text(Template(PAGE).substitute(values), encoding="utf-8")
    print("wrote index.html")


if __name__ == "__main__":
    build()
