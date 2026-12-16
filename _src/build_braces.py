#!/usr/bin/env python3
"""Braces and Splints page (English + Spanish): /patient-resources/braces/ (+ index-es.html).

Content: Dr. Kim's own recommendations and disclaimer (chat, 2026-12-10).
Products: Amazon links Dr. Kim supplied (2026-12-10); names taken from those listing URLs, links reduced to
amazon.com/dp/<ASIN> (no tracking or affiliate tags). No Amazon/manufacturer photos: those are copyrighted.
Illustrations are original SVG drawings made for this site.
Called from build_guides.build(), which passes the shared header/footer and adds the URLs to the sitemap.
"""
import html, json, os


def _hand(overlay, title):
    """Palm-side right hand + forearm, with a brace overlay."""
    return f"""<svg class="br-ill" viewBox="0 0 200 270" role="img" aria-label="{title}">
<g stroke="#0e2a20" stroke-width="2.5" stroke-linejoin="round" fill="#fff">
<rect x="62" y="40" width="22" height="88" rx="11"/>
<rect x="88" y="24" width="22" height="104" rx="11"/>
<rect x="114" y="32" width="22" height="96" rx="11"/>
<rect x="140" y="56" width="20" height="72" rx="10"/>
<rect x="46" y="114" width="24" height="76" rx="12" transform="rotate(-36 58 190)"/>
<rect x="72" y="200" width="78" height="70"/>
<rect x="60" y="112" width="102" height="108" rx="28"/>
</g>
{overlay}
</svg>"""


BR = 'fill="#39504a" stroke="#0e2a20" stroke-width="2.5" stroke-linejoin="round"'
ST = 'stroke="#c9a86a" stroke-width="5" stroke-linecap="round"'
# Slightly wider than the drawn hand (x 60-162) and forearm (x 72-150), so the brace wraps all the way around
LONG = f'<path d="M56 152 Q111 138 166 152 L166 194 Q165 216 155 228 L155 269 L67 269 L67 228 Q57 216 56 194 Z" {BR}/>'
THUMB = f'<rect x="43" y="150" width="30" height="42" rx="11" transform="rotate(-36 58 190)" {BR}/>'
OVERLAY = {
    "wrist": LONG + f'<path d="M62 176 L160 176" {ST}/><path d="M66 212 L156 212" {ST}/><path d="M73 248 L149 248" {ST}/>',
    "spica": THUMB + LONG + f'<path d="M64 196 L158 196" {ST}/><path d="M73 240 L149 240" {ST}/>',
    "cmc": THUMB + f'<path d="M56 152 Q111 138 166 152 L166 194 Q165 214 155 224 Q111 232 67 224 Q57 214 56 194 Z" {BR}/>'
           f'<path d="M64 196 L158 196" {ST}/>',
    "tfcc": f'<path d="M66 206 Q111 198 156 206 L156 246 Q111 254 66 246 Z" {BR}/>'
            f'<path d="M72 217 L150 217" {ST}/><path d="M72 236 L150 236" {ST}/>',
    "buddy": f'<rect x="110" y="84" width="54" height="16" rx="5" {BR}/><rect x="110" y="104" width="54" height="10" rx="4" fill="#c9a86a" stroke="#0e2a20" stroke-width="2"/>',
}

PRODUCTS = [  # key, asin, product name (from the listing URL), guide slugs
    ("wrist", "B00YBP7Q3Y", "ProCare Quick-Fit Wrist Support Brace", ["carpal-tunnel"]),
    ("tfcc", "B0056PQV2K", "WristWidget", ["tfcc-tear"]),  # link from Dr. Kim, 2026-12-13
    ("spica", "B006LN9HUO", "Össur De Quervain's thumb spica brace", ["de-quervain"]),
    ("cmc", "B003DQKAC6", "Comfort Cool Arthritis Thumb Splint", ["thumb-cmc-arthritis"]),
    ("buddy", "B0FCWSXTSV", "Wisesso adjustable finger buddy straps", ["finger-sprain", "hand-finger-fractures"]),
]

