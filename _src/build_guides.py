#!/usr/bin/env python3
"""Build the patient guide pages (English + Spanish) from the text files in _src/.

Run from anywhere:  python3 _src/build_guides.py
Folders starting with "_" are not published by GitHub Pages, so this source stays private to the build.

Source file format (_src/<lang>/<section>/<slug>.txt):
    title: Carpal Tunnel Syndrome
    summary: One-sentence card text.
    group: Nerve                      (conditions: hub group; recovery: "surgery" or "selfcare")
    related: c:cubital-tunnel, r:carpal-tunnel-release
    ---
    ## Heading
    Paragraph text.
    - bullet
    ### Subheading
"""
import html
import json, os, re, glob, datetime, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figures

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "_src")
BASE = "https://raymondkimmd.com"

T = {
    "en": {
        "lang": "en", "other": "es", "switch": "Español", "switch_label": "Leer en español",
        "res": "Patient Resources", "cond_hub": "Common Hand &amp; Wrist Conditions",
        "rec_hub": "After Surgery &amp; Self-Care", "surgery": "After Surgery", "selfcare": "Self-Care Handouts",
        "related": "Related", "questions": "Questions?",
        "q_text": "Call the office at <a href=\"tel:+17182081440\" class=\"plausible-event-name=Call\">(718) 208-1440</a>. For a medical emergency, call 911.",
        "top_c": "<strong>General information only.</strong> Every patient is different. Your diagnosis and treatment plan depend on your own exam, history, and imaging, so not everything here may apply to you. If you have any questions or concerns, please call the office at <a href=\"tel:+17182081440\" class=\"plausible-event-name=Call\">(718) 208-1440</a>.",
        "top_r": "<strong>General guidelines only.</strong> Every surgery and recovery is different. Always follow the specific instructions Dr. Kim and your care team gave you, which may differ from what is written here. If you have any questions or concerns, please call the office at <a href=\"tel:+17182081440\" class=\"plausible-event-name=Call\">(718) 208-1440</a>.",
        "disclaimer": "This guide is general information to help you understand your condition or recovery. It does not replace the specific instructions Dr. Kim and your care team give you.",
        "cond_intro": "Plain-language guides to the hand, wrist, and upper extremity conditions Dr. Kim treats most often: what they are, common symptoms, and treatment options.",
        "rec_intro": "What to expect after surgery and how to care for yourself at home. Always follow the specific instructions you received from Dr. Kim and your care team.",
        "read": "Read guide", "eyebrow": "Patient Resources", "cond_eyebrow": "Condition Guide",
        "groups": {"Fractures": "Fractures", "Sports Injuries & Ligaments": "Sports Injuries &amp; Ligaments",
                   "Nerve Compression": "Nerve Compression", "Arthritis": "Arthritis", "Tendons & Cysts": "Tendons &amp; Cysts"},
        "back_cond": "All condition guides", "back_rec": "All recovery guides",
        "ex_hub": "Home Exercises", "ex_eyebrow": "Home Exercise", "back_ex": "All home exercises",
        "ex_intro": "Simple exercises you can do at home to keep your hand and wrist moving. Only do them if Dr. Kim has instructed you to.",
        "top_e": "<strong>Only do these exercises if Dr. Kim has instructed you to.</strong> This is a general guideline, and Dr. Kim may change it for your specific injury or surgery. Some injuries and repairs need certain motions avoided for a period of time. If you have pain, numbness, or any questions or concerns, please call the office at <a href=\"tel:+17182081440\" class=\"plausible-event-name=Call\">(718) 208-1440</a>.",
        "print": "Printable handout (PDF)",
        "fx_h": "New fracture?", "fx_p": "See how to get a fracture seen quickly, what to bring, and when to go to the ER.", "fx_a": "Fracture care",
    },
    "es": {
        "lang": "es", "other": "en", "switch": "English", "switch_label": "Read in English",
        "res": "Recursos para pacientes", "cond_hub": "Afecciones comunes de la mano y la muñeca",
        "rec_hub": "Después de la cirugía y cuidado en casa", "surgery": "Después de la cirugía", "selfcare": "Guías de cuidado en casa",
        "related": "Relacionado", "questions": "¿Preguntas?",
        "q_text": "Llame a la oficina al <a href=\"tel:+17182081440\" class=\"plausible-event-name=Call\">(718) 208-1440</a>. En caso de emergencia médica, llame al 911.",
        "top_c": "<strong>Solo información general.</strong> Cada paciente es diferente. Su diagnóstico y su plan de tratamiento dependen de su propio examen, historial e imágenes, por lo que no todo lo que aparece aquí puede aplicarse a usted. Si tiene preguntas o inquietudes, llame a la oficina al <a href=\"tel:+17182081440\" class=\"plausible-event-name=Call\">(718) 208-1440</a>.",
        "top_r": "<strong>Solo pautas generales.</strong> Cada cirugía y cada recuperación son diferentes. Siga siempre las instrucciones específicas que le dieron el Dr. Kim y su equipo médico, que pueden ser distintas de lo que aparece aquí. Si tiene preguntas o inquietudes, llame a la oficina al <a href=\"tel:+17182081440\" class=\"plausible-event-name=Call\">(718) 208-1440</a>.",
        "disclaimer": "Esta guía ofrece información general para ayudarle a entender su afección o su recuperación. No reemplaza las instrucciones específicas que le den el Dr. Kim y su equipo médico.",
        "cond_intro": "Guías en lenguaje sencillo sobre las afecciones de la mano, la muñeca y la extremidad superior que el Dr. Kim trata con más frecuencia: qué son, síntomas comunes y opciones de tratamiento.",
        "rec_intro": "Qué esperar después de la cirugía y cómo cuidarse en casa. Siga siempre las instrucciones específicas que recibió del Dr. Kim y de su equipo médico.",
        "read": "Leer guía", "eyebrow": "Recursos para pacientes", "cond_eyebrow": "Guía de afecciones",
        "groups": {"Fractures": "Fracturas", "Sports Injuries & Ligaments": "Lesiones deportivas y de ligamentos",
                   "Nerve Compression": "Compresión de nervios", "Arthritis": "Artritis", "Tendons & Cysts": "Tendones y quistes"},
        "back_cond": "Todas las guías de afecciones", "back_rec": "Todas las guías de recuperación",
        "ex_hub": "Ejercicios en casa", "ex_eyebrow": "Ejercicio en casa", "back_ex": "Todos los ejercicios en casa",
        "ex_intro": "Ejercicios sencillos que puede hacer en casa para mantener la movilidad de la mano y la muñeca. Hágalos solo si el Dr. Kim se lo ha indicado.",
        "top_e": "<strong>Haga estos ejercicios solo si el Dr. Kim se lo ha indicado.</strong> Esta es una pauta general, y el Dr. Kim puede cambiarla según su lesión o cirugía específica. Algunas lesiones y reparaciones requieren evitar ciertos movimientos durante un tiempo. Si tiene dolor, adormecimiento, o cualquier pregunta o inquietud, llame a la oficina al <a href=\"tel:+17182081440\" class=\"plausible-event-name=Call\">(718) 208-1440</a>.",
        "print": "Hoja para imprimir (PDF, en inglés)",
        "fx_h": "¿Fractura nueva?", "fx_p": "Cómo conseguir una cita rápida para una fractura, qué traer y cuándo ir a emergencias.", "fx_a": "Atención de fracturas",
    },
}
PHOTOS = {
    "tendon-glides": [
        ("tendon-glide-1-straight.jpg", {"en": ("Straight", "Point your fingers straight up, held together."),
                                         "es": ("Recto", "Estire los dedos hacia arriba, juntos.")}),
        ("tendon-glide-2-hook.jpg", {"en": ("Hook", "Keep the big knuckles straight and curl the middle and end joints down, like a hook."),
                                     "es": ("Gancho", "Mantenga rectos los nudillos grandes y doble las articulaciones media y de la punta, como un gancho.")}),
        ("tendon-glide-3-shelf.jpg", {"en": ("Shelf", "Bend only at the big knuckles, keeping the fingers straight, like a tabletop."),
                                      "es": ("Mesa", "Doble solo los nudillos grandes, con los dedos rectos, como una mesa.")}),
        ("tendon-glide-4-straight-fist.jpg", {"en": ("Straight fist", "Bend the big knuckles and middle joints so the fingertips touch the base of the palm. Keep the end joints straight."),
                                              "es": ("Puño recto", "Doble los nudillos grandes y las articulaciones medias para que las puntas toquen la base de la palma. Mantenga rectas las articulaciones de la punta.")}),
        ("tendon-glide-5-full-fist.jpg", {"en": ("Full fist", "Curl all the joints into a full, comfortable fist."),
                                          "es": ("Puño completo", "Doble todas las articulaciones y cierre la mano en un puño completo y cómodo.")}),
    ],
}


