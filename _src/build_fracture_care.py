#!/usr/bin/env python3
"""Fracture care landing page (English + Spanish): /fracture-care/ and /fracture-care/index-es.html.

Called from build_guides.build(), which passes the shared header/footer and adds the URLs to the sitemap.
"""
import html, json, os, re

C = {
    "en": {
        "path": "/fracture-care/",
        "title": "Broken Wrist and Hand Fracture Care in NYC",
        "desc": "Fellowship-trained hand surgeon Dr. Raymond Y. Kim treats broken wrists (distal radius), hand, finger, boxer's, and scaphoid fractures in Manhattan and Brooklyn. Call (718) 208-1440.",
        "eyebrow": "Fracture Care",
        "h1": "Broken Wrist &amp; Hand<br>Fracture Care",
        "lede": "Dr. Raymond Y. Kim is a fellowship-trained hand and upper extremity surgeon at Northwell Health Lenox Hill Hospital. He treats wrist, hand, and finger fractures at offices in Columbus Circle and Downtown Brooklyn, from casting to minimally invasive surgery.",
        "call": "Call (718) 208-1440",
        "book": "Book an appointment",
        "next_k": "New fracture",
        "next_h": "Seen in the ER or urgent care? What to do next",
        "next_intro": "If you were told you have a broken wrist, hand, or finger and to follow up with a hand surgeon, here is how to get seen.",
        "steps": [
            ("Call the office", "Call (718) 208-1440 and tell the scheduler you have a <strong>new fracture</strong> so we can see you as soon as possible. Many fractures are easiest to treat in the first one to two weeks, so it is best not to wait."),
            ("Bring your records", "Bring your X-ray disc or report, your ER or urgent care discharge papers, a list of your medications, and your insurance card. Keep the splint you were given on until you are seen."),
            ("Leave with a plan", "Dr. Kim will examine your hand, review your X-rays or take new ones in the office (both of his offices have X-ray on site), and explain whether a cast or surgery is best for your fracture, your hand, and your work."),
        ],
        "er_h": "Go to the emergency room instead if",
        "er": [
            "Bone is showing through the skin, or there is an open wound over the break",
            "You cut your knuckle on someone's tooth (a \"fight bite\"), which needs antibiotics the same day",
            "Your fingers are numb, pale, or cold",
            "Your splint feels too tight and the pain or numbness keeps getting worse",
        ],
        "types_k": "Fractures we treat",
        "types_h": "Wrist, hand, and finger fractures",
        "types_intro": "Plain-language guides to the fractures Dr. Kim treats most often. Each one explains symptoms, treatment options, and recovery.",
        "types": [
            ("conditions", "distal-radius-fracture", "Distal radius (broken wrist)", "The most common broken bone in the arm, usually from a fall on an outstretched hand."),
            ("conditions", "scaphoid-fracture", "Scaphoid fracture", "A small wrist bone that is easy to miss on X-ray and can be slow to heal."),
            ("conditions", "metacarpal-fracture", "Metacarpal fractures", "Breaks of the five long bones in the palm, from the knuckle to the wrist."),
            ("conditions", "boxers-fracture", "Boxer's fracture", "A break near the knuckle of the small finger. Most heal without surgery."),
            ("conditions", "hand-finger-fractures", "Finger fractures", "Breaks of the finger bones, including fractures that enter a joint."),
            ("recovery", "cast-splint-care", "Cast and splint care", "How to protect your cast or splint, control swelling, and when to call."),
        ],
        "read": "Read guide",
        "tx_k": "Treatment",
        "tx_h": "Cast or surgery?",
        "tx": [
            ("Many fractures heal in a cast or splint", "If the bone is in good position and stable, a cast, splint, or brace lets it heal on its own. Dr. Kim may gently reset the bone first. Close follow-up X-rays make sure it stays in place."),
            ("Surgery when alignment matters", "Surgery is considered when a fracture is out of place, unstable, enters a joint, or causes a finger to rotate. Options include pins, screws, and small plates, usually as outpatient surgery under a nerve block."),
            ("Early motion and hand therapy", "Stable fixation lets you start moving sooner, which helps prevent stiffness. Dr. Kim works with hand therapists so your recovery is guided from the first weeks to full strength."),
        ],
        "after_h": "After surgery",
        "after": [("distal-radius-orif", "Wrist fracture surgery (plate)"), ("hand-fracture-fixation", "Hand and finger fracture surgery"), ("scaphoid-fixation", "Scaphoid fracture surgery")],
        "why_k": "Why Dr. Kim",
        "why_h": "Fracture care from a hand specialist",
        "why": [
            ("Fellowship-trained in hand and wrist", "Many surgeons treat hand and wrist fractures. A fellowship-trained hand and wrist surgeon focuses on them every day. Dr. Kim has treated fractures at multiple Level I trauma centers, including Bellevue Hospital, Jamaica Hospital, and Penn State Milton S. Hershey Medical Center."),
            ("Three Northwell hospitals", "Surgical privileges at three Northwell hospitals in Manhattan: Lenox Hill Hospital, Manhattan Eye, Ear & Throat Hospital, and Northwell Greenwich Village Hospital."),
            ("Two convenient offices", "Columbus Circle in Manhattan and Downtown Brooklyn, both at one number: (718) 208-1440."),
        ],
        "loc_k": "Locations",
        "loc_h": "Offices",
        "days_cc": "Tuesdays", "days_bk": "Mondays, Wednesdays, Thursdays",
        "dir": "Get directions",
        "faq_k": "Questions",
        "faq_h": "Frequently Asked Questions",
        "faq": [
            ("How soon should I see a hand surgeon after a fracture?", "Ideally within about a week. Many wrist and hand fractures are easiest to correct in the first one to two weeks, before the bone starts to heal in place. Call (718) 208-1440 and say you have a new fracture."),
            ("Does every broken wrist need surgery?", "No. Many distal radius fractures heal well in a cast or splint. Surgery is considered when the bone is out of place, unstable, or enters the joint, and the decision also depends on your age, hand dominance, work, and activities."),
            ("How long does a broken wrist take to heal?", "The bone usually heals in about 6 to 8 weeks. Most people are back to daily activities in 2 to 3 months, and strength can keep improving for several months after that."),
            ("The ER put me in a splint. Should I take it off before my visit?", "No. Keep the splint on, keep it clean and dry, and keep your hand raised above your heart to help with swelling. Bring your X-rays and discharge papers to your visit."),
            ("Can a hand fracture be missed on X-ray?", "Yes. Some fractures, especially scaphoid fractures in the wrist, may not show up on the first X-rays. If you still have pain after a fall, a hand specialist can examine you and order more imaging if needed."),
            ("Do I need a referral?", "It depends on your insurance plan. Call the office and the team will help you check what your plan requires."),
        ],
        "note": "This page is general information. Your diagnosis and treatment depend on your own exam and imaging.",
        "img_alt": ("Broken wrist X-ray, side view", "Wrist after plate fixation, side view"),
        "img_cap": ("Distal radius fracture", "After volar plate fixation"),
    },
    "es": {
        "path": "/fracture-care/index-es.html",
        "title": "Atención de fracturas de muñeca y mano en Nueva York",
        "desc": "El Dr. Raymond Y. Kim, cirujano de mano con formación de subespecialidad, trata fracturas de muñeca (radio distal), de la mano, de los dedos, del boxeador y del escafoides en Manhattan y Brooklyn. Llame al (718) 208-1440.",
        "eyebrow": "Atención de fracturas",
        "h1": "Fracturas de muñeca<br>y de la mano",
        "lede": "El Dr. Raymond Y. Kim es cirujano de mano y extremidad superior con formación de subespecialidad en Northwell Health Lenox Hill Hospital. Trata fracturas de la muñeca, la mano y los dedos en sus oficinas de Columbus Circle y del centro de Brooklyn, desde el yeso hasta la cirugía mínimamente invasiva.",
        "call": "Llame al (718) 208-1440",
        "book": "Pedir una cita",
        "next_k": "Fractura nueva",
        "next_h": "¿Lo atendieron en emergencias o en atención urgente? Qué hacer ahora",
        "next_intro": "Si le dijeron que tiene una fractura de la muñeca, la mano o un dedo y que debe ver a un cirujano de mano, así puede conseguir una cita.",
        "steps": [
            ("Llame a la oficina", "Llame al (718) 208-1440 y dígale a la persona que programa las citas que tiene una <strong>fractura nueva</strong> para que podamos verlo lo antes posible. Muchas fracturas son más fáciles de tratar en las primeras una o dos semanas, así que es mejor no esperar."),
            ("Traiga sus documentos", "Traiga el disco o el informe de sus radiografías, los papeles de alta de emergencias o de atención urgente, una lista de sus medicamentos y su tarjeta del seguro. No se quite la férula que le pusieron hasta que lo vean."),
            ("Salga con un plan", "El Dr. Kim examinará su mano, revisará sus radiografías o tomará nuevas en la oficina (sus dos oficinas tienen rayos X) y le explicará si un yeso o la cirugía es lo mejor para su fractura, su mano y su trabajo."),
        ],
        "er_h": "Vaya a la sala de emergencias si",
        "er": [
            "Se ve el hueso a través de la piel o hay una herida abierta sobre la fractura",
            "Se cortó el nudillo con el diente de otra persona, lo que necesita antibióticos el mismo día",
            "Tiene los dedos entumecidos, pálidos o fríos",
            "Siente la férula demasiado apretada y el dolor o el entumecimiento sigue empeorando",
        ],
        "types_k": "Fracturas que tratamos",
        "types_h": "Fracturas de la muñeca, la mano y los dedos",
        "types_intro": "Guías en lenguaje sencillo sobre las fracturas que el Dr. Kim trata con más frecuencia. Cada una explica los síntomas, las opciones de tratamiento y la recuperación.",
        "types": [
            ("conditions", "distal-radius-fracture", "Fractura del radio distal (muñeca)", "La fractura más común del brazo, por lo general por una caída sobre la mano extendida."),
            ("conditions", "scaphoid-fracture", "Fractura del escafoides", "Un hueso pequeño de la muñeca que puede no verse en la radiografía y tardar en sanar."),
            ("conditions", "metacarpal-fracture", "Fracturas de los metacarpianos", "Fracturas de los cinco huesos largos de la palma, desde el nudillo hasta la muñeca."),
            ("conditions", "boxers-fracture", "Fractura del boxeador", "Una fractura cerca del nudillo del dedo meñique. La mayoría sana sin cirugía."),
            ("conditions", "hand-finger-fractures", "Fracturas de los dedos", "Fracturas de los huesos de los dedos, incluidas las que entran en una articulación."),
            ("recovery", "cast-splint-care", "Cuidado del yeso y la férula", "Cómo proteger su yeso o férula, controlar la hinchazón y cuándo llamar."),
        ],
        "read": "Leer guía",
        "tx_k": "Tratamiento",
        "tx_h": "¿Yeso o cirugía?",
        "tx": [
            ("Muchas fracturas sanan con un yeso o una férula", "Si el hueso está en buena posición y estable, un yeso, una férula o un soporte permite que sane por sí solo. A veces el Dr. Kim acomoda el hueso primero. Las radiografías de control aseguran que se mantenga en su lugar."),
            ("Cirugía cuando importa la alineación", "Se considera la cirugía cuando una fractura está fuera de lugar, es inestable, entra en una articulación o hace que un dedo gire. Las opciones incluyen clavos, tornillos y placas pequeñas, por lo general en cirugía ambulatoria con un bloqueo nervioso."),
            ("Movimiento temprano y terapia de mano", "Una fijación estable permite empezar a mover antes, lo que ayuda a evitar la rigidez. El Dr. Kim trabaja con terapeutas de mano para guiar su recuperación desde las primeras semanas hasta recuperar toda la fuerza."),
        ],
        "after_h": "Después de la cirugía",
        "after": [("distal-radius-orif", "Cirugía de fractura de muñeca (placa)"), ("hand-fracture-fixation", "Cirugía de fracturas de la mano y los dedos"), ("scaphoid-fixation", "Cirugía de fractura del escafoides")],
        "why_k": "Por qué el Dr. Kim",
        "why_h": "Atención de fracturas por un especialista en mano",
        "why": [
            ("Subespecialista en mano y muñeca", "Muchos cirujanos tratan fracturas de mano y muñeca. Un cirujano con subespecialidad en mano y muñeca se dedica a ellas todos los días. El Dr. Kim ha tratado fracturas en varios centros de trauma de Nivel I, entre ellos el Hospital Bellevue, el Jamaica Hospital y el Penn State Milton S. Hershey Medical Center."),
            ("Tres hospitales de Northwell", "Privilegios quirúrgicos en tres hospitales de Northwell en Manhattan: Lenox Hill Hospital, Manhattan Eye, Ear & Throat Hospital y Northwell Greenwich Village Hospital."),
            ("Dos oficinas convenientes", "Columbus Circle en Manhattan y el centro de Brooklyn, ambas con el mismo número: (718) 208-1440."),
        ],
        "loc_k": "Ubicaciones",
        "loc_h": "Oficinas",
        "days_cc": "Martes", "days_bk": "Lunes, miércoles y jueves",
        "dir": "Cómo llegar",
        "faq_k": "Preguntas",
        "faq_h": "Preguntas frecuentes",
        "faq": [
            ("¿Qué tan pronto debo ver a un cirujano de mano después de una fractura?", "Idealmente en aproximadamente una semana. Muchas fracturas de la muñeca y la mano son más fáciles de corregir en las primeras una o dos semanas, antes de que el hueso empiece a sanar en su posición. Llame al (718) 208-1440 y diga que tiene una fractura nueva."),
            ("¿Toda fractura de muñeca necesita cirugía?", "No. Muchas fracturas del radio distal sanan bien con un yeso o una férula. Se considera la cirugía cuando el hueso está fuera de lugar, es inestable o entra en la articulación, y la decisión también depende de su edad, su mano dominante, su trabajo y sus actividades."),
            ("¿Cuánto tarda en sanar una fractura de muñeca?", "El hueso por lo general sana en unas 6 a 8 semanas. La mayoría de las personas vuelve a sus actividades diarias en 2 a 3 meses, y la fuerza puede seguir mejorando durante varios meses más."),
            ("En emergencias me pusieron una férula. ¿Me la quito antes de la cita?", "No. Mantenga la férula puesta, limpia y seca, y mantenga la mano elevada por encima del corazón para ayudar con la hinchazón. Traiga sus radiografías y los papeles de alta a su cita."),
            ("¿Puede no verse una fractura de la mano en la radiografía?", "Sí. Algunas fracturas, sobre todo las del escafoides en la muñeca, pueden no aparecer en las primeras radiografías. Si todavía tiene dolor después de una caída, un especialista en mano puede examinarlo y pedir más estudios si es necesario."),
            ("¿Necesito una referencia?", "Depende de su plan de seguro. Llame a la oficina y el equipo le ayudará a verificar lo que requiere su plan."),
        ],
        "note": "Esta página ofrece información general. Su diagnóstico y su tratamiento dependen de su propio examen y de sus imágenes.",
        "img_alt": ("Radiografía de una fractura de muñeca, vista lateral", "Muñeca después de la fijación con placa, vista lateral"),
        "img_cap": ("Fractura del radio distal", "Después de la fijación con placa volar"),
    },
}

