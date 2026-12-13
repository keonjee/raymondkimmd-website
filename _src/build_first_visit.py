#!/usr/bin/env python3
"""Before Your First Visit page (English + Spanish): /patient-resources/first-visit/ (+ index-es.html).

Content: Dr. Kim's own instructions (chat, 2026-12-10): outside imaging, referrals and network status,
repeat imaging, costs, and writing down symptoms.
Insurance terms: paraphrased from the HealthCare.gov glossary (deductible, co-payment, co-insurance,
out-of-pocket-maximum-limit, referral, network), read 2026-12-10.
Called from build_guides.build(), which passes the shared header/footer and adds the URLs to the sitemap.
"""
import html, json, os


# Original line icons (drawn for this site; no third-party artwork).
def _svg(inner, size=30, vb="0 0 32 32"):
    return (f'<svg class="fv-ico" width="{size}" height="{size}" viewBox="{vb}" fill="none" stroke="currentColor" '
            f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{inner}</svg>')

ICONS = {
    "card": _svg('<rect x="3" y="7" width="26" height="18" rx="3"/><path d="M3 12h26"/><path d="M7 19h6"/><path d="M19 19h6"/>'),
    "disc": _svg('<circle cx="16" cy="16" r="12"/><circle cx="16" cy="16" r="3"/><path d="M16 7a9 9 0 0 1 9 9"/>'),
    "notes": _svg('<rect x="6" y="4" width="18" height="24" rx="2"/><path d="M10 10h10M10 15h10M10 20h6"/><path d="M27 12l-6 12-3 1 1-3 6-12z"/>'),
    "cost": _svg('<circle cx="16" cy="16" r="12"/><path d="M20 11.5c-1-1.2-2.4-1.8-4-1.8-2.2 0-4 1.2-4 3s1.6 2.5 4 3.1 4 1.3 4 3.2-1.8 3-4 3c-1.8 0-3.3-.7-4.3-2"/><path d="M16 7v2.5M16 22.5V25"/>'),
    "hospital": _svg('<rect x="5" y="8" width="22" height="20" rx="2"/><path d="M16 12v8M12 16h8"/><path d="M11 4h10v4H11z"/>'),
    "alert": _svg('<path d="M16 4l13 23H3z"/><path d="M16 13v6"/><circle cx="16" cy="23" r=".6" fill="currentColor"/>'),
    "link": _svg('<path d="M13 19l6-6"/><path d="M14 9l2-2a5 5 0 0 1 7 7l-2 2"/><path d="M18 23l-2 2a5 5 0 0 1-7-7l2-2"/>'),
    "report": _svg('<path d="M8 4h11l6 6v18H8z"/><path d="M19 4v6h6"/><path d="M12 15h9M12 19h9M12 23h6"/>'),
    "book": _svg('<path d="M4 7c4-1.5 8-1.5 12 1 4-2.5 8-2.5 12-1v19c-4-1.5-8-1.5-12 1-4-2.5-8-2.5-12-1z"/><path d="M16 8v19"/>', 44),
    "film": _svg('<rect x="4" y="6" width="24" height="20" rx="2"/><path d="M4 11h4M4 16h4M4 21h4M24 11h4M24 16h4M24 21h4"/><path d="M14 12l6 4-6 4z" fill="currentColor"/>', 44),
    "xray": _svg('<rect x="4" y="4" width="24" height="24" rx="3"/><path d="M13 9v14M19 9v14"/><path d="M13 13h6M13 19h6"/>'),
}

# Simple original hand diagram (palm view, right hand) for the numbness example.
HAND = """<svg class="fv-hand" viewBox="0 0 220 250" role="img" aria-labelledby="fvHandT">
<title id="fvHandT">{title}</title>
<g stroke="#0e2a20" stroke-width="2.5" stroke-linejoin="round">
<rect x="60" y="40" width="25" height="100" rx="12.5" fill="#c9a86a"/>
<rect x="89" y="22" width="25" height="118" rx="12.5" fill="#fff"/>
<rect x="118" y="30" width="25" height="110" rx="12.5" fill="#6f8f7f"/>
<rect x="147" y="56" width="23" height="84" rx="11.5" fill="#6f8f7f"/>
<rect x="44" y="118" width="27" height="86" rx="13.5" fill="#c9a86a" transform="rotate(-36 57.5 204)"/>
<rect x="58" y="112" width="112" height="116" rx="30" fill="#fff"/>
</g>
</svg>"""

GLOSSARY_URL = "https://www.healthcare.gov/glossary/"

C = {
    "en": {
        "path": "/patient-resources/first-visit/",
        "title": "Before Your First Visit: Imaging, Insurance, and What to Bring",
        "desc": "How to prepare for your first visit with hand surgeon Dr. Raymond Y. Kim at Northwell in New York City: bring your outside X-ray and MRI images, check your insurance and referral, and write down your symptoms.",
        "eyebrow": "Patient Resources",
        "h1": "Before Your<br>First Visit",
        "lede": "What to know and bring so Dr. Kim can give you an accurate answer at your first appointment. Questions? Call the office at (718) 208-1440.",
        "book": "Book an appointment", "img_btn": "Bring your images",
        "k1": "Checklist", "h1s": "Your checklist", "check_intro": "Before your visit, go through these four steps and tap each box when it is done.",
        "steps": [
            ("Check your insurance and referral", "When you book", "Call the number on your insurance card. Confirm that Dr. Kim is in network for your plan, and ask whether you need a referral to see a specialist.", "#insurance", "Insurance and referrals"),
            ("Get your images, not just the report", "Before your visit", "If your X-rays, CT, or MRI were done outside Northwell or Lenox Hill Radiology, get the images on a CD or a link you have opened yourself. Bring the written report too.", "#imaging", "Why the images matter"),
            ("Write down your symptoms", "In the days before your visit", "Note how long it has been going on, when it bothers you, and exactly which fingers or areas are affected.", "#symptoms", "What to write down"),
            ("Know your costs", "Before your visit", "If cost is a concern, ask your insurance about your copay, coinsurance, and deductible. The office cannot check your exact costs during your visit.", "#costs", "Costs and insurance terms"),
        ],
        "k2": "Insurance", "h2": "Insurance and referrals",
        "ref_h": "Referrals and network",
        "ref": "Some insurance plans require a referral from your primary care doctor to see a specialist, even if you booked through Zocdoc. Our office makes every effort to check this, but it is best to call your insurance yourself before your visit and confirm two things: that Dr. Kim is in network for your plan, and whether you need a referral. If you do, ask your primary care doctor to send it before your appointment.",
        "cost_h": "Costs",
        "cost": "When an X-ray, MRI, or other test is medically necessary, it is often covered by insurance. What you pay depends on your own plan: your copay, coinsurance, deductible, and out-of-pocket maximum. There are hundreds of different plans, and we are not able to check your exact cost live in the office. If you have any cost concerns, call your insurance before your visit so there are no surprises.",
        "cost_link": "What these insurance terms mean",
        "k3": "Imaging", "h3": "Bring your images, not just the report",
        "img_intro": "Your images are the most important thing to bring. Dr. Kim makes his assessment by looking at the X-rays, CT, or MRI himself.",
        "nw_h": "Done at Northwell or Lenox Hill Radiology",
        "nw": "Imaging done within Northwell Health or at Lenox Hill Radiology is much more likely to be available to Dr. Kim at your visit.", "nw_link": "Find a Northwell or Lenox Hill Radiology location",
        "out_h": "Done anywhere else",
        "out_sub": "Urgent care, another hospital, or an outside imaging center",
        "out": "Assume Dr. Kim cannot see these images. Even if you were told they would be sent or shared electronically, do not count on it unless Dr. Kim's office has confirmed they arrived. Before your visit, ask that facility for:",
        "out_list": ["The images burned onto a CD, or", "A link to view the images that you have opened yourself on a computer, so you know it works in the office", "The written report, if you have it"],
        "why_h": "Why a report is not enough", "book_l": "The report", "film_l": "The images",
        "why": "A report is one radiologist's written description of the images. Reading it is like reading a book: two people can read the same book and picture the scenes very differently. Looking at the images is like watching the movie. To decide on treatment, Dr. Kim needs to see the fracture pattern, its exact location, and how far the bone has moved with his own eyes.",
        "without_h": "If the images are not available",
        "without": "Dr. Kim may need to take new X-rays in the office or order other imaging, or may not be able to give you an accurate diagnosis at that visit.",
        "repeat_h": "Why new X-rays may still be needed",
        "repeat": "Even with recent outside images, Dr. Kim sometimes needs new ones: to look for changes over time, or to decide whether a fracture has moved enough that it needs surgery, or is stable enough to treat without it. Both of Dr. Kim's offices, at Columbus Circle and in Downtown Brooklyn, have X-ray on site, so X-rays can be taken or repeated right at your visit.",
        "img_link": "X-ray and MRI locations",
        "k4": "Symptoms", "h4": "Write down your symptoms",
        "sym_intro": "Because this is our first time meeting, the details of your symptoms help Dr. Kim a great deal. If the problem has been going on for a while, or comes and goes, pay attention to it in the days before your visit and write it down.",
        "sym": ["How long it has been going on", "Whether it is constant or comes and goes", "What bothers you most, and when (for example, whether it wakes you up at night)", "Exactly where you feel it"],
        "ex_h": "Example: numbness and tingling", "leg1": "Thumb and index finger", "leg2": "Ring and small finger", "hand_t": "Hand diagram: thumb and index finger shaded gold, ring and small finger shaded green",
        "ex": "Numbness often seems to involve the whole hand. But is it worse in the thumb and index finger, or in the ring and small fingers? Is the thumb affected more, or the small finger? Small details like these can be very helpful.",
        "bring": "Bring your notes to your appointment.",
        "k5": "Insurance terms", "h5": "Insurance terms, explained",
        "terms_intro": "Knowing these terms can help you understand what you may owe before your visit.",
        "terms": [
            ("In network", "Doctors and facilities that have a contract with your insurance plan. Seeing an out-of-network doctor usually costs you more, or may not be covered."),
            ("Referral", "A written order from your primary care doctor for you to see a specialist. Many HMO plans require one, and may not pay for the visit without it."),
            ("Copay (copayment)", "A fixed amount you pay for a covered service, such as $20 for an office visit, usually at the time of the visit."),
            ("Deductible", "The amount you pay for covered care each year before your plan starts to pay. With a $2,000 deductible, you pay the first $2,000 of covered services yourself."),
            ("Coinsurance", "Your share of the cost of a covered service as a percentage, such as 20%, after you have paid your deductible. If the plan's allowed amount for a visit is $100, you pay $20 and the plan pays the rest."),
            ("Out-of-pocket maximum", "The most you have to pay for covered in-network care in a plan year. After you reach it through your deductible, copays, and coinsurance, your plan pays 100% of covered services. Your monthly premium and out-of-network care do not count toward it."),
        ],
        "src": "Definitions adapted from the HealthCare.gov glossary. Your plan's details may differ; check with your insurance.",
        "src_link": "HealthCare.gov glossary",
        "note": "This page is general information. Follow any specific instructions you receive from Dr. Kim's office.",
    },
    "es": {
        "path": "/patient-resources/first-visit/index-es.html",
        "title": "Antes de su primera visita: imágenes, seguro y qué traer",
        "desc": "Cómo prepararse para su primera visita con el cirujano de mano Dr. Raymond Y. Kim en Northwell, Nueva York: traiga sus radiografías y resonancias de otros centros, revise su seguro y su referido, y anote sus síntomas.",
        "eyebrow": "Recursos para pacientes",
        "h1": "Antes de su<br>primera visita",
        "lede": "Lo que debe saber y traer para que el Dr. Kim pueda darle una respuesta precisa en su primera cita. ¿Preguntas? Llame a la oficina al (718) 208-1440.",
        "book": "Pedir una cita", "img_btn": "Traiga sus imágenes",
        "k1": "Lista", "h1s": "Su lista", "check_intro": "Antes de su visita, revise estos cuatro pasos y marque cada casilla cuando lo haya hecho.",
        "steps": [
            ("Revise su seguro y su referido", "Al hacer la cita", "Llame al número de su tarjeta del seguro. Confirme que el Dr. Kim está dentro de la red de su plan y pregunte si necesita un referido para ver a un especialista.", "#insurance", "Seguro y referidos"),
            ("Consiga sus imágenes, no solo el informe", "Antes de su visita", "Si sus radiografías, tomografía o resonancia se hicieron fuera de Northwell o de Lenox Hill Radiology, pida las imágenes en un CD o un enlace que usted mismo haya abierto. Traiga también el informe escrito.", "#imaging", "Por qué importan las imágenes"),
            ("Anote sus síntomas", "En los días antes de su visita", "Anote desde cuándo lo tiene, cuándo le molesta y exactamente qué dedos o zonas están afectados.", "#symptoms", "Qué anotar"),
            ("Conozca sus costos", "Antes de su visita", "Si le preocupa el costo, pregunte a su seguro por su copago, coseguro y deducible. La oficina no puede revisar sus costos exactos durante la visita.", "#costs", "Costos y términos del seguro"),
        ],
        "k2": "Seguro", "h2": "Seguro y referidos",
        "ref_h": "Referidos y red",
        "ref": "Algunos planes de seguro exigen un referido de su médico de cabecera para ver a un especialista, aunque haya hecho la cita por Zocdoc. Nuestra oficina hace todo lo posible por verificarlo, pero lo mejor es que usted llame a su seguro antes de la visita y confirme dos cosas: que el Dr. Kim está dentro de la red de su plan y si necesita un referido. Si lo necesita, pida a su médico de cabecera que lo envíe antes de su cita.",
        "cost_h": "Costos",
        "cost": "Cuando una radiografía, resonancia u otra prueba es médicamente necesaria, el seguro suele cubrirla. Lo que usted paga depende de su propio plan: su copago, coseguro, deducible y máximo de gastos de bolsillo. Hay cientos de planes distintos y no podemos revisar su costo exacto en la oficina en el momento. Si le preocupa el costo, llame a su seguro antes de la visita para evitar sorpresas.",
        "cost_link": "Qué significan estos términos del seguro",
        "k3": "Imágenes", "h3": "Traiga sus imágenes, no solo el informe",
        "img_intro": "Sus imágenes son lo más importante que debe traer. El Dr. Kim hace su evaluación mirando él mismo las radiografías, la tomografía o la resonancia.",
        "nw_h": "Hechas en Northwell o en Lenox Hill Radiology",
        "nw": "Es mucho más probable que el Dr. Kim pueda ver en su visita las imágenes hechas dentro de Northwell Health o en Lenox Hill Radiology.", "nw_link": "Buscar un centro de Northwell o Lenox Hill Radiology",
        "out_h": "Hechas en cualquier otro lugar",
        "out_sub": "Urgencias (urgent care), otro hospital u otro centro de imágenes",
        "out": "Dé por hecho que el Dr. Kim no puede ver esas imágenes. Aunque le hayan dicho que se enviarían o compartirían de forma electrónica, no cuente con ello a menos que la oficina del Dr. Kim haya confirmado que llegaron. Antes de su visita, pida a ese centro:",
        "out_list": ["Las imágenes grabadas en un CD, o", "Un enlace para ver las imágenes que usted mismo haya abierto en una computadora, para saber que funciona en la oficina", "El informe escrito, si lo tiene"],
        "why_h": "Por qué el informe no es suficiente", "book_l": "El informe", "film_l": "Las imágenes",
        "why": "El informe es la descripción escrita de un radiólogo. Leerlo es como leer un libro: dos personas pueden leer el mismo libro e imaginar las escenas de forma muy distinta. Mirar las imágenes es como ver la película. Para decidir el tratamiento, el Dr. Kim necesita ver con sus propios ojos el tipo de fractura, su ubicación exacta y cuánto se ha desplazado el hueso.",
        "without_h": "Si no hay imágenes disponibles",
        "without": "Es posible que el Dr. Kim tenga que tomar radiografías nuevas en la oficina o pedir otros estudios, o que no pueda darle un diagnóstico preciso en esa visita.",
        "repeat_h": "Por qué puede necesitar radiografías nuevas",
        "repeat": "Aun con imágenes recientes de otro centro, a veces el Dr. Kim necesita imágenes nuevas: para ver cambios con el tiempo, o para decidir si una fractura se ha movido lo suficiente como para necesitar cirugía, o si está estable para tratarla sin cirugía. Las dos oficinas del Dr. Kim, en Columbus Circle y en Downtown Brooklyn, tienen rayos X, así que las radiografías se pueden tomar o repetir en su misma visita.",
        "img_link": "Lugares para radiografías y resonancias",
        "k4": "Síntomas", "h4": "Anote sus síntomas",
        "sym_intro": "Como es nuestra primera cita, los detalles de sus síntomas ayudan mucho al Dr. Kim. Si el problema lleva tiempo, o va y viene, fíjese en él durante los días antes de su visita y anótelo.",
        "sym": ["Desde cuándo lo tiene", "Si es constante o va y viene", "Qué le molesta más y cuándo (por ejemplo, si lo despierta por la noche)", "Exactamente dónde lo siente"],
        "ex_h": "Ejemplo: adormecimiento y hormigueo", "leg1": "Pulgar e índice", "leg2": "Anular y meñique", "hand_t": "Dibujo de la mano: pulgar e índice en dorado, anular y meñique en verde",
        "ex": "El adormecimiento a menudo parece afectar toda la mano. Pero ¿es peor en el pulgar y el índice, o en el anular y el meñique? ¿Le afecta más el pulgar o el meñique? Detalles pequeños como estos pueden ser muy útiles.",
        "bring": "Traiga sus notas a la cita.",
        "k5": "Términos del seguro", "h5": "Términos del seguro, explicados",
        "terms_intro": "Conocer estos términos le ayuda a entender lo que podría pagar antes de su visita.",
        "terms": [
            ("Dentro de la red", "Médicos y centros que tienen contrato con su plan de seguro. Ver a un médico fuera de la red suele costarle más, o puede no estar cubierto."),
            ("Referido", "Una orden escrita de su médico de cabecera para que vea a un especialista. Muchos planes HMO lo exigen y pueden no pagar la visita sin él."),
            ("Copago", "Una cantidad fija que paga por un servicio cubierto, por ejemplo $20 por una consulta, por lo general en el momento de la visita."),
            ("Deducible", "Lo que usted paga cada año por la atención cubierta antes de que su plan empiece a pagar. Con un deducible de $2,000, usted paga los primeros $2,000 de servicios cubiertos."),
            ("Coseguro", "Su parte del costo de un servicio cubierto, en porcentaje, por ejemplo 20%, después de pagar su deducible. Si el monto permitido por el plan para una consulta es $100, usted paga $20 y el plan paga el resto."),
            ("Máximo de gastos de bolsillo", "Lo máximo que tiene que pagar por la atención cubierta dentro de la red en un año del plan. Cuando lo alcanza con su deducible, copagos y coseguro, su plan paga el 100% de los servicios cubiertos. La prima mensual y la atención fuera de la red no cuentan."),
        ],
        "src": "Definiciones adaptadas del glosario de HealthCare.gov. Los detalles de su plan pueden ser distintos; consulte con su seguro.",
        "src_link": "Glosario de HealthCare.gov",
        "note": "Esta página es información general. Siga las instrucciones específicas que reciba de la oficina del Dr. Kim.",
    },
}


def build(header, footer, plaus):
    import ko_first_visit
    C["ko"] = ko_first_visit.KO  # Korean text lives in _src/ko_first_visit.py
    import build_guides as bg
    written = []
    for lang, c in C.items():
        other = "es" if lang == "en" else "en"  # any other version works for the switcher
        alt = C[other]["path"]
        sfx = bg.SFX[lang]
        step_ico = ["card", "xray", "notes", "cost"]
        steps = "".join(
            f'<li class="fv-li"><label class="bs-box"><input type="checkbox" aria-label="{html.escape(t)}"><span></span></label>'
            f'<div><span class="bs-when">{html.escape(w)}</span><h3><span class="bs-n">{i + 1}.</span> {html.escape(t)}</h3><p>{html.escape(p)}</p>'
            f'<a class="textlink" href="{a}">{html.escape(l)} &rarr;</a></div><span class="fv-step-ico">{ICONS[step_ico[i]]}</span></li>'
            for i, (t, w, p, a, l) in enumerate(c["steps"]))
        out_list = "".join(f'<li><span class="fv-li-ico">{ICONS[k]}</span><span>{html.escape(x)}</span></li>' for k, x in zip(["disc", "link", "report"], c["out_list"]))
        sym = "".join(f"<li>{html.escape(x)}</li>" for x in c["sym"])
        terms = "".join(f'<div class="fv-term"><dt>{html.escape(t)}</dt><dd>{html.escape(d)}</dd></div>' for t, d in c["terms"])
        e = html.escape
        body = f"""  <section class="page-hero guide-hero fv-hero">
    <div class="wrap">
      <div class="guide-top"><p class="eyebrow">{c["eyebrow"]}</p>{bg.lang_switch(lang, alt)}</div>
      <h1>{c["h1"]}</h1>
      <p>{e(c["lede"])}</p>
      <div class="cta-row"><a class="btn btn-light" href="/contact.html#book">{c["book"]} <span class="arr">&#8599;</span></a><a class="btn btn-ghost" href="#imaging">{c["img_btn"]} <span class="arr">&darr;</span></a></div>
    </div>
  </section>
  <section class="block" id="insurance">
    <div class="wrap">
      <p class="kicker"><b>01</b> / {c["k2"]}</p>
      <h2>{e(c["h2"])}</h2>
      <div class="im-grid">
        <div class="im-card"><h3 class="fv-h">{ICONS["card"]}<span>{e(c["ref_h"])}</span></h3><p class="bs-p">{e(c["ref"])}</p></div>
        <div class="im-card" id="costs"><h3 class="fv-h">{ICONS["cost"]}<span>{e(c["cost_h"])}</span></h3><p class="bs-p">{e(c["cost"])}</p>
          <p><a class="textlink" href="#terms">{e(c["cost_link"])} &darr;</a></p></div>
      </div>
    </div>
  </section>
  <section class="block alt" id="imaging">
    <div class="wrap">
      <p class="kicker"><b>02</b> / {c["k3"]}</p>
      <h2>{e(c["h3"])}</h2>
      <p class="intro">{e(c["img_intro"])}</p>
      <div class="im-grid fv-split">
        <div class="im-card nw"><h3 class="fv-h">{ICONS["hospital"]}<span>{e(c["nw_h"])}</span></h3><p class="bs-p">{e(c["nw"])}</p>
          <div class="im-act"><a class="im-call" href="/patient-resources/imaging/{sfx}">{e(c["nw_link"])} &rarr;</a></div></div>
        <div class="im-card fv-out"><h3 class="fv-h">{ICONS["alert"]}<span>{e(c["out_h"])}</span></h3><p class="fv-sub">{e(c["out_sub"])}</p><p class="bs-p">{e(c["out"])}</p><ul class="fv-list fv-icons">{out_list}</ul></div>
      </div>
      <div class="fv-quote"><div class="fv-bf"><figure>{ICONS["book"]}<figcaption>{e(c["book_l"])}</figcaption></figure><span class="fv-arrow">&ne;</span><figure>{ICONS["film"]}<figcaption>{e(c["film_l"])}</figcaption></figure></div><div><h3>{e(c["why_h"])}</h3><p>{e(c["why"])}</p></div></div>
      <div class="im-grid">
        <div class="im-card"><h3 class="fv-h">{ICONS["alert"]}<span>{e(c["without_h"])}</span></h3><p class="bs-p">{e(c["without"])}</p></div>
        <div class="im-card"><h3 class="fv-h">{ICONS["xray"]}<span>{e(c["repeat_h"])}</span></h3><p class="bs-p">{e(c["repeat"])}</p>
          <p><a class="textlink" href="/patient-resources/imaging/{sfx}">{e(c["img_link"])} &rarr;</a></p></div>
      </div>
    </div>
  </section>
  <section class="block" id="symptoms">
    <div class="wrap">
      <p class="kicker"><b>03</b> / {c["k4"]}</p>
      <h2>{e(c["h4"])}</h2>
      <p class="intro">{e(c["sym_intro"])}</p>
      <div class="im-grid">
        <div class="im-card"><h3 class="fv-h">{ICONS["notes"]}<span>{e(c["steps"][2][4])}</span></h3><ul class="fv-list">{sym}</ul><p class="bs-p"><strong>{e(c["bring"])}</strong></p></div>
        <div class="im-card fv-ex"><h3>{e(c["ex_h"])}</h3><div class="fv-ex-row">{HAND.format(title=e(c["hand_t"]))}<div><p class="bs-p">{e(c["ex"])}</p><ul class="fv-legend"><li><i class="g"></i>{e(c["leg1"])}</li><li><i class="s"></i>{e(c["leg2"])}</li></ul></div></div></div>
      </div>
    </div>
  </section>
  <section class="block alt" id="terms">
    <div class="wrap">
      <p class="kicker"><b>04</b> / {c["k5"]}</p>
      <h2>{e(c["h5"])}</h2>
      <p class="intro">{e(c["terms_intro"])}</p>
      <dl class="fv-terms">{terms}</dl>
      <p class="guide-note">{e(c["src"])} <a class="textlink" href="{GLOSSARY_URL}" target="_blank" rel="noopener">{e(c["src_link"])} &#8599;</a></p>
      <p class="guide-note">{e(c["note"])}</p>
    </div>
  </section>
  <section class="block" id="checklist">
    <div class="wrap">
      <p class="kicker"><b>05</b> / {c["k1"]}</p>
      <h2>{e(c["h1s"])}</h2>
      <p class="intro">{e(c["check_intro"])}</p>
      <ol class="bs-check">{steps}</ol>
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