XRAYS = {
    "distal-radius": {
        "en": ("Before and after surgery", "Before", "Injury X-rays", "After", "Volar plate and screws",
               "Front view", "Side view",
               ["X-ray of a broken wrist, front view", "X-ray of a broken wrist, side view showing the bone tilted backward",
                "Wrist X-ray after surgery with a plate and screws, front view", "Wrist X-ray after surgery with a plate and screws, side view"],
               "One of Dr. Kim&rsquo;s patients. De-identified images shown with the patient&rsquo;s permission. Individual results vary."),
        "es": ("Antes y después de la cirugía", "Antes", "Radiografías de la lesión", "Después", "Placa palmar y tornillos",
               "Vista de frente", "Vista lateral",
               ["Radiografía de una muñeca fracturada, vista de frente", "Radiografía de una muñeca fracturada, vista lateral con el hueso inclinado hacia atrás",
                "Radiografía de la muñeca después de la cirugía con placa y tornillos, vista de frente", "Radiografía de la muñeca después de la cirugía con placa y tornillos, vista lateral"],
               "Un paciente del Dr. Kim. Imágenes sin datos de identificación, mostradas con el permiso del paciente. Los resultados pueden variar."),
        "files": ["case-dr-pre-pa.jpg", "case-dr-pre-lat.jpg", "case-dr-post-pa.jpg", "case-dr-post-lat.jpg"],
    },
}


