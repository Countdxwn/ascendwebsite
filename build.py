"""Builds index.html: one page, English in the HTML, French swapped in by the EN/FR button.
Run:  python build.py   (edit EN / FR / PRICE below, then rebuild).
The example websites in examples/ were designed by JARVIS for businesses we invented."""
import json
from pathlib import Path
from string import Template

ROOT = Path(__file__).parent
PHONE = "+18668649281"
PHONE_SHOWN = "+1 866 864 9281"
EMAIL = "chris@tryascendmarketing.com"
PRIVACY_BASE = "https://go.tryascendmarketing.com"
SITE = "https://tryascendmarketing.com"
PRICE = {"site": 399, "monthly": 25}  # CAD, same as JARVIS's prices

# The examples: folder in examples/, business name, and the page colours when it is picked:
# field, text on it, accent, text on the accent.
EXAMPLES = [
    ("zita", "Pizzéria Tante Zita", "#bf1f1e", "#ffffff", "#ffd23c", "#2a0b08"),
    ("goutte", "Plomberie Bonne Goutte", "#0c4a94", "#ffffff", "#ffc62e", "#10203a"),
    ("meche", "Salon Mèche Douce", "#f1cfcd", "#3a1428", "#6f2a4c", "#ffffff"),
    ("lune", "Bistro Lune Pâle", "#33231c", "#fbefdc", "#dfb35c", "#241509"),
    ("moose", "Iron Moose Gym", "#ff5f22", "#1b0c05", "#1b0c05", "#ffffff"),
    ("owl", "Copper Owl Roofing", "#17594f", "#ffffff", "#f0a263", "#1c1208"),
]

LINE = 'viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"'
I = {
    "logo": '<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="8" fill="currentColor"/><path d="M8 23 16 8l8 15h-4.2L16 15.6 12.2 23z" fill="var(--c)"/></svg>',
    "phone": f'<svg {LINE}><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
    "chat": f'<svg {LINE}><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>',
    "mail": f'<svg {LINE}><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/></svg>',
    "lock": f'<svg {LINE}><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>',
    "out": f'<svg {LINE}><path d="M7 17 17 7M8 7h9v9"/></svg>',
}

