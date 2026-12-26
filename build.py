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
PRICES = {"USD": {"site": 299, "monthly": 19}, "CAD": {"site": 399, "monthly": 25}}  # same as JARVIS's prices

STROKE = 'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"'
WHITE = 'fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"'
I = {
    "logo": '<svg viewBox="0 0 32 32" aria-hidden="true"><defs><linearGradient id="lg" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#3b82f6"/><stop offset=".6" stop-color="#8b5cf6"/><stop offset="1" stop-color="#c084fc"/></linearGradient></defs><rect width="32" height="32" rx="9" fill="url(#lg)"/><path d="M8 23 16 8l8 15h-4.2L16 15.6 12.2 23z" fill="#fff"/></svg>',
    "phone": f'<svg viewBox="0 0 24 24" {STROKE}><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
    "chat": f'<svg viewBox="0 0 24 24" {STROKE}><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>',
    "mail": f'<svg viewBox="0 0 24 24" {STROKE}><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/></svg>',
    "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>',
    "pen": f'<svg viewBox="0 0 24 24" {WHITE}><path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/></svg>',
    "eye": f'<svg viewBox="0 0 24 24" {WHITE}><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"/><circle cx="12" cy="12" r="3"/></svg>',
    "globe": f'<svg viewBox="0 0 24 24" {WHITE}><circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15.3 15.3 0 0 1 0 20M12 2a15.3 15.3 0 0 0 0 20"/></svg>',
    "wrench": f'<svg viewBox="0 0 24 24" {WHITE}><path d="M14.7 6.3a4 4 0 0 0 5 5L21 13a6 6 0 0 1-7.6-.6L6.5 19.3a2.1 2.1 0 0 1-3-3l6.9-6.9A6 6 0 0 1 9.8 2l2.6 1.3z"/></svg>',
    "heart": f'<svg viewBox="0 0 24 24" {WHITE}><path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1a5.5 5.5 0 0 0-7.8 7.8l1 1L12 21l7.8-7.8 1-1a5.5 5.5 0 0 0 0-7.6z"/></svg>',
    "pin": f'<svg viewBox="0 0 24 24" {WHITE}><path d="M21 10c0 7-9 13-9 13S3 17 3 10a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>',
    "moon": f'<svg class="moon" viewBox="0 0 24 24" {STROKE}><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>',
    "sun": f'<svg class="sun" viewBox="0 0 24 24" {STROKE}><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>',
}