def xray(name, lang):
    c = XRAYS[name]
    title, b, bs, a, as_, front, side, alts, note = c[lang]
    f = c["files"]
    def fig(i, cap):
        return (f'<figure><img src="/images/{f[i]}" alt="{alts[i]}" loading="lazy" width="400" height="500">'
                f'<figcaption>{cap}</figcaption></figure>')
    return (f'<div class="guide-xray"><p class="gx-title">{title}</p><div class="gx-grid">'
            f'<div class="gx-col"><h4>{b} <span>{bs}</span></h4><div class="gx-pair">{fig(0, front)}{fig(1, side)}</div></div>'
            f'<div class="gx-col"><h4>{a} <span>{as_}</span></h4><div class="gx-pair">{fig(2, front)}{fig(3, side)}</div></div>'
            f'</div><p class="gx-note">{note}</p></div>')


def photos(name, lang):
    cards = []
    for i, (f, txt) in enumerate(PHOTOS[name]):
        t, d = txt[lang]
        cards.append(f'<figure class="ex-step"><img src="/images/exercises/{f}" alt="{html.escape(t)}" loading="lazy" width="360" height="440">'
                     f'<figcaption><b>{i + 1}. {t}</b>{html.escape(d)}</figcaption></figure>')
    return f'<div class="ex-steps">{"".join(cards)}</div>'


GROUP_ORDER = ["Fractures", "Sports Injuries & Ligaments", "Nerve Compression", "Arthritis", "Tendons & Cysts"]


