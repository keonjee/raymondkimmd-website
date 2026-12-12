#!/usr/bin/env python3
"""Imaging page (English + Spanish): /patient-resources/imaging/ and /patient-resources/imaging/index-es.html.

Lists Dr. Kim's preferred imaging centers (Lenox Hill Radiology and Northwell Health Imaging)
near his two offices. Called from build_guides.build(), which passes the shared header/footer
and adds the URLs to the sitemap.

Sources (checked 2026-12-10):
  https://www.radnet.com/lenox-hill-radiology/locations
  https://www.northwell.edu/imaging/plan-your-visit
  https://www.northwell.edu/imaging/locations?type=imaging (no Northwell imaging center in Brooklyn)
Services per center re-checked 2026-12-10 on each RadNet location panel and on
  northwell.edu/imaging/locations/hudson-yards (MRI only) and /lenox-health-greenwich-village.
Modality and step icons are original SVG drawings made for this site.
"""
import html, json, os

LHR_URL = "https://www.radnet.com/lenox-hill-radiology/locations"
LHR_BOOK = "https://www.radnet.com/lenox-hill-radiology/for-patients/request-appointment"
NW_URL = "https://www.northwell.edu/imaging/plan-your-visit"
NW_LOC = "https://www.northwell.edu/imaging/locations"


def _svg(inner, vb="0 0 40 40"):
    return (f'<svg viewBox="{vb}" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true">{inner}</svg>')


MOD_ICON = {
    "xr": _svg('<rect x="6" y="5" width="28" height="30" rx="3"/><path d="M15 11c-2 0-2 3 0 3v12c-2 0-2 3 0 3"/><path d="M25 11c2 0 2 3 0 3v12c2 0 2 3 0 3"/><path d="M15 14h10M15 26h10"/>'),
    "mri": _svg('<path d="M7 26a13 13 0 1 1 26 0"/><circle cx="20" cy="22" r="6"/><path d="M3 30h34"/><path d="M12 30v4M28 30v4"/>'),
    "ct": _svg('<circle cx="20" cy="18" r="12"/><circle cx="20" cy="18" r="5"/><path d="M4 32h32"/><path d="M14 30v-2M26 30v-2"/>'),
    "us": _svg('<path d="M15 6h10l2 12H13z"/><path d="M18 18v6h4v-6"/><path d="M12 28q8 6 16 0"/><path d="M9 33q11 7 22 0"/>'),
}
MOD_ORDER = ["xr", "mri", "ct", "us"]
SVC_SET = {"full": {"xr", "mri", "ct", "us"}, "mri": {"mri"}, "xray_us": {"xr", "us"}}
STEP_ICON = [
    _svg('<path d="M11 5h14l6 6v24H11z"/><path d="M25 5v6h6"/><path d="M15 19h12M15 24h12M15 29h7"/>'),
    _svg('<path d="M12 6l5 1 2 7-3 2c1.5 3.5 4 6 7.5 7.5l2-3 7 2 1 5c0 2-2 4-4 4C17 31 9 23 8 10c0-2 2-4 4-4z"/>'),
    _svg('<rect x="5" y="10" width="30" height="20" rx="3"/><circle cx="14" cy="19" r="3"/><path d="M9 26c1-3 9-3 10 0"/><path d="M23 17h8M23 22h6"/>'),
    _svg('<rect x="6" y="8" width="28" height="26" rx="3"/><path d="M6 15h28M13 5v6M27 5v6"/><path d="M14 24l4 4 8-8"/>'),
]


def embed(q):
    return "https://www.google.com/maps?q=" + q.replace(" ", "+") + "&amp;z=15&amp;output=embed"


def maps(q):
    return "https://www.google.com/maps/search/?api=1&amp;query=" + q.replace(" ", "+")