C = {
    "en": {
        "path": "/patient-resources/braces/",
        "title": "Braces and Splints Dr. Kim Recommends",
        "desc": "Wrist braces, thumb spica splints, thumb arthritis splints, and buddy straps that hand surgeon Dr. Raymond Y. Kim recommends, with direct links to buy them.",
        "eyebrow": "Patient Resources",
        "h1": "Braces and Splints",
        "lede": "The types of braces Dr. Kim most often recommends, with links to buy them directly. Use a brace only for the condition and in the way Dr. Kim recommends for you.",
        "why_h": "Why we suggest buying directly",
        "why": "Even with insurance, copays and coinsurance often make a brace cost about the same as, or more than, buying it yourself, and ordering online avoids waiting for insurance approval.",
        "fin_h": "No financial relationship",
        "fin": "Dr. Kim has no financial interest in these products or companies and earns nothing from these links. They are not affiliate links.",
        "size_h": "Check the size and side",
        "size": "Before you order, read the product's sizing chart and measure as it describes. Many braces come in right and left versions; choose the hand that needs the brace.",
        "k": "Braces",
        "h2": "What Dr. Kim recommends",
        "fit_h": "Buying a wrist brace? Check the fit",
        "fit_pics": [("Good fit", "Knuckles bend to 90 degrees, so you can make a full fist.", "Side view of a full fist with the knuckle bent to 90 degrees."),
                     ("Poor fit", "Knuckles cannot bend all the way. A brace that blocks this motion can leave your fingers stiff.", "Side view of a partial fist with the knuckle stopping at about 110 degrees instead of 90.")],
        "fit": "With the brace on, you should be able to bend your fingers 90 degrees at the knuckles. This means the brace fits properly and your fingers can move through their full range of motion while you wear it.",
        "items": {
            "wrist": ("Wrist brace (cock-up splint)", "Holds the wrist straight and supported.",
                      "Most wrist sprains, and carpal tunnel syndrome."),
            "tfcc": ("WristWidget (TFCC wrist support)", "A narrow strap that wraps around the wrist and supports it, leaving your hand, thumb, and fingers free.",
                     "TFCC injuries, which cause pain on the pinky side of the wrist."),
            "spica": ("Forearm-based thumb spica splint", "Supports both the thumb and the wrist, starting on the forearm.",
                      "De Quervain's tenosynovitis, sometimes called “mommy's wrist.” The tendons involved run from the forearm to the thumb, so the splint needs to cover both."),
            "cmc": ("Thumb arthritis splint", "A soft, lower-profile support for the base of the thumb.",
                    "Arthritis at the base of the thumb (basal joint, or CMC, arthritis)."),
            "buddy": ("Buddy straps", "Strap an injured finger to the finger next to it, so the healthy finger acts as a splint.",
                      "Some finger pain and certain stable finger fractures. Use buddy straps only if Dr. Kim has recommended them for you."),
        },
        "for": "Recommended for", "prod": "Product", "conds": "Conditions", "buy": "View on Amazon", "guide": "Condition guide",
        "guides": {"carpal-tunnel": "Carpal tunnel syndrome", "tfcc-tear": "TFCC tear", "de-quervain": "De Quervain's tenosynovitis",
                   "thumb-cmc-arthritis": "Thumb arthritis", "finger-sprain": "Finger sprains",
                   "hand-finger-fractures": "Hand and finger fractures"},
        "ill": "Illustration",
        "note": "Prices and listings on Amazon change. Wear your brace as Dr. Kim has instructed, and call the office at (718) 208-1440 with any questions.",
    },
    "es": {
        "path": "/patient-resources/braces/index-es.html",
        "title": "Férulas y soportes que recomienda el Dr. Kim",
        "desc": "Muñequeras, férulas de pulgar, férulas para artritis del pulgar y cintas para dedos que recomienda el cirujano de mano Dr. Raymond Y. Kim, con enlaces directos para comprarlas.",
        "eyebrow": "Recursos para pacientes",
        "h1": "Férulas y soportes",
        "lede": "Los tipos de férulas que el Dr. Kim recomienda con más frecuencia, con enlaces para comprarlas directamente. Use una férula solo para la condición y de la forma que el Dr. Kim le indique.",
        "why_h": "Por qué sugerimos comprarla directamente",
        "why": "Aun con seguro, los copagos y el coseguro suelen hacer que una férula cueste lo mismo o más que comprarla usted mismo, y comprarla en línea evita esperar la aprobación del seguro.",
        "fin_h": "Sin relación económica",
        "fin": "El Dr. Kim no tiene ningún interés económico en estos productos ni en estas compañías y no gana nada con estos enlaces. No son enlaces de afiliados.",
        "size_h": "Revise la talla y el lado",
        "size": "Antes de pedirla, lea la tabla de tallas del producto y mídase como se indica. Muchas férulas vienen en versión derecha e izquierda; elija la mano que necesita la férula.",
        "k": "Férulas",
        "h2": "Lo que recomienda el Dr. Kim",
        "fit_h": "¿Va a comprar una muñequera? Revise el ajuste",
        "fit_pics": [("Buen ajuste", "Los nudillos se doblan hasta 90 grados y puede cerrar el puño por completo.", "Vista lateral de un puño completo con el nudillo doblado a 90 grados."),
                     ("Mal ajuste", "Los nudillos no se doblan por completo. Una férula que bloquea este movimiento puede dejar los dedos rígidos.", "Vista lateral de un puño incompleto con el nudillo detenido en unos 110 grados en lugar de 90.")],
        "fit": "Con la muñequera puesta, debe poder doblar los dedos 90 grados en los nudillos. Esto significa que le queda bien y que puede mover los dedos por completo mientras la usa.",
        "items": {
            "wrist": ("Muñequera (férula de muñeca en extensión)", "Mantiene la muñeca recta y con soporte.",
                      "La mayoría de los esguinces de muñeca y el síndrome del túnel carpiano."),
            "tfcc": ("WristWidget (soporte de muñeca para el TFCC)", "Una banda angosta que rodea la muñeca y le da soporte, y deja libres la mano, el pulgar y los dedos.",
                     "Lesiones del TFCC (complejo fibrocartilaginoso triangular), que causan dolor en el lado del meñique de la muñeca."),
            "spica": ("Férula de pulgar desde el antebrazo (spica)", "Da soporte al pulgar y a la muñeca, empezando en el antebrazo.",
                      "Tenosinovitis de De Quervain, a veces llamada “muñeca de mamá”. Los tendones afectados van del antebrazo al pulgar, por eso la férula debe cubrir ambos."),
            "cmc": ("Férula para artritis del pulgar", "Un soporte suave y más pequeño para la base del pulgar.",
                    "Artritis en la base del pulgar (artritis basal o CMC)."),
            "buddy": ("Cintas para dedos (buddy straps)", "Sujetan el dedo lesionado al dedo de al lado, para que el dedo sano sirva de férula.",
                      "Algunos dolores de dedo y ciertas fracturas estables de dedo. Úselas solo si el Dr. Kim se las ha recomendado."),
        },
        "for": "Recomendada para", "prod": "Producto", "conds": "Condiciones", "buy": "Ver en Amazon", "guide": "Guía de la condición",
        "guides": {"carpal-tunnel": "Síndrome del túnel carpiano", "tfcc-tear": "Rotura del TFCC", "de-quervain": "Tenosinovitis de De Quervain",
                   "thumb-cmc-arthritis": "Artritis del pulgar", "finger-sprain": "Esguinces de dedo",
                   "hand-finger-fractures": "Fracturas de mano y dedos"},
        "ill": "Ilustración",
        "note": "Los precios y los productos en Amazon cambian. Use su férula como le indicó el Dr. Kim y llame a la oficina al (718) 208-1440 si tiene preguntas.",
    },
}