def shell():
    """Header and footer taken from patients.html, with links made site-absolute."""
    s = open(os.path.join(ROOT, "patients.html")).read()
    head_end = s.index("<main")
    foot_start = s.index("</main>")
    header = s[s.index("<body"):head_end]
    footer = s[foot_start + len("</main>"):s.index("</body>")]
    def absol(x):
        x = re.sub(r'(href|src)="(?!https?:|tel:|mailto:|#|/)([^"]+)"', r'\1="/\2"', x)
        return x
    header = absol(header).replace(' aria-current="page"', "")
    header = header.replace('<a class="dd-top" href="/patients.html">', '<a class="dd-top" href="/patients.html" aria-current="page">')
    head = s[:s.index("<body")]
    plaus = head[head.index("<!-- Privacy-friendly analytics"):head.index("</head>")]
    return header, absol(footer), plaus


def parse(path):
    raw = open(path, encoding="utf-8").read()
    meta_txt, body = raw.split("\n---\n", 1)
    meta = {}
    for line in meta_txt.strip().splitlines():
        k, v = line.split(":", 1)
        meta[k.strip()] = v.strip()
    return meta, body


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    return t


def render_body(body, lang="en"):
    out, in_list = [], False
    for line in body.strip().splitlines():
        line = line.rstrip()
        if line.startswith("- "):
            if not in_list:
                out.append("<ul>"); in_list = True
            out.append(f"<li>{inline(line[2:])}</li>"); continue
        if in_list:
            out.append("</ul>"); in_list = False
        if not line:
            continue
        m = re.fullmatch(r"\[\[fig:([a-z-]+)\]\]", line.strip())
        if m:
            out.append(figures.render(m.group(1), lang)); continue
        m = re.fullmatch(r"\[\[xray:([a-z-]+)\]\]", line.strip())
        if m:
            out.append(xray(m.group(1), lang)); continue
        m = re.fullmatch(r"\[\[photos:([a-z-]+)\]\]", line.strip())
        if m:
            out.append(photos(m.group(1), lang)); continue
        m = re.fullmatch(r"\[\[pdf:([a-z0-9-]+\.pdf)\]\]", line.strip())
        if m:
            out.append(f'<p class="ex-print"><a class="textlink" href="/images/exercises/{m.group(1)}" target="_blank" rel="noopener">{T[lang]["print"]} &rarr;</a></p>'); continue
        if line.startswith("### "):
            out.append(f"<h3>{inline(line[4:])}</h3>")
        elif line.startswith("## "):
            out.append(f"<h2>{inline(line[3:])}</h2>")
        else:
            out.append(f"<p>{inline(line)}</p>")
    if in_list:
        out.append("</ul>")
    return "\n".join(out)


def url(section, slug, lang):
    p = f"/patient-resources/{section}/" + (f"{slug}/" if slug else "")
    return p + ("index-es.html" if lang == "es" else "")


# Search-result title suffix for condition and fracture pages (Dr. Kim prefers "hand, wrist, and upper extremity surgeon")
SEO_SUFFIX = {"en": "NYC Hand, Wrist, and Upper Extremity Surgeon, Raymond Y. Kim, MD",
              "es": "Cirujano de mano, muñeca y extremidad superior en Nueva York, Raymond Y. Kim, MD"}
SEO_DESC = {"en": " Diagnosis and treatment with hand, wrist, and upper extremity surgeon Dr. Raymond Y. Kim, Northwell Health, in Manhattan and Brooklyn.",
            "es": " Diagnóstico y tratamiento con el Dr. Raymond Y. Kim, cirujano de mano, muñeca y extremidad superior de Northwell Health, en Manhattan y Brooklyn."}