# (network, name, address lines, phone, services key, note key, maps query)
MANHATTAN = [
    ("lhr", "Columbus Circle Imaging", ["5 Columbus Circle (1790 Broadway)", "Lower Level and 9th Floor", "New York, NY 10019"],
     "(212) 772-3111", "full", "same_bldg", "5 Columbus Circle New York NY 10019"),
    ("lhr", "East 77th Street", ["61 East 77th Street", "(between Madison and Park)", "New York, NY 10075"],
     "(212) 772-3111", "full", "near_lhh", "61 E 77th St New York NY 10075"),
    ("nw", "Northwell Health Imaging at Greenwich Village Hospital", ["200 West 13th Street, 5th Floor", "New York, NY 10011"],
     "(646) 665-6700", "full", None, "200 W 13th St New York NY 10011"),
    ("nw", "Hudson Yards Imaging", ["525 West 36th Street, 7th Floor", "New York, NY 10018"],
     "(516) 472-5602", "mri", None, "525 W 36th St New York NY 10018"),
]
BROOKLYN = [
    ("lhr", "Downtown Brooklyn", ["447 Atlantic Avenue", "Brooklyn, NY 11217"],
     "(718) 282-7000", "xray_us", "near_bk", "447 Atlantic Ave Brooklyn NY 11217"),
    ("lhr", "Bond Street", ["9 Bond Street", "Brooklyn, NY 11201"],
     "(718) 282-7000", "full", None, "9 Bond St Brooklyn NY 11201"),
    ("lhr", "Cobble Hill", ["205 Smith Street", "Brooklyn, NY 11201"],
     "(718) 282-7000", "full", None, "205 Smith St Brooklyn NY 11201"),
]