EN = dict(
    title="Ascend Marketing — Websites for local businesses",
    desc="We design websites for local businesses. See a free preview of yours first — you pay only if you want it online.",
    nav_ex="Examples", nav_how="How it works", nav_pricing="Price", nav_faq="Questions", nav_cta="Get a free preview",
    h1="See your new website before you pay for it.",
    lead="Tell us your business name. We design a website that looks like your business and send you a free preview. You pay only if you want it online.",
    hf_label="Your business name", cta="Get my free preview",
    pick="Pick a business", t_zita="Pizzeria", t_goutte="Plumber", t_meche="Hair salon", t_lune="Bistro", t_moose="Gym", t_owl="Roofer",
    cap="Example for a made-up business", open="Open this website",
    ex_h="Your business has its own look. Your website should too.",
    ex_p="We start from your logo, your colours, your photos and the way you work. These six are complete examples, made for businesses we invented. Open one and look around.",
    see="Open",
    what_h="Everything a customer looks for, on one page.",
    what_p="People look you up before they call or visit. Your website answers their questions and makes it easy to reach you.",
    w1h="A phone button in plain sight", w1p="One tap on their phone and they're calling you.",
    w2h="Your services, clearly laid out", w2p="Customers know right away if you do what they need.",
    w3h="Your own photos", w3p="We pick the best of what you already show online. You can send others afterwards.",
    w4h="Your hours, address and phone number", w4p="In one place, easy to find.",
    w5h="In French or in English", w5p="Whichever your customers speak.",
    how_h="From your business name to your own website.",
    how_p="No long meetings, no contract, no technical talk.",
    s1h="Tell us your business name", s1p="That's usually all we need: we work from what your business already shows online.",
    s2h="Look at your free preview", s2p="We send you a private link. Open it on your phone, show it around, and take your time.",
    s3h="We put it online", s3p="Like it? We put it online and take care of the technical side. If not, you owe us nothing.",
    s2msg="Your website preview is ready",
    pr_h="One price. You see it first.",
    pr0="$0", pr0h="to see your preview", pr0p="No card, no commitment. Your homepage, designed for your business, yours to accept or refuse.",
    pr1="$@SITE@", pr1h="one time, to put it online", pr1p="Your website goes live. If you have a domain name, we connect it.",
    pr2="$@MONTHLY@", pr2h="a month for hosting", pr2p="We keep it running and make small text and photo changes when you ask.",
    pr_note="Prices in Canadian dollars.",
    about_h="A small agency from Quebec.",
    about_p="Ascend Marketing designs and hosts websites for shops, restaurants, salons and trades in Quebec and Ontario. We're a local business ourselves, and we work in French and English. We believe a good website shouldn't be reserved for companies with big budgets. That's why you see yours before you pay.",
    faq_h="Good questions",
    q1="Is the preview really free?", a1="Yes. We design it and send you the link. You pay only if you want us to put it online. If it isn't right for you, you owe nothing.",
    q2="What do you need from me?", a2="Usually just your business name to start: we work from the details and photos you already show online. You can send us changes afterwards.",
    q3="Do I need a domain name?", a3="No. If you already have one, we connect it. If you don't, your website goes online at an address we give you, and you can connect your own later.",
    q4="What does the monthly price cover?", a4="Hosting, your domain name's connection, and small text or photo changes when you ask for them.",
    q5="Who answers when I call or text?", a5="Max, our virtual assistant, answers first so you're never left waiting, and our team follows up personally on anything that matters.",
    ct_h="Let's see what yours looks like.", ct_p="Send us your business name and we'll design a free preview. You can also call, text or email us.",
    ct_call="Call", ct_text="Text us", ct_mail="Email",
    privacy="Privacy policy", terms="Terms of Service", rights="All rights reserved.",
    fm_h="Get your free website preview", fm_name="Your name", fm_business="Business name", fm_email="Email",
    fm_phone="Phone", fm_website="Website or Instagram", fm_message="Anything we should know?",
    fm_send="Send", fm_ok="Thanks! We've got your request — we'll be in touch very soon.",
    fm_err_fields="Please add your name, an email or phone number, and tick the first box.",
    fm_err_sms="With only a phone number, we can only answer by text: tick the text-message box or add an email.",
    fm_err_net="Something went wrong. Please call or text us instead.",
    fm_err_rate="Too many requests. Please try again a bit later, or call us.",
    lang_btn="Français", lang_label="Passer au français",
    ct_small="Calls and texts are answered first by Max, our AI assistant. Calls may be recorded. Message frequency varies; message and data rates may apply. Reply HELP for help, STOP to opt out.",
    fm_consent="I agree that Ascend Marketing may contact me by email or phone about my request. I can opt out at any time.",
    fm_sms='Optional: text me about my request. I agree to receive conversational text messages from Ascend Marketing at the phone number above (answered by Max, our AI assistant). Message frequency varies. Message and data rates may apply. Reply HELP for help, STOP to opt out. Consent is not a condition of purchase. <a href="https://go.tryascendmarketing.com/terms" target="_blank" rel="noopener">Terms</a> · <a href="https://go.tryascendmarketing.com/privacy" target="_blank" rel="noopener">Privacy</a>',
)
FR = dict(
    title="Ascend Marketing — Sites Web pour entreprises locales",
    desc="Nous créons des sites Web pour les entreprises locales. Voyez d'abord un aperçu gratuit du vôtre — vous payez seulement si vous le voulez en ligne.",
    nav_ex="Exemples", nav_how="Comment ça marche", nav_pricing="Prix", nav_faq="Questions", nav_cta="Aperçu gratuit",
    h1="Voyez votre nouveau site Web avant de le payer.",
    lead="Dites-nous le nom de votre entreprise. On conçoit un site Web qui lui ressemble et on vous envoie un aperçu gratuit. Vous payez seulement si vous le voulez en ligne.",
    hf_label="Le nom de votre entreprise", cta="Recevoir mon aperçu gratuit",
    pick="Choisissez un commerce", t_zita="Pizzéria", t_goutte="Plombier", t_meche="Salon de coiffure", t_lune="Bistro", t_moose="Gym", t_owl="Couvreur",
    cap="Exemple pour un commerce fictif", open="Ouvrir ce site",
    ex_h="Votre entreprise a son propre style. Votre site aussi.",
    ex_p="On part de votre logo, de vos couleurs, de vos photos et de votre façon de travailler. Voici six exemples complets, faits pour des commerces qu'on a inventés. Ouvrez-en un et faites le tour.",
    see="Ouvrir",
    what_h="Tout ce que vos clients cherchent, sur une seule page.",
    what_p="Les gens vous cherchent en ligne avant d'appeler ou de passer. Votre site répond à leurs questions et leur permet de vous joindre facilement.",
    w1h="Un bouton d'appel bien en vue", w1p="Un toucher sur leur téléphone et ils vous appellent.",
    w2h="Vos services, clairement présentés", w2p="Vos clients savent tout de suite si vous faites ce qu'ils cherchent.",
    w3h="Vos propres photos", w3p="On choisit les meilleures parmi celles que vous montrez déjà en ligne. Vous pourrez en envoyer d'autres ensuite.",
    w4h="Vos heures, votre adresse et votre numéro", w4p="Au même endroit, faciles à trouver.",
    w5h="En français ou en anglais", w5p="Selon la langue de vos clients.",
    how_h="Du nom de votre entreprise à votre propre site Web.",
    how_p="Pas de longues rencontres, pas de contrat, pas de jargon technique.",
    s1h="Dites-nous le nom de votre entreprise", s1p="C'est habituellement tout ce qu'il nous faut : on part de ce que votre entreprise montre déjà en ligne.",
    s2h="Regardez votre aperçu gratuit", s2p="On vous envoie un lien privé. Ouvrez-le sur votre téléphone, montrez-le autour de vous et prenez votre temps.",
    s3h="On le met en ligne", s3p="Il vous plaît? On le met en ligne et on s'occupe du côté technique. Sinon, vous ne nous devez rien.",
    s2msg="L'aperçu de votre site est prêt",
    pr_h="Un seul prix. Et vous voyez avant.",
    pr0="0&nbsp;$", pr0h="pour voir votre aperçu", pr0p="Sans carte, sans engagement. Votre page d'accueil, conçue pour votre entreprise. Libre à vous d'accepter ou de refuser.",
    pr1="@SITE@&nbsp;$", pr1h="une seule fois, pour le mettre en ligne", pr1p="Votre site est en ligne. Si vous avez un nom de domaine, on le branche.",
    pr2="@MONTHLY@&nbsp;$", pr2h="par mois pour l'hébergement", pr2p="On garde votre site en marche et on fait les petits changements de texte et de photos, sur demande.",
    pr_note="Prix en dollars canadiens.",
    about_h="Une petite agence du Québec.",
    about_p="Ascend Marketing crée et héberge des sites Web pour des boutiques, des restaurants, des salons et des gens de métier du Québec et de l'Ontario. Nous sommes nous-mêmes une entreprise locale, et nous travaillons en français et en anglais. Selon nous, un bon site ne devrait pas être réservé aux entreprises qui ont de gros budgets. C'est pourquoi vous voyez le vôtre avant de payer.",
    faq_h="De bonnes questions",
    q1="L'aperçu est-il vraiment gratuit?", a1="Oui. On le crée et on vous envoie le lien. Vous payez seulement si vous voulez qu'on le mette en ligne. S'il ne vous convient pas, vous ne devez rien.",
    q2="De quoi avez-vous besoin de ma part?", a2="Habituellement, seulement du nom de votre entreprise pour commencer : on part des renseignements et des photos que vous montrez déjà en ligne. Vous pourrez ensuite nous demander des changements.",
    q3="Ai-je besoin d'un nom de domaine?", a3="Non. Si vous en avez déjà un, on le branche. Sinon, votre site est mis en ligne à une adresse qu'on vous donne, et vous pourrez brancher la vôtre plus tard.",
    q4="Que comprend le prix mensuel?", a4="L'hébergement, le branchement de votre nom de domaine et les petits changements de texte ou de photos, sur demande.",
    q5="Qui répond quand j'appelle ou que je texte?", a5="Max, notre assistant virtuel, répond en premier pour que vous n'attendiez jamais, et notre équipe fait un suivi personnel pour tout ce qui compte.",
    ct_h="Voyons à quoi ressemble le vôtre.", ct_p="Envoyez-nous le nom de votre entreprise et on crée un aperçu gratuit. Vous pouvez aussi nous appeler, nous texter ou nous écrire.",
    ct_call="Appeler", ct_text="Texter", ct_mail="Courriel",
    privacy="Politique de confidentialité", terms="Conditions d'utilisation", rights="Tous droits réservés.",
    fm_h="Recevez l'aperçu gratuit de votre site", fm_name="Votre nom", fm_business="Nom de l'entreprise", fm_email="Courriel",
    fm_phone="Téléphone", fm_website="Site web ou Instagram", fm_message="Quelque chose à nous dire?",
    fm_send="Envoyer", fm_ok="Merci! Nous avons bien reçu votre demande — on vous revient très bientôt.",
    fm_err_fields="Ajoutez votre nom, un courriel ou un numéro de téléphone, et cochez la première case.",
    fm_err_sms="Avec seulement un numéro de téléphone, on ne peut répondre que par texto : cochez la case des textos ou ajoutez un courriel.",
    fm_err_net="Un problème est survenu. Appelez-nous ou textez-nous plutôt.",
    fm_err_rate="Trop de demandes. Réessayez un peu plus tard, ou appelez-nous.",
    lang_btn="English", lang_label="Switch to English",
    ct_small="Les appels et textos sont d'abord traités par Max, notre assistant IA. Les appels peuvent être enregistrés. La fréquence des messages varie; des frais de messagerie et de données peuvent s'appliquer. Répondez AIDE pour de l'aide, STOP pour vous désabonner.",
    fm_consent="J'accepte qu'Ascend Marketing me contacte par courriel ou téléphone au sujet de ma demande. Je peux me désabonner en tout temps.",
    fm_sms="Facultatif : textez-moi au sujet de ma demande. J'accepte de recevoir des textos conversationnels d'Ascend Marketing au numéro ci-dessus (traités par Max, notre assistant IA). La fréquence des messages varie. Des frais de messagerie et de données peuvent s'appliquer. Répondez AIDE pour de l'aide, STOP pour vous désabonner. Le consentement n'est pas une condition d'achat. <a href=\"https://go.tryascendmarketing.com/conditions\" target=\"_blank\" rel=\"noopener\">Conditions</a> · <a href=\"https://go.tryascendmarketing.com/confidentialite\" target=\"_blank\" rel=\"noopener\">Confidentialité</a>",
)
assert EN.keys() == FR.keys(), EN.keys() ^ FR.keys()