def build(header, footer, plaus):
    import ko_braces
    C["ko"] = ko_braces.KO  # Korean text lives in _src/ko_braces.py
    import build_guides as bg
    written = []
    for lang, c in C.items():
        other = "es" if lang == "en" else "en"  # any other version works for the switcher
        alt = C[other]["path"]
        sfx = bg.SFX[lang]
        e = html.escape
        cards = ""
        for key, asin, name, slugs in PRODUCTS:
            t, what, use = c["items"][key]
            links = "".join(f'<li><a href="/patient-resources/conditions/{s}/{sfx}">{e(c["guides"][s])} &rarr;</a></li>' for s in slugs)
            cards += (f'<article class="br-card" id="{key}"><div class="br-art">{_hand(OVERLAY[key], e(c["ill"] + ": " + t))}</div>'
                      f'<div class="br-body"><h3>{e(t)}</h3><p class="bs-p">{e(what)}</p>'
                      f'<p class="br-for"><b>{c["for"]}</b><br>{e(use)}</p>'
                      f'<div class="br-sec"><p class="br-label">{c["prod"]}</p><p class="br-name">{e(name)}</p>'
                      f'<a class="im-call plausible-event-name=Brace+Click" href="https://www.amazon.com/dp/{asin}" target="_blank" rel="noopener nofollow"><img class="amz-logo" src="/images/logos/amazon.svg" alt="" width="60" height="18">{c["buy"]} &#8599;</a></div>'
                      f'<div class="br-sec"><p class="br-label">{c["conds"]}</p><ul class="br-conds">{links}</ul></div></div></article>')
        fit_pics = "".join(
            f'<figure class="{cls}"><img src="/images/anatomy/knuckle-bend-{img}.jpg" alt="{e(alt_t)}" width="760" height="780" loading="lazy">'
            f'<figcaption><b>{mark} {e(lab)}</b>{e(txt)}</figcaption></figure>'
            for (cls, img, mark), (lab, txt, alt_t) in zip((("ok", "good", "&#10003;"), ("no", "stiff", "&#10005;")), c["fit_pics"]))
        body = f"""  <section class="page-hero guide-hero braces-hero">
    <div class="wrap">
      <div class="guide-top"><p class="eyebrow">{c["eyebrow"]}</p>{bg.lang_switch(lang, alt)}</div>
      <h1>{c["h1"]}</h1>
      <p>{e(c["lede"])}</p>
    </div>
  </section>
  <section class="block alt" id="before-you-buy">
    <div class="wrap">
      <div class="im-grid three">
        <div class="im-card"><h3>{e(c["why_h"])}</h3><p class="bs-p">{e(c["why"])}</p></div>
        <div class="im-card"><h3>{e(c["fin_h"])}</h3><p class="bs-p">{e(c["fin"])}</p></div>
        <div class="im-card"><h3>{e(c["size_h"])}</h3><p class="bs-p">{e(c["size"])}</p></div>
      </div>
    </div>
  </section>
  <section class="block" id="braces">
    <div class="wrap">
      <p class="kicker">{c["k"]}</p>
      <h2>{e(c["h2"])}</h2>
      <div class="br-fit"><div><h3>{e(c["fit_h"])}</h3><p>{e(c["fit"])}</p></div>
        <div class="br-fit-pics">{fit_pics}</div></div>
      <div class="br-grid">{cards}</div>
      <p class="guide-note">{e(c["note"])}</p>
    </div>
  </section>"""
        ld = {"@context": "https://schema.org", "@type": "MedicalWebPage", "name": c["title"], "url": bg.BASE + c["path"],
              "inLanguage": lang, "author": {"@type": "Physician", "name": "Raymond Y. Kim, MD", "url": bg.BASE + "/"}}
        doc = bg.page(lang, c["title"], c["desc"], c["path"], alt, body, header, footer, plaus)
        doc = doc.replace("</head>", '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>\n</head>", 1)
        out = os.path.join(bg.ROOT, c["path"].lstrip("/"))
        if out.endswith("/"):
            out += "index.html"
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, "w", encoding="utf-8").write(doc)
        written.append(c["path"])
    return written