EN = dict(
    title="Ascend Marketing — Websites for local businesses",
    desc="We design websites for local businesses. See a free preview of yours first — you pay only if you want it online.",
    tag="Websites", nav_how="How it works", nav_pricing="Pricing", nav_about="About", nav_faq="FAQ",
    nav_contact="Contact", nav_cta="Get a free preview",
    eyebrow="Now taking new clients in Quebec &amp; Ontario",
    h1a="A website your business", h1b="can be proud of.",
    lead="We design a website for your business, from your own details and photos. See the preview first — <strong>you pay only if you want it online.</strong>",
    cta1="Get my free preview", cta2="See pricing",
    trust1="Free preview", trust2="English &amp; French", trust3="Works on every phone",
    url="yourbusiness.ca",
    scene1="Plumbing done right.", scene1s="Get a quote", scene2="Your next look starts here.", scene2s="Book now", scene3="Open late. Every night.", scene3s="See the menu",
    chip1b="Pay only if you want it", chip1s="No risk for you", chip2b="Free preview first", chip2s="Made from your own photos",
    how_k="How it works", how_h="From your business name to a website.", how_p="No long meetings, no contract, no technical talk. Here's the whole process.",
    s1h="Tell us your business name", s1p="Fill in the short form below. That's usually all we need: we work from what your business already shows online.",
    s2h="See your free preview", s2p="We design your homepage and send you a link. Look at it on your phone or your computer, and take your time.",
    s3h="We put it online", s3p="Like it? We put it online for you and take care of the technical side. If not, you owe us nothing.",
    what_k="What you get", what_h="Everything your customers look for.",
    what_p="People look you up before they call or visit. Your website gives them what they need in one place, and makes it easy to reach you.",
    w1="Your services, photos and contact details on one clear page", w2="A design that looks right on phones, tablets and computers",
    w3="Your own domain name connected", w4="In English or French",
    f1="Phone", f2="Tablet", f3="Computer",
    pr_k="Pricing", pr_h="One simple price.", pr_p="You see your website before you pay anything.",
    p1h="Free preview", p1n="No card, no commitment", p1a="Your homepage, designed for your business", p1b="A private link to look at and share", p1c="Yours to accept or refuse",
    p2h="Your website, online", p2n="+ @MONTHLY@/month for hosting", p2a="Your website online, one-time price", p2b="Hosting taken care of", p2c="Your own domain name connected", p2d="Small text and photo changes included",
    one_time="one time", choose="Get my free preview",
    about_k="Who we are", about_h="A small agency for local businesses.",
    about_p="Ascend Marketing is a Quebec-based agency that designs and hosts websites. We believe a good website shouldn't be reserved for companies with big budgets.",
    v1h="Made in Quebec", v1p="We're a local business ourselves. We work in English and French with shops, restaurants, salons and trades.",
    v2h="No technical headaches", v2p="Hosting, domain name, updates: we take care of it. You have a business to run.",
    v3h="Built on trust", v3p="That's why you see your website before you pay. If you don't want it online, you don't owe us a cent.",
    faq_k="FAQ", faq_h="Questions, answered.",
    q1="Is the preview really free?", a1="Yes. We design it and send you the link. You pay only if you want us to put it online. If it isn't right for you, you owe nothing.",
    q2="What do you need from me?", a2="Usually just your business name to start: we work from the details and photos you already show online. You can send us changes afterwards.",
    q3="Do I need a domain name?", a3="No. If you already have one, we connect it. If you don't, your website goes online at an address we give you, and you can connect your own later.",
    q4="What does the monthly price cover?", a4="Hosting, your domain name's connection, and small text or photo changes when you ask for them.",
    q5="Who answers when I call or text?", a5="Max, our virtual assistant, answers first so you're never left waiting, and our team follows up personally on anything that matters.",
    ct_h="See your website before you pay.", ct_p="Send us your business name and we'll design a free preview. You can also call, text or email us.",
    ct_call="Call", ct_text="Text us", ct_mail="Email",
    privacy="Privacy policy", terms="Terms of Service", rights="All rights reserved.",
    fm_h="Get your free website preview", fm_name="Your name", fm_business="Business name", fm_email="Email",
    fm_phone="Phone", fm_website="Website or Instagram", fm_message="Anything we should know?",
    fm_send="Send", fm_ok="Thanks! We've got your request — we'll be in touch very soon.",
    fm_err_fields="Please add your name, an email or phone number, and tick the first box.",
    fm_err_sms="With only a phone number, we can only answer by text: tick the text-message box or add an email.",
    fm_err_net="Something went wrong. Please call or text us instead.",
    fm_err_rate="Too many requests. Please try again a bit later, or call us.",
    lang_btn="FR", lang_label="Passer au français", theme_label="Switch light/dark theme", cur_label="Currency",
    ct_small="Calls and texts are answered first by Max, our AI assistant. Calls may be recorded. Message frequency varies; message and data rates may apply. Reply HELP for help, STOP to opt out.",
    fm_consent="I agree that Ascend Marketing may contact me by email or phone about my request. I can opt out at any time.",
    fm_sms='Optional: text me about my request. I agree to receive conversational text messages from Ascend Marketing at the phone number above (answered by Max, our AI assistant). Message frequency varies. Message and data rates may apply. Reply HELP for help, STOP to opt out. Consent is not a condition of purchase. <a href="https://go.tryascendmarketing.com/terms" target="_blank" rel="noopener">Terms</a> · <a href="https://go.tryascendmarketing.com/privacy" target="_blank" rel="noopener">Privacy</a>',
)
FR = dict(
    title="Ascend Marketing — Sites Web pour entreprises locales",
    desc="Nous créons des sites Web pour les entreprises locales. Voyez d'abord un aperçu gratuit du vôtre — vous payez seulement si vous le voulez en ligne.",
    tag="Sites Web", nav_how="Comment ça marche", nav_pricing="Tarifs", nav_about="À propos", nav_faq="FAQ",
    nav_contact="Contact", nav_cta="Aperçu gratuit",
    eyebrow="Nouveaux clients au Québec et en Ontario",
    h1a="Un site Web dont votre entreprise", h1b="peut être fière.",
    lead="On crée le site Web de votre entreprise à partir de vos renseignements et de vos photos. Voyez d'abord l'aperçu — <strong>vous payez seulement si vous le voulez en ligne.</strong>",
    cta1="Recevoir mon aperçu gratuit", cta2="Voir les tarifs",
    trust1="Aperçu gratuit", trust2="Français et anglais", trust3="Parfait sur tous les téléphones",
    url="votreentreprise.ca",
    scene1="La plomberie, bien faite.", scene1s="Demander une soumission", scene2="Votre nouveau look commence ici.", scene2s="Prendre rendez-vous", scene3="Ouvert tard. Tous les soirs.", scene3s="Voir le menu",
    chip1b="Payez seulement si vous le voulez", chip1s="Aucun risque pour vous", chip2b="Aperçu gratuit d'abord", chip2s="Fait à partir de vos photos",
    how_k="Comment ça marche", how_h="Du nom de votre entreprise à un site Web.", how_p="Pas de longues rencontres, pas de contrat, pas de jargon technique. Voici tout le processus.",
    s1h="Dites-nous le nom de votre entreprise", s1p="Remplissez le court formulaire plus bas. C'est habituellement tout ce qu'il nous faut : on part de ce que votre entreprise montre déjà en ligne.",
    s2h="Voyez votre aperçu gratuit", s2p="On crée votre page d'accueil et on vous envoie un lien. Regardez-la sur votre téléphone ou votre ordinateur, et prenez votre temps.",
    s3h="On le met en ligne", s3p="Il vous plaît? On le met en ligne pour vous et on s'occupe du côté technique. Sinon, vous ne nous devez rien.",
    what_k="Ce que vous obtenez", what_h="Tout ce que vos clients cherchent.",
    what_p="Les gens vous cherchent en ligne avant d'appeler ou de passer. Votre site leur donne tout au même endroit et leur permet de vous joindre facilement.",
    w1="Vos services, vos photos et vos coordonnées sur une page claire", w2="Un design réussi sur téléphone, tablette et ordinateur",
    w3="Votre propre nom de domaine branché", w4="En français ou en anglais",
    f1="Téléphone", f2="Tablette", f3="Ordinateur",
    pr_k="Tarifs", pr_h="Un prix simple.", pr_p="Vous voyez votre site Web avant de payer quoi que ce soit.",
    p1h="Aperçu gratuit", p1n="Sans carte, sans engagement", p1a="Votre page d'accueil, conçue pour votre entreprise", p1b="Un lien privé à regarder et à partager", p1c="Libre à vous d'accepter ou de refuser",
    p2h="Votre site Web, en ligne", p2n="+ @MONTHLY@/mois pour l'hébergement", p2a="Votre site Web en ligne, prix payé une seule fois", p2b="On s'occupe de l'hébergement", p2c="Votre propre nom de domaine branché", p2d="Petits changements de texte et de photos inclus",
    one_time="une seule fois", choose="Recevoir mon aperçu gratuit",
    about_k="Qui sommes-nous", about_h="Une petite agence pour les entreprises d'ici.",
    about_p="Ascend Marketing est une agence québécoise qui crée et héberge des sites Web. Selon nous, un bon site ne devrait pas être réservé aux entreprises qui ont de gros budgets.",
    v1h="Fait au Québec", v1p="Nous sommes nous-mêmes une entreprise locale. Nous travaillons en français et en anglais avec des boutiques, des restaurants, des salons et des gens de métier.",
    v2h="Aucun casse-tête technique", v2p="Hébergement, nom de domaine, mises à jour : on s'en occupe. Vous avez une entreprise à faire rouler.",
    v3h="Bâti sur la confiance", v3p="C'est pourquoi vous voyez votre site avant de payer. Si vous ne le voulez pas en ligne, vous ne nous devez pas un sou.",
    faq_k="FAQ", faq_h="Vos questions, nos réponses.",
    q1="L'aperçu est-il vraiment gratuit?", a1="Oui. On le crée et on vous envoie le lien. Vous payez seulement si vous voulez qu'on le mette en ligne. S'il ne vous convient pas, vous ne devez rien.",
    q2="De quoi avez-vous besoin de ma part?", a2="Habituellement, seulement du nom de votre entreprise pour commencer : on part des renseignements et des photos que vous montrez déjà en ligne. Vous pourrez ensuite nous demander des changements.",
    q3="Ai-je besoin d'un nom de domaine?", a3="Non. Si vous en avez déjà un, on le branche. Sinon, votre site est mis en ligne à une adresse qu'on vous donne, et vous pourrez brancher la vôtre plus tard.",
    q4="Que comprend le prix mensuel?", a4="L'hébergement, le branchement de votre nom de domaine et les petits changements de texte ou de photos, sur demande.",
    q5="Qui répond quand j'appelle ou que je texte?", a5="Max, notre assistant virtuel, répond en premier pour que vous n'attendiez jamais, et notre équipe fait un suivi personnel pour tout ce qui compte.",
    ct_h="Voyez votre site avant de payer.", ct_p="Envoyez-nous le nom de votre entreprise et on crée un aperçu gratuit. Vous pouvez aussi nous appeler, nous texter ou nous écrire.",
    ct_call="Appeler", ct_text="Texter", ct_mail="Courriel",
    privacy="Politique de confidentialité", terms="Conditions d'utilisation", rights="Tous droits réservés.",
    fm_h="Recevez l'aperçu gratuit de votre site", fm_name="Votre nom", fm_business="Nom de l'entreprise", fm_email="Courriel",
    fm_phone="Téléphone", fm_website="Site web ou Instagram", fm_message="Quelque chose à nous dire?",
    fm_send="Envoyer", fm_ok="Merci! Nous avons bien reçu votre demande — on vous revient très bientôt.",
    fm_err_fields="Ajoutez votre nom, un courriel ou un numéro de téléphone, et cochez la première case.",
    fm_err_sms="Avec seulement un numéro de téléphone, on ne peut répondre que par texto : cochez la case des textos ou ajoutez un courriel.",
    fm_err_net="Un problème est survenu. Appelez-nous ou textez-nous plutôt.",
    fm_err_rate="Trop de demandes. Réessayez un peu plus tard, ou appelez-nous.",
    lang_btn="EN", lang_label="Switch to English", theme_label="Changer le thème clair/sombre", cur_label="Devise",
    ct_small="Les appels et textos sont d'abord traités par Max, notre assistant IA. Les appels peuvent être enregistrés. La fréquence des messages varie; des frais de messagerie et de données peuvent s'appliquer. Répondez AIDE pour de l'aide, STOP pour vous désabonner.",
    fm_consent="J'accepte qu'Ascend Marketing me contacte par courriel ou téléphone au sujet de ma demande. Je peux me désabonner en tout temps.",
    fm_sms="Facultatif : textez-moi au sujet de ma demande. J'accepte de recevoir des textos conversationnels d'Ascend Marketing au numéro ci-dessus (traités par Max, notre assistant IA). La fréquence des messages varie. Des frais de messagerie et de données peuvent s'appliquer. Répondez AIDE pour de l'aide, STOP pour vous désabonner. Le consentement n'est pas une condition d'achat. <a href=\"https://go.tryascendmarketing.com/conditions\" target=\"_blank\" rel=\"noopener\">Conditions</a> · <a href=\"https://go.tryascendmarketing.com/confidentialite\" target=\"_blank\" rel=\"noopener\">Confidentialité</a>",
)
assert EN.keys() == FR.keys(), EN.keys() ^ FR.keys()

PAGE = (ROOT / "page.html.tmpl").read_text(encoding="utf-8")


def _monthly(lang: str) -> str:
    usd, cad = PRICES["USD"]["monthly"], PRICES["CAD"]["monthly"]
    amount = f'<span data-amount data-usd="{usd}" data-cad="{cad}">{usd}</span>'
    return f"{amount}&nbsp;$" if lang == "fr" else f"${amount}"


def build() -> None:
    en = {k: v.replace("@MONTHLY@", _monthly("en")) for k, v in EN.items()}
    fr = {k: v.replace("@MONTHLY@", _monthly("fr")) for k, v in FR.items()}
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
