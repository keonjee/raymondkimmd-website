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
import card_art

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
    "ko": {
        "lang": "ko", "other": "en", "switch": "English", "switch_label": "Read in English",
        "res": "환자 자료", "cond_hub": "흔한 손과 손목 질환",
        "rec_hub": "수술 후 관리와 자가 관리", "surgery": "수술 후", "selfcare": "자가 관리 안내",
        "related": "관련 자료", "questions": "궁금한 점이 있으신가요?",
        "q_text": "오피스 <a href=\"tel:+17182081440\" class=\"plausible-event-name=Call\">(718) 208-1440</a>으로 전화해 주세요. 응급 상황에서는 911에 전화하세요.",
        "top_c": "<strong>일반적인 정보입니다.</strong> 상태는 환자마다 다릅니다. 진단과 치료 계획은 진찰, 병력, 영상 검사 결과에 따라 정해지므로, 여기 있는 내용이 모두 해당되지는 않을 수 있습니다. 궁금한 점이나 걱정되는 점이 있으시면 오피스 <a href=\"tel:+17182081440\" class=\"plausible-event-name=Call\">(718) 208-1440</a>으로 전화해 주세요.",
        "top_r": "<strong>일반적인 안내입니다.</strong> 수술과 회복 과정은 사람마다 다릅니다. Dr. Kim과 의료진에게 받은 지시가 이 안내와 다르면 항상 그 지시를 따르세요. 궁금한 점이나 걱정되는 점이 있으시면 오피스 <a href=\"tel:+17182081440\" class=\"plausible-event-name=Call\">(718) 208-1440</a>으로 전화해 주세요.",
        "disclaimer": "이 안내문은 질환이나 회복 과정을 이해하는 데 도움을 드리기 위한 일반적인 정보입니다. Dr. Kim과 의료진이 드리는 구체적인 지시를 대신하지 않습니다.",
        "cond_intro": "Dr. Kim이 가장 많이 치료하는 손, 손목, 상지 질환을 쉬운 말로 설명했습니다. 어떤 질환인지, 증상은 무엇인지, 어떻게 치료하는지 알아보세요.",
        "rec_intro": "수술 후 회복 과정과 집에서 관리하는 방법을 안내합니다. 항상 Dr. Kim과 의료진에게 받은 구체적인 지시를 따르세요.",
        "read": "안내문 보기", "eyebrow": "환자 자료", "cond_eyebrow": "질환정보",
        "groups": {"Fractures": "골절", "Sports Injuries & Ligaments": "스포츠 손상과 인대",
                   "Nerve Compression": "신경 압박", "Arthritis": "관절염", "Tendons & Cysts": "힘줄과 낭종"},
        "back_cond": "질환정보 전체 보기", "back_rec": "모든 회복 안내",
        "ex_hub": "가정 운동", "ex_eyebrow": "가정 운동", "back_ex": "모든 가정 운동",
        "ex_intro": "손과 손목이 굳지 않도록 집에서 할 수 있는 간단한 운동입니다. Dr. Kim이 권한 경우에만 하세요.",
        "top_e": "<strong>Dr. Kim이 권한 경우에만 이 운동을 하세요.</strong> 일반적인 안내이며, 부상이나 수술에 따라 Dr. Kim이 운동을 바꿔 드릴 수 있습니다. 한동안 피해야 하는 동작이 있을 수도 있습니다. 통증이나 저림이 있거나 궁금한 점이 있으시면 오피스 <a href=\"tel:+17182081440\" class=\"plausible-event-name=Call\">(718) 208-1440</a>으로 전화해 주세요.",
        "print": "인쇄용 안내문 (PDF, 영어)",
        "fx_h": "최근에 골절되셨나요?", "fx_p": "빨리 진료받는 방법, 가져오실 것, 응급실에 가야 하는 경우를 안내합니다.", "fx_a": "골절 진료",
    },
}
PHOTOS = {
    "tendon-glides": [
        ("tendon-glide-1-straight.jpg", {"en": ("Straight", "Point your fingers straight up, held together."),
                                         "es": ("Recto", "Estire los dedos hacia arriba, juntos."),
                                         "ko": ("곧게 펴기", "손가락을 모은 채 위로 곧게 펴세요.")}),
        ("tendon-glide-2-hook.jpg", {"en": ("Hook", "Keep the big knuckles straight and curl the middle and end joints down, like a hook."),
                                     "es": ("Gancho", "Mantenga rectos los nudillos grandes y doble las articulaciones media y de la punta, como un gancho."),
                                     "ko": ("갈고리", "손가락 뿌리 관절은 편 채로 가운데 관절과 끝마디 관절을 갈고리 모양으로 구부리세요.")}),
        ("tendon-glide-3-shelf.jpg", {"en": ("Shelf", "Bend only at the big knuckles, keeping the fingers straight, like a tabletop."),
                                      "es": ("Mesa", "Doble solo los nudillos grandes, con los dedos rectos, como una mesa."),
                                      "ko": ("탁자", "손가락은 편 채로 손가락 뿌리 관절만 구부려 탁자 모양을 만드세요.")}),
        ("tendon-glide-4-straight-fist.jpg", {"en": ("Straight fist", "Bend the big knuckles and middle joints so the fingertips touch the base of the palm. Keep the end joints straight."),
                                              "es": ("Puño recto", "Doble los nudillos grandes y las articulaciones medias para que las puntas toquen la base de la palma. Mantenga rectas las articulaciones de la punta."),
                                              "ko": ("곧은 주먹", "손가락 뿌리 관절과 가운데 관절을 구부려 손끝이 손바닥 아래쪽에 닿게 하세요. 끝마디 관절은 펴 두세요.")}),
        ("tendon-glide-5-full-fist.jpg", {"en": ("Full fist", "Curl all the joints into a full, comfortable fist."),
                                          "es": ("Puño completo", "Doble todas las articulaciones y cierre la mano en un puño completo y cómodo."),
                                          "ko": ("완전한 주먹", "손가락 관절을 모두 구부려, 힘을 주지 말고 편안하게 주먹을 끝까지 쥐세요.")}),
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
        "ko": ("수술 전후", "수술 전", "부상 당시 X-ray", "수술 후", "손바닥 쪽 금속판과 나사",
               "정면", "측면",
               ["부러진 손목의 X-ray, 정면", "부러진 손목의 X-ray, 뼈가 뒤로 기울어진 측면",
                "금속판과 나사로 수술한 후의 손목 X-ray, 정면", "금속판과 나사로 수술한 후의 손목 X-ray, 측면"],
               "Dr. Kim의 실제 환자입니다. 개인 정보를 제거한 영상이며 환자의 허락을 받아 게시했습니다. 결과는 사람마다 다를 수 있습니다."),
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


def photos(name, lang, small=False):
    # small: compact grid for recovery pages, loaded right away so the photos print
    lazy = '' if small else 'loading="lazy" '
    cards = []
    for i, (f, txt) in enumerate(PHOTOS[name]):
        t, d = txt[lang]
        cards.append(f'<figure class="ex-step"><img src="/images/exercises/{f}" alt="{html.escape(t)}" {lazy}width="360" height="440">'
                     f'<figcaption><b>{i + 1}. {t}</b>{html.escape(d)}</figcaption></figure>')
    return f'<div class="ex-steps{" ex-steps-small" if small else ""}">{"".join(cards)}</div>'


# Small photos shown under one step: (file, width, height, {lang: (caption, alt text)})
STEP_PHOTOS = {
    "tfr-massage": [
        ("tfr-massage-1.jpg", 508, 375, {"en": ("Start near the fingertip", "Thumb and fingers of the other hand holding the finger near its tip, palm up"),
                                         "es": ("Empiece cerca de la punta", "El pulgar y los dedos de la otra mano sujetan el dedo cerca de la punta, con la palma hacia arriba"),
                                         "ko": ("손가락 끝 가까이에서 시작", "손바닥을 위로 한 채 반대쪽 손으로 손가락 끝 가까이를 잡은 모습")}),
        ("tfr-massage-2.jpg", 451, 339, {"en": ("Move toward the wrist", "The other hand has moved down the finger toward the palm"),
                                         "es": ("Avance hacia la muñeca", "La otra mano ha avanzado por el dedo hacia la palma"),
                                         "ko": ("손목 방향으로 이동", "반대쪽 손이 손가락을 따라 손바닥 쪽으로 내려온 모습")}),
    ],
    "tfr-hook-fist": [
        ("tfr-hook.jpg", 404, 310, {"en": ("Hook", "The other hand bending the middle and end joints of the finger into a hook"),
                                    "es": ("Gancho", "La otra mano dobla las articulaciones media y de la punta del dedo en forma de gancho"),
                                    "ko": ("갈고리 모양", "반대쪽 손으로 손가락의 가운데 관절과 끝마디 관절을 갈고리 모양으로 구부린 모습")}),
        ("tfr-full-fist.jpg", 386, 276, {"en": ("Full fist", "The other hand bending the finger all the way down toward the palm"),
                                         "es": ("Puño completo", "La otra mano dobla el dedo por completo hacia la palma"),
                                         "ko": ("주먹 쥐기", "반대쪽 손으로 손가락을 손바닥 쪽으로 끝까지 구부린 모습")}),
    ],
    "tfr-straighten": [
        ("tfr-straighten-1.jpg", 378, 258, {"en": ("From above", "Hand palm down with the fingertips resting on the edge of a book, seen from above"),
                                            "es": ("Desde arriba", "Mano con la palma hacia abajo y las puntas de los dedos apoyadas en el borde de un libro, vista desde arriba"),
                                            "ko": ("위에서 본 모습", "손바닥을 아래로 하고 손가락 끝을 책 가장자리에 올린 손을 위에서 본 모습")}),
        ("tfr-straighten-2.jpg", 358, 244, {"en": ("From the side", "Fingertips resting on a book with the fingers straight, seen from the side"),
                                            "es": ("De lado", "Puntas de los dedos apoyadas en un libro con los dedos estirados, vistas de lado"),
                                            "ko": ("옆에서 본 모습", "손가락을 편 채 손가락 끝을 책 위에 올린 모습을 옆에서 본 사진")}),
    ],
}


def step_photos(name, lang):
    # Loaded right away, not lazily, so they are there when the page is printed
    figs = "".join(f'<figure><img src="/images/exercises/{f}" alt="{html.escape(t[lang][1])}" width="{w}" height="{h}">'
                   f'<figcaption>{html.escape(t[lang][0])}</figcaption></figure>' for f, w, h, t in STEP_PHOTOS[name])
    return f'<div class="step-photos">{figs}</div>'


# Search box on the After Surgery hub: (label, example text, message when nothing matches)
HUB_SEARCH = {
    "en": ("Find your guide", "Try broken wrist or mommy wrist", "No guide matches that search. Try another word, or call the office at (718) 208-1440."),
    "es": ("Busque su guía", "Por ejemplo: muñeca rota", "Ninguna guía coincide con su búsqueda. Pruebe otra palabra o llame a la oficina al (718) 208-1440."),
    "ko": ("안내문 찾기", "예: 손목 골절, 건초염", "검색 결과가 없습니다. 다른 단어로 찾아보시거나 (718) 208-1440으로 오피스에 전화하세요."),
}

GROUP_ORDER = ["Fractures", "Sports Injuries & Ligaments", "Nerve Compression", "Arthritis", "Tendons & Cysts"]


def shell(lang="en"):
    """Header and footer taken from patients.html (patients-ko.html for Korean), with links made site-absolute."""
    src = "patients-ko.html" if lang == "ko" else "patients.html"
    s = open(os.path.join(ROOT, src)).read()
    head_end = s.index("<main")
    foot_start = s.index("</main>")
    header = s[s.index("<body"):head_end]
    footer = s[foot_start + len("</main>"):s.index("</body>")]
    def absol(x):
        x = re.sub(r'(href|src)="(?!https?:|tel:|mailto:|#|/)([^"]+)"', r'\1="/\2"', x)
        return x
    header = absol(header).replace(' aria-current="page"', "")
    header = header.replace(f'<a class="dd-top" href="/{src}">', f'<a class="dd-top" href="/{src}" aria-current="page">')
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
        m = re.fullmatch(r"\[\[photos-small:([a-z-]+)\]\]", line.strip())
        if m:
            out.append(photos(m.group(1), lang, small=True)); continue
        m = re.fullmatch(r"\[\[steps:([a-z-]+)\]\]", line.strip())
        if m:
            out.append(step_photos(m.group(1), lang)); continue
        m = re.fullmatch(r"\[\[pdf:([a-z0-9-]+\.pdf)\]\]", line.strip())
        if m:
            out.append(f'<p class="ex-print"><a class="textlink" href="/images/exercises/{m.group(1)}" target="_blank" rel="noopener">{T[lang]["print"]} &rarr;</a></p>'); continue
        if line.startswith("?? "):  # collapsible question: "?? Question | Answer"
            q, a = line[3:].split(" | ", 1)
            out.append(f"<details><summary>{inline(q)}</summary><p>{inline(a)}</p></details>"); continue
        if line.startswith("### "):
            out.append(f"<h3>{inline(line[4:])}</h3>")
        elif line.startswith("## "):
            out.append(f"<h2>{inline(line[3:])}</h2>")
        else:
            out.append(f"<p>{inline(line)}</p>")
    if in_list:
        out.append("</ul>")
    return "\n".join(out)


LANG_NAMES = {"en": "English", "es": "Español", "ko": "한국어"}
LANG_READ = {"en": "Read in English", "es": "Leer en español", "ko": "한국어로 보기"}
SFX = {"en": "", "es": "index-es.html", "ko": "index-ko.html"}


def lang_paths(path):
    """Every language version of a page, from any one of its paths."""
    base = re.sub(r"index(-[a-z]+)?\.html$", "", path)
    return {l: base + s for l, s in SFX.items()}


def url(section, slug, lang):
    p = f"/patient-resources/{section}/" + (f"{slug}/" if slug else "")
    return p + SFX[lang]


# Search-result title suffix for condition and fracture pages (Dr. Kim prefers "hand, wrist, and upper extremity surgeon")
SEO_SUFFIX = {"en": "NYC Hand, Wrist, and Upper Extremity Surgeon, Raymond Y. Kim, MD",
              "es": "Cirujano de mano, muñeca y extremidad superior en Nueva York, Raymond Y. Kim, MD",
              "ko": "뉴욕 맨해튼 손, 손목 수부외과 전문의 Raymond Y. Kim, MD"}
SEO_DESC = {"en": " Diagnosis and treatment with hand, wrist, and upper extremity surgeon Dr. Raymond Y. Kim, Northwell Health, in Manhattan and Brooklyn.",
            "es": " Diagnóstico y tratamiento con el Dr. Raymond Y. Kim, cirujano de mano, muñeca y extremidad superior de Northwell Health, en Manhattan y Brooklyn.",
            "ko": " 맨해튼과 브루클린에서 Northwell Health 손, 손목, 상지 수부외과 전문의 Dr. Raymond Y. Kim의 진단과 치료."}


_KO_SHELL = {}


def page(lang, title, desc, canon_path, alt_path, body_html, header, footer, plaus, seo=False, ld=None):
    L = T[lang]
    suffix = SEO_SUFFIX[lang]
    if "NYC" in title or "Nueva York" in title or "뉴욕" in title:  # don't repeat the city
        suffix = suffix.replace("NYC ", "").replace(" en Nueva York", "").replace("뉴욕 ", "")
    head_title = f"{html.escape(title)} | {html.escape(suffix)}" if seo else f"{html.escape(title)} | Raymond Y. Kim, MD"
    ld_tag = ('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>\n") if ld else ""
    lp = lang_paths(canon_path)
    if lang == "ko":  # Korean header, footer and links to the Korean main pages
        if "ko" not in _KO_SHELL:
            _KO_SHELL["ko"] = shell("ko")[:2]
        header, footer = _KO_SHELL["ko"]
        body_html = re.sub(r'href="/(about|conditions|contact|patients)\.html', r'href="/\1-ko.html', body_html)
    # top-bar language switch: English and Spanish pages offer Korean, Korean pages offer English
    from langpick import lang_pick
    header = re.sub(r'<div class="lang-pick">.*?</div>', lambda m: lang_pick(lp["en"], lp["ko"], lang), header, count=1, flags=re.S)
    hreflang = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{BASE}{p}">' for l, p in lp.items())
    fonts = "family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Inter:wght@400;500;600"
    if lang == "ko":
        fonts += "&family=Noto+Sans+KR:wght@400;500;600&family=Noto+Serif+KR:wght@500;600"
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{head_title}</title>
<meta name="description" content="{html.escape(desc, quote=True)}">
<link rel="canonical" href="{BASE}{canon_path}">
{hreflang}
<meta property="og:type" content="article">
<meta property="og:site_name" content="Raymond Y. Kim, MD, MS">
<meta property="og:title" content="{html.escape(title, quote=True)}">
<meta property="og:description" content="{html.escape(desc, quote=True)}">
<meta property="og:url" content="{BASE}{canon_path}">
<meta property="og:image" content="{BASE}/images/headshot.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{fonts}&display=swap" rel="stylesheet">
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
    """Links to the page's other language versions (alt_path can be any version's path)."""
    lp = lang_paths(alt_path)
    links = "".join(f'<a class="lang-switch" href="{lp[l]}" hreflang="{l}" lang="{l}" aria-label="{LANG_READ[l]}">{LANG_NAMES[l]}</a>'
                    for l in SFX if l != lang)
    return f'<div class="lang-switches">{links}</div>'


def load(lang, section):
    items = {}
    for f in sorted(glob.glob(os.path.join(SRC, lang, section, "*.txt"))):
        slug = os.path.splitext(os.path.basename(f))[0]
        items[slug] = parse(f)
    return items


def build():
    import build_main_ko
    main_ko = build_main_ko.build()  # Korean main pages first: Korean guide pages borrow their header and footer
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
                    fx_path = "/fracture-care/" + SFX[lang]
                    fx_box = f'<div class="side-box fx-side"><h4>{L["fx_h"]}</h4><p>{L["fx_p"]}</p><a class="textlink" href="{fx_path}">{L["fx_a"]} &rarr;</a></div>\n        '
                hero_cls = " nerve-hero" if sec == "conditions" and slug in ("carpal-tunnel", "cubital-tunnel") else ""
                body_html = f"""  <section class="page-hero guide-hero{hero_cls}">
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
                if sec == "recovery":  # colour picture on top, plus everyday search words (English ones work in every language)
                    words = ", ".join(dict.fromkeys(filter(None, (meta.get("search"), data["en"][sec][slug][0].get("search"), data["en"][sec][slug][0]["title"]))))
                    return (f'<a class="res has-art" href="{url(sec, slug, lang)}" data-terms="{html.escape(words, quote=True)}">{card_art.render(slug)}'
                            f'<h3>{inline(meta["title"])}</h3><p>{inline(meta["summary"])}</p><span class="more">{L["read"]} &rarr;</span></a>')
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
                lab, hint, none = HUB_SEARCH[lang]
                blocks.append(f'<label class="hub-search" for="hub-q">{lab}<input id="hub-q" type="search" placeholder="{hint}" autocomplete="off"></label>\n'
                              f'<p id="hub-none" role="status" hidden>{none}</p>')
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
    import build_therapists
    build_therapists.build(header, footer, plaus)
    # sitemap
    today = datetime.date.today().isoformat()
    core = ["/", "/about.html", "/conditions.html", "/patients.html", "/contact.html"] + main_ko
    urls = "".join(f"  <url><loc>{BASE}{p}</loc><lastmod>{today}</lastmod></url>\n" for p in core + sorted(written))
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
    print(f"built {len(written)} pages")


if __name__ == "__main__":
    build()