C = {
    "en": {
        "path": "/patient-resources/imaging/",
        "title": "X-Ray, MRI and Imaging Locations",
        "desc": "Where to get X-rays, MRI, CT, and ultrasound ordered by hand surgeon Dr. Raymond Y. Kim: Lenox Hill Radiology and Northwell Health Imaging near Columbus Circle and Downtown Brooklyn, with phone numbers.",
        "eyebrow": "Patient Resources",
        "h1": "X-Ray, MRI &amp;<br>Imaging Locations",
        "lede": "If Dr. Kim orders an X-ray, MRI, CT scan, or ultrasound, he recommends Lenox Hill Radiology or Northwell Health Imaging. Here are the centers closest to his Manhattan and Brooklyn offices.",
        "office_h": "X-rays in Dr. Kim's offices", "office_x": "Both of Dr. Kim's offices, at Columbus Circle and in Downtown Brooklyn, have X-ray on site, so X-rays can be taken or repeated right at your visit. The centers below are for MRI, CT, ultrasound, and any imaging Dr. Kim orders outside your visit.",
        "how_k": "Getting your scan",
        "how_h": "How to get your imaging done",
        "steps": [
            ("Get your order", "You will receive an imaging order (prescription) from Dr. Kim at your visit or through the office."),
            ("Call to schedule", "Call the imaging center below. Many locations take walk-ins for plain X-rays; MRI, CT, and ultrasound need an appointment."),
            ("Bring the essentials", "Bring your order, your insurance card, and a photo ID. Some MRI and CT scans need insurance approval first, which can take a few days."),
            ("Follow up with Dr. Kim", "Schedule your follow-up visit so Dr. Kim can review the images with you. If you have a CD of outside imaging, bring it."),
        ],
        "mn_k": "Manhattan",
        "mn_h": "Near Columbus Circle",
        "bk_k": "Brooklyn",
        "bk_h": "Near Downtown Brooklyn",
        "bk_intro": "Northwell Health Imaging does not currently have a center in Brooklyn, so Dr. Kim recommends these Lenox Hill Radiology locations.",
        "net": {"lhr": "Lenox Hill Radiology", "nw": "Northwell Health Imaging"},
        "mods": {"xr": "X-ray", "mri": "MRI", "ct": "CT", "us": "Ultrasound"}, "yes": "available", "no": "not available", "map": "Map",
        "legend": "Available", "legend_no": "Not offered at this location",
        "walkin": "Walk-in X-ray",
        "notes": {"same_bldg": "Same building as Dr. Kim's Columbus Circle office", "near_lhh": "Near Lenox Hill Hospital",
                  "near_bk": "A short walk from Dr. Kim's Brooklyn office"},
        "call": "Call", "dir": "Directions",
        "sched_h": "Scheduling numbers",
        "sched": [
            ("Lenox Hill Radiology, Manhattan", "(212) 772-3111"),
            ("Lenox Hill Radiology, Brooklyn", "(718) 282-7000"),
            ("Northwell Health Imaging, Manhattan", "(833) 752-3456"),
        ],
        "links_h": "More locations and hours",
        "links": [
            (LHR_URL, "All Lenox Hill Radiology locations and X-ray walk-in hours"),
            (LHR_BOOK, "Request a Lenox Hill Radiology appointment online"),
            (NW_URL, "Northwell Health Imaging: plan your visit"),
            (NW_LOC, "All Northwell Health Imaging locations"),
        ],
        "note": "Hours, services, and insurance plans can change, so call the center before you go. Lenox Hill Radiology is a separate radiology practice from Lenox Hill Hospital and schedules and bills on its own. You are free to have imaging done at any center your insurance covers.",
        "office": "Questions about your order? Call Dr. Kim's office at (718) 208-1440.",
    },
    "es": {
        "path": "/patient-resources/imaging/index-es.html",
        "title": "Dónde hacerse radiografías, resonancias y otras imágenes",
        "desc": "Dónde hacerse radiografías, resonancias magnéticas, tomografías y ecografías que ordena el cirujano de mano Dr. Raymond Y. Kim: Lenox Hill Radiology y Northwell Health Imaging cerca de Columbus Circle y el centro de Brooklyn, con números de teléfono.",
        "eyebrow": "Recursos para pacientes",
        "h1": "Radiografías, resonancias<br>e imágenes",
        "lede": "Si el Dr. Kim le ordena una radiografía, una resonancia magnética, una tomografía o una ecografía, le recomienda Lenox Hill Radiology o Northwell Health Imaging. Estos son los centros más cercanos a sus oficinas de Manhattan y Brooklyn.",
        "office_h": "Radiografías en las oficinas del Dr. Kim", "office_x": "Las dos oficinas del Dr. Kim, en Columbus Circle y en Downtown Brooklyn, tienen rayos X, así que las radiografías se pueden tomar o repetir en su misma visita. Los centros de abajo son para resonancia, tomografía, ecografía y cualquier estudio que el Dr. Kim ordene fuera de su visita.",
        "how_k": "Su estudio",
        "how_h": "Cómo hacerse sus estudios de imagen",
        "steps": [
            ("Reciba su orden", "El Dr. Kim le dará una orden (receta) para el estudio en su cita o a través de la oficina."),
            ("Llame para programar", "Llame al centro de imágenes de la lista. Muchos centros aceptan radiografías simples sin cita; la resonancia, la tomografía y la ecografía necesitan cita."),
            ("Traiga lo necesario", "Traiga su orden, su tarjeta del seguro y una identificación con foto. Algunas resonancias y tomografías necesitan aprobación del seguro primero, lo que puede tardar unos días."),
            ("Vuelva con el Dr. Kim", "Programe su cita de seguimiento para que el Dr. Kim revise las imágenes con usted. Si tiene un disco con estudios de otro lugar, tráigalo."),
        ],
        "mn_k": "Manhattan",
        "mn_h": "Cerca de Columbus Circle",
        "bk_k": "Brooklyn",
        "bk_h": "Cerca del centro de Brooklyn",
        "bk_intro": "Northwell Health Imaging no tiene por ahora un centro en Brooklyn, por eso el Dr. Kim recomienda estos centros de Lenox Hill Radiology.",
        "net": {"lhr": "Lenox Hill Radiology", "nw": "Northwell Health Imaging"},
        "mods": {"xr": "Radiografía", "mri": "Resonancia", "ct": "Tomografía", "us": "Ecografía"}, "yes": "disponible", "no": "no disponible", "map": "Mapa",
        "legend": "Disponible", "legend_no": "No se ofrece en este centro",
        "walkin": "Radiografías sin cita",
        "notes": {"same_bldg": "En el mismo edificio que la oficina del Dr. Kim en Columbus Circle", "near_lhh": "Cerca de Lenox Hill Hospital",
                  "near_bk": "A poca distancia a pie de la oficina del Dr. Kim en Brooklyn"},
        "call": "Llamar", "dir": "Cómo llegar",
        "sched_h": "Números para programar",
        "sched": [
            ("Lenox Hill Radiology, Manhattan", "(212) 772-3111"),
            ("Lenox Hill Radiology, Brooklyn", "(718) 282-7000"),
            ("Northwell Health Imaging, Manhattan", "(833) 752-3456"),
        ],
        "links_h": "Más centros y horarios (en inglés)",
        "links": [
            (LHR_URL, "Todos los centros de Lenox Hill Radiology y horarios de radiografías sin cita"),
            (LHR_BOOK, "Pedir una cita en Lenox Hill Radiology por internet"),
            (NW_URL, "Northwell Health Imaging: planifique su visita"),
            (NW_LOC, "Todos los centros de Northwell Health Imaging"),
        ],
        "note": "Los horarios, los servicios y los seguros aceptados pueden cambiar, así que llame al centro antes de ir. Lenox Hill Radiology es una práctica de radiología distinta de Lenox Hill Hospital y programa y factura por separado. Usted puede hacerse los estudios en cualquier centro que cubra su seguro.",
        "office": "¿Preguntas sobre su orden? Llame a la oficina del Dr. Kim al (718) 208-1440.",
    },
}