def page(lang, title, desc, canon_path, alt_path, body_html, header, footer, plaus, seo=False, ld=None):
    L = T[lang]
    suffix = SEO_SUFFIX[lang]
    if "NYC" in title or "Nueva York" in title:  # don't repeat the city
        suffix = suffix.replace("NYC ", "").replace(" en Nueva York", "")
    head_title = f"{html.escape(title)} | {html.escape(suffix)}" if seo else f"{html.escape(title)} | Raymond Y. Kim, MD"
    ld_tag = ('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>\n") if ld else ""
    alt_lang = L["other"]
    en_path = canon_path if lang == "en" else alt_path
    es_path = canon_path if lang == "es" else alt_path
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{head_title}</title>
<meta name="description" content="{html.escape(desc, quote=True)}">
<link rel="canonical" href="{BASE}{canon_path}">
<link rel="alternate" hreflang="en" href="{BASE}{en_path}">
<link rel="alternate" hreflang="es" href="{BASE}{es_path}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Raymond Y. Kim, MD, MS">
<meta property="og:title" content="{html.escape(title, quote=True)}">
<meta property="og:description" content="{html.escape(desc, quote=True)}">
<meta property="og:url" content="{BASE}{canon_path}">
<meta property="og:image" content="{BASE}/images/headshot.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/site.css">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="#0e2a20">
{plaus}{ld_tag}</head>
{header}<main id="main">
{body_html}
</main>
{footer}</body>
</html>
"""


def lang_switch(lang, alt_path):
    L = T[lang]
    return f'<a class="lang-switch" href="{alt_path}" hreflang="{L["other"]}" lang="{L["other"]}" aria-label="{L["switch_label"]}">{L["switch"]}</a>'


def load(lang, section):
    items = {}
    for f in sorted(glob.glob(os.path.join(SRC, lang, section, "*.txt"))):
        slug = os.path.splitext(os.path.basename(f))[0]
        items[slug] = parse(f)
    return items


def build():
    header, footer, plaus = shell()
    data = {lang: {sec: load(lang, sec) for sec in ("conditions", "recovery", "exercises")} for lang in T}
    written = []
    for lang, L in T.items():
        other = L["other"]
        for sec in ("conditions", "recovery", "exercises"):
            items = data[lang][sec]
            # guide pages
            for slug, (meta, body) in items.items():
                canon = url(sec, slug, lang)
                alt = url(sec, slug, other)
                rel_links = []
                for r in [x.strip() for x in meta.get("related", "").split(",") if x.strip()]:
                    kind, rslug = r.split(":")
                    rsec = {"c": "conditions", "r": "recovery", "e": "exercises"}[kind]
                    if rslug in data[lang][rsec]:
                        rel_links.append(f'<li><a href="{url(rsec, rslug, lang)}">{inline(data[lang][rsec][rslug][0]["title"])}</a></li>')
                hub_label = {"conditions": L["back_cond"], "recovery": L["back_rec"], "exercises": L["back_ex"]}[sec]
                if sec == "exercises":
                    eyebrow = L["ex_eyebrow"]
                else:
                    eyebrow = L["cond_eyebrow"] if sec == "conditions" else (L["surgery"] if meta.get("group") == "surgery" else L["selfcare"])
                fx_box = ""
                if meta.get("group") == "Fractures" or slug in ("distal-radius-orif", "hand-fracture-fixation", "scaphoid-fixation", "cast-splint-care"):
                    fx_path = "/fracture-care/" + ("index-es.html" if lang == "es" else "")
                    fx_box = f'<div class="side-box fx-side"><h4>{L["fx_h"]}</h4><p>{L["fx_p"]}</p><a class="textlink" href="{fx_path}">{L["fx_a"]} &rarr;</a></div>\n        '
                body_html = f"""  <section class="page-hero guide-hero">
    <div class="wrap">
      <div class="guide-top"><p class="eyebrow">{eyebrow}</p>{lang_switch(lang, alt)}</div>
      <h1>{inline(meta["title"])}</h1>
      <p>{inline(meta["summary"])}</p>
    </div>
  </section>
  <section class="block guide">
    <div class="wrap guide-wrap">
      <article class="guide-body">
        <div class="guide-alert" role="note"><p>{ {"conditions": L["top_c"], "recovery": L["top_r"], "exercises": L["top_e"]}[sec] }</p></div>
{render_body(body, lang)}
        <p class="guide-note">{L["disclaimer"]}</p>
      </article>
      <aside class="guide-side">
        {"<div class='side-box'><h4>" + L["related"] + "</h4><ul>" + "".join(rel_links) + "</ul></div>" if rel_links else ""}
        {fx_box}<div class="side-box"><h4>{L["questions"]}</h4><p>{L["q_text"]}</p></div>
        <a class="textlink" href="{url(sec, "", lang)}">&larr; {hub_label}</a>
      </aside>
    </div>
  </section>"""
                out = os.path.join(ROOT, canon.lstrip("/"))
                if out.endswith("/"):
                    out += "index.html"
                os.makedirs(os.path.dirname(out), exist_ok=True)
                if sec == "conditions":
                    ld = {"@context": "https://schema.org", "@type": "MedicalWebPage", "name": meta["title"], "url": BASE + canon, "inLanguage": lang,
                          "about": {"@type": "MedicalCondition", "name": meta["title"]},
                          "author": {"@type": "Physician", "name": "Raymond Y. Kim, MD", "url": BASE + "/"}}
                    doc = page(lang, meta["title"], meta["summary"] + SEO_DESC[lang], canon, alt, body_html, header, footer, plaus, seo=True, ld=ld)
                else:
                    doc = page(lang, meta["title"], meta["summary"], canon, alt, body_html, header, footer, plaus)
                open(out, "w", encoding="utf-8").write(doc)
                written.append(canon)
            # hub page
            canon, alt = url(sec, "", lang), url(sec, "", other)
            def card(slug, meta):
                return f'<a class="res" href="{url(sec, slug, lang)}"><h3>{inline(meta["title"])}</h3><p>{inline(meta["summary"])}</p><span class="more">{L["read"]} &rarr;</span></a>'
            blocks = []
            if sec == "conditions":
                title, intro = L["cond_hub"], L["cond_intro"]
                for g in GROUP_ORDER:
                    cards = [card(s, m) for s, (m, _) in items.items() if m.get("group") == g]
                    if cards:
                        blocks.append(f'<h2 class="hub-group">{L["groups"][g]}</h2>\n<div class="res-grid">{"".join(cards)}</div>')
            elif sec == "exercises":
                title, intro = L["ex_hub"], L["ex_intro"]
                blocks.append(f'<div class="res-grid">{"".join(card(s_, m) for s_, (m, _) in items.items())}</div>')
            else:
                title, intro = L["rec_hub"], L["rec_intro"]
                for g, label in (("surgery", L["surgery"]), ("selfcare", L["selfcare"])):
                    cards = [card(s, m) for s, (m, _) in items.items() if m.get("group") == g]
                    if cards:
                        blocks.append(f'<h2 class="hub-group">{label}</h2>\n<div class="res-grid">{"".join(cards)}</div>')
            body_html = f"""  <section class="page-hero guide-hero">
    <div class="wrap">
      <div class="guide-top"><p class="eyebrow">{L["eyebrow"]}</p>{lang_switch(lang, alt)}</div>
      <h1>{title}</h1>
      <p>{intro}</p>
    </div>
  </section>
  <section class="block hub">
    <div class="wrap">
{chr(10).join(blocks)}
      <p class="guide-note">{L["disclaimer"]}</p>
    </div>
  </section>"""
            out = os.path.join(ROOT, canon.lstrip("/"))
            if out.endswith("/"):
                out += "index.html"
            os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, "w", encoding="utf-8").write(page(lang, html.unescape(title), intro, canon, alt, body_html, header, footer, plaus))
            written.append(canon)
    import build_fracture_care
    written += build_fracture_care.build(header, footer, plaus)
    import build_imaging
    written += build_imaging.build(header, footer, plaus)
    import build_before_surgery
    written += build_before_surgery.build(header, footer, plaus)
    import build_first_visit
    written += build_first_visit.build(header, footer, plaus)
    import build_braces
    written += build_braces.build(header, footer, plaus)
    # sitemap
    today = datetime.date.today().isoformat()
    core = ["/", "/about.html", "/conditions.html", "/patients.html", "/contact.html"]
    urls = "".join(f"  <url><loc>{BASE}{p}</loc><lastmod>{today}</lastmod></url>\n" for p in core + sorted(written))
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
    print(f"built {len(written)} pages")


if __name__ == "__main__":
    build()