PAGE = (ROOT / "page.html.tmpl").read_text(encoding="utf-8")


def _colours() -> str:
    return "".join(f'[data-ex="{k}"]{{--c:{c};--t:{t};--a:{a};--at:{at}}}'
                   for k, _, c, t, a, at in EXAMPLES)


def _stack(kind: str, w: int, h: int) -> str:
    """The six pictures of one kind on top of each other; the first shows, the others are
    fetched once the page has loaded (site.js)."""
    out = []
    for n, (k, *_rest) in enumerate(EXAMPLES):
        src = f'src="/assets/ex/{k}-{kind}.webp"' if n == 0 else f'data-src="/assets/ex/{k}-{kind}.webp"'
        out.append(f'<img {src} data-for="{k}"{" class=on" if n == 0 else ""} width="{w}" height="{h}" alt="">')
    return "".join(out)


def _tabs(en: dict) -> str:
    return "".join(
        f'<button type="button" data-pick="{k}" aria-pressed="{"true" if n == 0 else "false"}" data-i18n="t_{k}">{en["t_" + k]}</button>'
        for n, (k, *_rest) in enumerate(EXAMPLES))


def _stripes(en: dict) -> str:
    return "".join(
        f'<a data-ex="{k}" href="/examples/{k}/"><span data-i18n="t_{k}">{en["t_" + k]}</span><b>{name}</b>'
        f'<em><i data-i18n="see">{en["see"]}</i>{I["out"]}</em>'
        f'<img src="/assets/ex/{k}-m.webp" width="780" height="1688" loading="lazy" alt=""></a>'
        for k, name, *_rest in EXAMPLES)


def _prices(d: dict) -> dict:
    return {k: v.replace("@SITE@", str(PRICE["site"])).replace("@MONTHLY@", str(PRICE["monthly"]))
            for k, v in d.items()}


def build() -> None:
    en, fr = _prices(EN), _prices(FR)
    values = dict(en)
    values.update({f"i_{k}": v for k, v in I.items()})
    values.update(phone=PHONE, phone_shown=PHONE_SHOWN, email=EMAIL, site=SITE,
                  lead_url=PRIVACY_BASE + "/lead", privacy_base=PRIVACY_BASE,
                  colours=_colours(), tabs=_tabs(en), stripes=_stripes(en),
                  desktops=_stack("d", 1600, 1000), phones=_stack("m", 780, 1688),
                  names_json=json.dumps({k: n for k, n, *_ in EXAMPLES}, ensure_ascii=False))
    # "</" can't appear inside the JSON <script> block.
    values["i18n_json"] = json.dumps({"en": en, "fr": fr}, ensure_ascii=False).replace("</", "<\\/")
    (ROOT / "index.html").write_text(Template(PAGE).substitute(values), encoding="utf-8", newline="\n")
    print("wrote index.html")


if __name__ == "__main__":
    build()