SECT = {"conditions": "conditions", "recovery": "recovery"}


def build(header, footer, plaus):
    import ko_fracture_care
    C["ko"] = ko_fracture_care.KO  # Korean text lives in _src/ko_fracture_care.py
    import build_guides as bg
    root = bg.ROOT
    written = []
    for lang, c in C.items():
        other = "es" if lang == "en" else "en"  # any other version works for the switcher
        alt = C[other]["path"]
        u = lambda sec, slug: bg.url(sec, slug, lang)
        steps = "".join(f'<div class="fx-step"><span class="num">0{i + 1}</span><h3>{h}</h3><p>{p}</p></div>' for i, (h, p) in enumerate(c["steps"]))
        er = "".join(f"<li>{html.escape(x)}</li>" for x in c["er"])
        types = "".join(f'<a class="res" href="{u(s, slug)}"><h3>{html.escape(t)}</h3><p>{html.escape(d)}</p><span class="more">{c["read"]} &rarr;</span></a>' for s, slug, t, d in c["types"])
        tx = "".join(f'<div class="fx-tx"><h3>{html.escape(h)}</h3><p>{html.escape(p)}</p></div>' for h, p in c["tx"])
        after = "".join(f'<li><a href="{u("recovery", slug)}">{html.escape(t)}</a></li>' for slug, t in c["after"])
        why = "".join(f'<li><b>{html.escape(h)}</b><span>{html.escape(p)}</span></li>' for h, p in c["why"])
        faq = "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in c["faq"])
        body = f"""  <section class="page-hero guide-hero fx-hero">
    <div class="wrap">
      <div class="guide-top"><p class="eyebrow">{c["eyebrow"]}</p>{bg.lang_switch(lang, alt)}</div>
      <h1>{c["h1"]}</h1>
      <p>{html.escape(c["lede"])}</p>
      <div class="cta-row">
        <a class="btn btn-light plausible-event-name=Call" href="tel:+17182081440">{c["call"]} <span class="arr">&#8599;</span></a>
        <a class="btn btn-ghost" href="/contact.html#book">{c["book"]} <span class="arr">&#8599;</span></a>
      </div>
    </div>
  </section>
  <section class="block" id="new-fracture">
    <div class="wrap">
      <p class="kicker"><b>01</b> / {c["next_k"]}</p>
      <h2>{html.escape(c["next_h"])}</h2>
      <p class="intro">{html.escape(c["next_intro"])}</p>
      <div class="fx-steps">{steps}</div>
      <div class="fx-er" role="note"><h3>{c["er_h"]}</h3><ul>{er}</ul></div>
    </div>
  </section>
  <section class="block alt" id="fractures">
    <div class="wrap">
      <p class="kicker"><b>02</b> / {c["types_k"]}</p>
      <h2>{html.escape(c["types_h"])}</h2>
      <p class="intro">{html.escape(c["types_intro"])}</p>
      <div class="res-grid">{types}</div>
    </div>
  </section>
  <section class="block" id="treatment">
    <div class="wrap">
      <p class="kicker"><b>03</b> / {c["tx_k"]}</p>
      <h2>{html.escape(c["tx_h"])}</h2>
      <div class="fx-tx-grid">{tx}</div>
      <div class="fx-case">
        <figure><img src="/images/case-dr-pre-lat.jpg" alt="{html.escape(c["img_alt"][0])}" loading="lazy"><figcaption>{html.escape(c["img_cap"][0])}</figcaption></figure>
        <figure><img src="/images/case-dr-post-lat.jpg" alt="{html.escape(c["img_alt"][1])}" loading="lazy"><figcaption>{html.escape(c["img_cap"][1])}</figcaption></figure>
        <div class="side-box"><h4>{c["after_h"]}</h4><ul>{after}</ul></div>
      </div>
    </div>
  </section>
  <section class="block alt" id="why">
    <div class="wrap">
      <p class="kicker"><b>04</b> / {c["why_k"]}</p>
      <h2>{html.escape(c["why_h"])}</h2>
      <ul class="fx-why">{why}</ul>
    </div>
  </section>
  <section class="block dark" id="locations">
    <div class="wrap">
      <p class="kicker"><b>05</b> / {c["loc_k"]}</p>
      <h2>{c["loc_h"]}</h2>
      <div class="loc-grid two">
        <div class="loc">
          <span class="tag">Manhattan</span>
          <h3>Columbus Circle</h3>
          <address>Northwell Health Physician Partners Orthopaedic Institute<br>Riverside Orthopaedics at Columbus Circle<br>5 Columbus Circle, 10th Floor<br>New York, NY 10019</address>
          <span class="days">{c["days_cc"]}</span>
          <a class="dir" href="https://www.google.com/maps/search/?api=1&amp;query=5+Columbus+Circle+New+York+NY+10019" target="_blank" rel="noopener">{c["dir"]} &#8599;</a>
        </div>
        <div class="loc">
          <span class="tag">Brooklyn</span>
          <h3>Downtown Brooklyn</h3>
          <address>Northwell Orthopedics at Downtown Brooklyn<br>68 Flatbush Avenue<br>Brooklyn, NY 11217</address>
          <span class="days">{c["days_bk"]}</span>
          <a class="dir" href="https://www.google.com/maps/search/?api=1&amp;query=68+Flatbush+Ave+Brooklyn+NY+11217" target="_blank" rel="noopener">{c["dir"]} &#8599;</a>
        </div>
      </div>
    </div>
  </section>
  <section class="block alt" id="faq">
    <div class="wrap">
      <p class="kicker"><b>06</b> / {c["faq_k"]}</p>
      <h2>{c["faq_h"]}</h2>
      {faq}
      <p class="guide-note">{html.escape(c["note"])}</p>
    </div>
  </section>"""
        ld = {
            "@context": "https://schema.org",
            "@graph": [
                {"@type": "MedicalWebPage", "name": c["title"], "url": bg.BASE + c["path"], "inLanguage": lang,
                 "about": [{"@type": "MedicalCondition", "name": n} for n in ("Distal radius fracture", "Metacarpal fracture", "Boxer's fracture", "Scaphoid fracture", "Finger fracture")],
                 "author": {"@type": "Physician", "name": "Raymond Y. Kim, MD", "url": bg.BASE + "/"}},
                {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c["faq"]]},
            ],
        }
        canon, alt_path = c["path"], alt
        doc = bg.page(lang, c["title"], c["desc"], canon, alt_path, body, header, footer, plaus, seo=True)
        doc = doc.replace("</head>", '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>\n</head>", 1)
        # Mark "Conditions" as the current section in the nav
        doc = doc.replace(' aria-current="page"', "")
        doc = re.sub(r'<a class="dd-top" href="(/conditions(?:-ko)?\.html)">', r'<a class="dd-top" href="\1" aria-current="page">', doc, count=1)
        out = os.path.join(root, canon.lstrip("/"))
        if out.endswith("/"):
            out += "index.html"
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, "w", encoding="utf-8").write(doc)
        written.append(canon)
    return written