def tel(p):
    return "tel:+1" + "".join(ch for ch in p if ch.isdigit())


def card(c, row):
    net, name, addr, phone, svc, note, q = row
    have = SVC_SET[svc]
    mods = "".join(
        f'<li class="{"on" if m in have else "off"}" aria-label="{c["mods"][m]}: {c["yes"] if m in have else c["no"]}">'
        f'<span class="im-mod-i">{MOD_ICON[m]}</span><span class="im-mod-l">{c["mods"][m]}</span></li>' for m in MOD_ORDER)
    walk = f'<p class="im-walk">{c["walkin"]}</p>' if net == "lhr" and "xr" in have else ""
    nt = f'<p class="im-note">{html.escape(c["notes"][note])}</p>' if note else ""
    return (f'<div class="im-card {net}"><div class="loc-map"><iframe src="{embed(q)}" title="{c["map"]}: {html.escape(name)}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>'
            f'<span class="im-net">{c["net"][net]}</span><h3>{html.escape(name)}</h3>{nt}'
            f'<address>{"<br>".join(html.escape(a) for a in addr)}</address>'
            f'<ul class="im-mods">{mods}</ul>{walk}'
            f'<div class="im-act"><a class="im-call plausible-event-name=Imaging+Call" href="{tel(phone)}">{c["call"]} {phone}</a>'
            f'<a class="im-dir" href="{maps(q)}" target="_blank" rel="noopener">{c["dir"]} &#8599;</a></div></div>')


def build(header, footer, plaus):
    import ko_imaging
    C["ko"] = ko_imaging.KO  # Korean text lives in _src/ko_imaging.py
    import build_guides as bg
    written = []
    for lang, c in C.items():
        other = "es" if lang == "en" else "en"  # any other version works for the switcher
        alt = C[other]["path"]
        steps = "".join(f'<div class="fx-step"><span class="im-step-i">{STEP_ICON[i]}</span><span class="num">0{i + 1}</span><h3>{html.escape(h)}</h3><p>{html.escape(p)}</p></div>' for i, (h, p) in enumerate(c["steps"]))
        mn = "".join(card(c, r) for r in MANHATTAN)
        bk = "".join(card(c, r) for r in BROOKLYN)
        sched = "".join(f'<li><span>{html.escape(n)}</span><a href="{tel(p)}">{p}</a></li>' for n, p in c["sched"])
        links = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)} &#8599;</a></li>' for u, t in c["links"])
        body = f"""  <section class="page-hero guide-hero">
    <div class="wrap">
      <div class="guide-top"><p class="eyebrow">{c["eyebrow"]}</p>{bg.lang_switch(lang, alt)}</div>
      <h1>{c["h1"]}</h1>
      <p>{html.escape(c["lede"])}</p>
    </div>
  </section>
  <section class="block" id="how">
    <div class="wrap">
      <div class="im-office"><span class="im-mod-i">{MOD_ICON["xr"]}</span><div><h3>{html.escape(c["office_h"])}</h3><p>{html.escape(c["office_x"])}</p></div></div>
      <p class="kicker"><b>01</b> / {c["how_k"]}</p>
      <h2>{html.escape(c["how_h"])}</h2>
      <div class="fx-steps im-steps">{steps}</div>
    </div>
  </section>
  <section class="block alt" id="manhattan">
    <div class="wrap">
      <p class="kicker"><b>02</b> / {c["mn_k"]}</p>
      <h2>{html.escape(c["mn_h"])}</h2>
      <ul class="im-legend"><li class="on"><span class="im-mod-i">{MOD_ICON["mri"]}</span>{c["legend"]}</li><li class="off"><span class="im-mod-i">{MOD_ICON["mri"]}</span>{c["legend_no"]}</li></ul>
      <div class="im-grid">{mn}</div>
    </div>
  </section>
  <section class="block" id="brooklyn">
    <div class="wrap">
      <p class="kicker"><b>03</b> / {c["bk_k"]}</p>
      <h2>{html.escape(c["bk_h"])}</h2>
      <p class="intro">{html.escape(c["bk_intro"])}</p>
      <div class="im-grid">{bk}</div>
    </div>
  </section>
  <section class="block alt" id="more">
    <div class="wrap">
      <div class="im-more">
        <div><h3>{c["sched_h"]}</h3><ul class="im-sched">{sched}</ul></div>
        <div><h3>{c["links_h"]}</h3><ul class="im-links">{links}</ul></div>
      </div>
      <p class="guide-note">{html.escape(c["note"])}</p>
      <p class="guide-note"><strong>{html.escape(c["office"])}</strong></p>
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
