"""Original labeled anatomy diagrams for the condition guides.

Drawn from scratch in the site palette (no third-party artwork), so they can be
published. Each figure is a row of SVG panels; labels come from LABELS[lang].
Use in a guide .txt with a line:  [[fig:distal-radius]]
"""
import math

BONE = 'fill="#fbf8f1" stroke="#173a2c" stroke-width="1.6" stroke-linejoin="round"'
FAINT = 'fill="#fbf8f1" stroke="#173a2c" stroke-width="1.2" opacity=".45"'
HL = 'fill="#ead9b5" stroke="#86662c" stroke-width="1.8"'
SKIN = 'fill="#f1e6d3" stroke="#c2ad86" stroke-width="1.4"'
INJ = "#b4442e"
TENDON = "#c9a66b"

LABELS = {
    "en": {
        "cmc_xray_alt": "X-ray of the hand and wrist with an arrow pointing to the worn joint at the base of the thumb.",
        "cmc_xray_cap": "X-ray of thumb CMC arthritis. The arrow points to the joint at the base of the thumb. The space between the bones, where smooth cartilage used to be, is nearly gone, and small bone spurs have formed at the edges.",
        "cmc_jar_alt": "Hands opening a jar while wearing a thumb brace that supports the base of the thumb.",
        "cmc_brace_alt": "A soft black thumb brace that wraps around the wrist and the base of the thumb, leaving the thumb tip and fingers free.",
        "cmc_cap": "Two types of thumb braces. Both support the joint at the base of the thumb and leave your fingers free, so you can keep using your hand for everyday tasks like opening a jar.",
        "bx_alt": "Illustration of a closed fist seen from the small finger side, with the bones drawn in. The break in the neck of the fifth metacarpal, just below the small finger knuckle, is shown in red.",
        "bx_cap": "A boxer&rsquo;s fracture is a break in the neck of the fifth metacarpal, just below the knuckle of the small finger. The break is shown in red.",
        "ct_alt": "Illustration of the palm of a right hand showing the median nerve passing under the transverse carpal ligament at the wrist, with a cross-section of the carpal tunnel showing the nerve above the finger tendons.",
        "ct_palm": "Palm view", "ct_cross": "Cross-section of the wrist",
        "ct_numb": "Numbness and|tingling (shaded)", "ct_nerve": "Median|nerve", "ct_lig": "Transverse carpal|ligament (roof)",
        "ct_lig2": "Transverse carpal|ligament", "ct_squeezed": "Median nerve|(squeezed)", "ct_tendons": "Finger|tendons", "ct_bones": "Wrist bones",
        "ct_cap": "The carpal tunnel is a narrow passage at the wrist. Its floor is the wrist bones and its roof is a tough band called the transverse carpal ligament. The median nerve and nine finger tendons pass through it together. When pressure builds in the tunnel, the nerve is squeezed, causing numbness and tingling in the thumb, index, middle, and part of the ring finger.",
        "normal": "Normal", "radius": "Radius", "ulna": "Ulna", "carpals": "Wrist|bones",
        "thumb_side": "Thumb side",
        "dr_title": "Distal radius fracture", "dr_break": "Break near the|end of the radius",
        "dr_cap": "The radius is the larger forearm bone, on the thumb side. A distal radius fracture is a break near its wrist end, often after a fall onto an outstretched hand.",
        "phalanges": "Phalanges|(finger bones)", "metacarpals": "Metacarpals|(hand bones)",
        "hf_title": "Common fracture sites", "mc_fx": "Metacarpal|fracture", "ph_fx": "Phalanx|fracture",
        "hf_cap": "Each finger has three small bones (phalanges) and the thumb has two. The metacarpals form the palm. A break can happen in any of them; the metacarpal of the small finger (a \"boxer's fracture\") is one of the most common.",
        "scaphoid": "Scaphoid", "lunate": "Lunate", "sc_title": "Scaphoid waist fracture",
        "waist": "Waist|fracture", "prox": "Proximal|pole", "dist": "Distal|pole",
        "sc_cap": "The scaphoid is a small, curved wrist bone at the base of the thumb. Most breaks happen across its middle, called the waist. Its blood supply enters at the far end, which is why some of these fractures heal slowly.",
        "ext": "Extensor|tendon", "tipbone": "Fingertip bone",
        "soft_title": "Soft-tissue mallet", "bony_title": "Bony mallet",
        "torn": "Torn|tendon", "frag": "Small piece of|bone pulled off",
        "mf_cap": "In a soft-tissue mallet the tendon that straightens the fingertip tears. In a bony mallet the tendon stays attached but pulls off a small piece of bone. Either way, the fingertip droops.",
        "tfcc": "TFCC (cartilage|cushion)", "triq": "Triquetrum", "tf_title": "TFCC tear", "tear": "Tear",
        "tf_cap": "The triangular fibrocartilage complex (TFCC) is a cushion of cartilage and ligaments on the small-finger side of the wrist, between the ulna and the wrist bones. It cushions and stabilizes the wrist. A tear can cause pain and clicking with twisting.",
        "mcb": "Metacarpal", "pp": "Proximal|phalanx", "ucl": "UCL|(ligament)", "index_side": "Index finger side",
        "ucl_title": "Torn UCL (skier's thumb)", "ucl_torn": "Torn|ligament",
        "ucl_cap": "The ulnar collateral ligament (UCL) is on the inner side of the thumb's knuckle, facing the index finger. It keeps the thumb stable when you pinch. When the thumb is forced outward, as in a fall while holding a ski pole, the ligament can tear.",
    },
    "es": {
        "cmc_xray_alt": "Radiografía de la mano y la muñeca con una flecha que señala la articulación desgastada en la base del pulgar.",
        "cmc_xray_cap": "Radiografía de artritis CMC del pulgar. La flecha señala la articulación de la base del pulgar. El espacio entre los huesos, donde antes había cartílago liso, casi ha desaparecido, y se han formado pequeños espolones óseos en los bordes.",
        "cmc_jar_alt": "Manos que abren un frasco usando un soporte que sostiene la base del pulgar.",
        "cmc_brace_alt": "Soporte blando negro que rodea la muñeca y la base del pulgar, y deja libres la punta del pulgar y los dedos.",
        "cmc_cap": "Dos tipos de soportes para el pulgar. Ambos sostienen la articulación de la base del pulgar y dejan libres los dedos, para que pueda seguir usando la mano en tareas diarias como abrir un frasco.",
        "bx_alt": "Ilustración de un puño cerrado visto desde el lado del dedo meñique, con los huesos dibujados. La fractura del cuello del quinto metacarpiano, justo debajo del nudillo del meñique, se muestra en rojo.",
        "bx_cap": "La fractura del boxeador es una fractura del cuello del quinto metacarpiano, justo debajo del nudillo del dedo meñique. La fractura se muestra en rojo.",
        "ct_alt": "Ilustración de la palma de una mano derecha que muestra el nervio mediano pasando bajo el ligamento carpiano transverso en la muñeca, con un corte transversal del túnel carpiano donde se ve el nervio sobre los tendones de los dedos.",
        "ct_palm": "Vista de la palma", "ct_cross": "Corte transversal de la muñeca",
        "ct_numb": "Adormecimiento y|hormigueo (sombreado)", "ct_nerve": "Nervio|mediano", "ct_lig": "Ligamento carpiano|transverso (techo)",
        "ct_lig2": "Ligamento carpiano|transverso", "ct_squeezed": "Nervio mediano|(comprimido)", "ct_tendons": "Tendones de|los dedos", "ct_bones": "Huesos de la muñeca",
        "ct_cap": "El túnel carpiano es un paso estrecho en la muñeca. Su piso son los huesos de la muñeca y su techo es una banda firme llamada ligamento carpiano transverso. El nervio mediano y nueve tendones de los dedos pasan juntos por él. Cuando aumenta la presión dentro del túnel, el nervio se comprime y causa adormecimiento y hormigueo en el pulgar, el índice, el dedo medio y parte del anular.",
        "normal": "Normal", "radius": "Radio", "ulna": "Cúbito", "carpals": "Huesos de|la muñeca",
        "thumb_side": "Lado del pulgar",
        "dr_title": "Fractura distal del radio", "dr_break": "Fractura cerca del|extremo del radio",
        "dr_cap": "El radio es el hueso más grande del antebrazo, del lado del pulgar. Una fractura distal del radio es una ruptura cerca de su extremo en la muñeca, a menudo después de caer sobre la mano extendida.",
        "phalanges": "Falanges|(huesos de los dedos)", "metacarpals": "Metacarpianos|(huesos de la mano)",
        "hf_title": "Sitios comunes de fractura", "mc_fx": "Fractura de|metacarpiano", "ph_fx": "Fractura de|falange",
        "hf_cap": "Cada dedo tiene tres huesos pequeños (falanges) y el pulgar tiene dos. Los metacarpianos forman la palma. Una fractura puede ocurrir en cualquiera de ellos; la del metacarpiano del dedo meñique (\"fractura del boxeador\") es una de las más comunes.",
        "scaphoid": "Escafoides", "lunate": "Semilunar", "sc_title": "Fractura de la cintura del escafoides",
        "waist": "Fractura de|la cintura", "prox": "Polo|proximal", "dist": "Polo|distal",
        "sc_cap": "El escafoides es un hueso pequeño y curvo de la muñeca, en la base del pulgar. La mayoría de las fracturas ocurren en su parte media, llamada cintura. Su irrigación sanguínea entra por el extremo lejano, por eso algunas de estas fracturas tardan en sanar.",
        "ext": "Tendón|extensor", "tipbone": "Hueso de la punta",
        "soft_title": "Dedo en martillo tendinoso", "bony_title": "Dedo en martillo óseo",
        "torn": "Tendón|roto", "frag": "Pequeño fragmento|de hueso",
        "mf_cap": "En el dedo en martillo tendinoso, se rompe el tendón que estira la punta del dedo. En el dedo en martillo óseo, el tendón sigue unido pero arranca un pequeño fragmento de hueso. En ambos casos, la punta del dedo cae.",
        "tfcc": "CFCT (cojín de|cartílago)", "triq": "Piramidal", "tf_title": "Desgarro del CFCT", "tear": "Desgarro",
        "tf_cap": "El complejo del fibrocartílago triangular (CFCT) es un cojín de cartílago y ligamentos en el lado del meñique de la muñeca, entre el cúbito y los huesos de la muñeca. Amortigua y estabiliza la muñeca. Un desgarro puede causar dolor y chasquidos al girar.",
        "mcb": "Metacarpiano", "pp": "Falange|proximal", "ucl": "LCU|(ligamento)", "index_side": "Lado del índice",
        "ucl_title": "LCU roto (pulgar del esquiador)", "ucl_torn": "Ligamento|roto",
        "ucl_cap": "El ligamento colateral cubital (LCU) está en el lado interno del nudillo del pulgar, hacia el dedo índice. Mantiene el pulgar estable al hacer pinza. Cuando el pulgar se fuerza hacia afuera, como en una caída sosteniendo un bastón de esquí, el ligamento puede romperse.",
    },
    "ko": {
        "cmc_xray_alt": "손과 손목 X-ray. 화살표로 표시한 곳이 엄지 뿌리의 닳은 관절입니다.",
        "cmc_xray_cap": "엄지 CMC 관절염 X-ray입니다. 화살표로 표시한 곳이 엄지 뿌리 관절입니다. 연골이 닳아 뼈 사이 공간이 거의 없어졌고, 가장자리에 뼈가 자라난 작은 골극이 생겼습니다.",
        "cmc_jar_alt": "엄지 뿌리를 받쳐 주는 보조기를 착용하고 병뚜껑을 여는 손.",
        "cmc_brace_alt": "손목과 엄지 뿌리를 감싸고 엄지 끝과 손가락은 자유로운 검은색 부드러운 보조기.",
        "cmc_cap": "엄지 보조기 두 종류입니다. 둘 다 엄지 뿌리 관절을 받쳐 주면서 손가락은 자유롭게 움직일 수 있어, 병뚜껑을 여는 것 같은 일상 동작을 그대로 할 수 있습니다.",
        "bx_alt": "주먹 쥔 손을 새끼손가락 쪽에서 본 그림으로, 뼈가 함께 그려져 있습니다. 새끼손가락의 큰 마디 바로 아래, 다섯째 중수골 목 부분의 골절이 빨간색으로 표시되어 있습니다.",
        "bx_cap": "복서 골절은 다섯째 중수골의 목 부분, 즉 새끼손가락의 큰 마디 바로 아래가 부러진 것입니다. 부러진 곳은 빨간색으로 표시했습니다.",
        "ct_alt": "오른손 손바닥 그림. 정중신경이 손목의 횡수근인대 아래를 지나가는 모습과, 손가락 힘줄 위에 정중신경이 있는 손목터널 단면을 보여 줍니다.",
        "ct_palm": "손바닥 쪽", "ct_cross": "손목 단면",
        "ct_numb": "저림과 찌릿함|(색칠된 부위)", "ct_nerve": "정중신경", "ct_lig": "횡수근인대|(터널의 천장)",
        "ct_lig2": "횡수근인대", "ct_squeezed": "정중신경|(눌린 상태)", "ct_tendons": "손가락|힘줄", "ct_bones": "손목뼈",
        "ct_cap": "손목터널은 손목에 있는 좁은 통로입니다. 바닥은 손목뼈이고, 천장은 횡수근인대라는 단단한 인대입니다. 이 통로로 정중신경과 손가락 힘줄 9개가 함께 지나갑니다. 통로 안의 압력이 높아지면 신경이 눌려 엄지, 검지, 중지와 약지 일부가 저리고 찌릿합니다.",
        "normal": "정상", "radius": "요골", "ulna": "척골", "carpals": "손목뼈",
        "thumb_side": "엄지 쪽",
        "dr_title": "원위 요골 골절", "dr_break": "요골 끝부분|근처 골절",
        "dr_cap": "요골은 엄지 쪽에 있는 더 큰 아래팔뼈입니다. 원위 요골 골절은 이 뼈의 손목 쪽 끝 근처가 부러진 것으로, 손을 짚으며 넘어진 뒤에 자주 생깁니다.",
        "phalanges": "지골|(손가락뼈)", "metacarpals": "중수골|(손바닥뼈)",
        "hf_title": "흔한 골절 부위", "mc_fx": "중수골|골절", "ph_fx": "지골|골절",
        "hf_cap": "손가락마다 작은 뼈(지골)가 세 개씩 있고 엄지에는 두 개가 있습니다. 중수골은 손바닥을 이룹니다. 이 뼈들 중 어디든 부러질 수 있으며, 새끼손가락 중수골 골절(\"복서 골절\")이 가장 흔한 골절 중 하나입니다.",
        "scaphoid": "주상골", "lunate": "월상골", "sc_title": "주상골 허리 골절",
        "waist": "허리|골절", "prox": "근위극", "dist": "원위극",
        "sc_cap": "주상골은 엄지 아래쪽에 있는 작고 휘어진 손목뼈입니다. 대부분 '허리'라고 부르는 가운데 부분이 부러집니다. 혈액이 손가락 쪽 끝(원위극)으로 들어오기 때문에 늦게 붙는 골절도 있습니다.",
        "ext": "신전건|(펴는 힘줄)", "tipbone": "손끝뼈",
        "soft_title": "힘줄형 망치수지", "bony_title": "골성 망치수지",
        "torn": "끊어진|힘줄", "frag": "떨어져 나간|작은 뼛조각",
        "mf_cap": "힘줄형 망치수지는 손끝을 펴는 힘줄이 끊어진 것입니다. 골성 망치수지는 힘줄은 붙어 있지만 작은 뼛조각이 떨어져 나간 것입니다. 어느 경우든 손끝이 처집니다.",
        "tfcc": "TFCC|(연골 쿠션)", "triq": "삼각골", "tf_title": "TFCC 손상", "tear": "파열",
        "tf_cap": "삼각섬유연골복합체(TFCC)는 손목의 새끼손가락 쪽, 척골과 손목뼈 사이에서 쿠션 역할을 하는 연골과 인대입니다. 충격을 흡수하고 손목을 안정시킵니다. 찢어지면 손목을 비틀 때 아프고 딸깍거릴 수 있습니다.",
        "mcb": "중수골", "pp": "근위|지골", "ucl": "UCL|(인대)", "index_side": "검지 쪽",
        "ucl_title": "UCL 파열 (스키어 엄지)", "ucl_torn": "끊어진|인대",
        "ucl_cap": "척측 측부인대(UCL)는 엄지 마디의 안쪽, 검지를 향한 쪽에 있습니다. 물건을 집을 때 엄지가 흔들리지 않게 잡아 줍니다. 스키 폴을 잡은 채 넘어질 때처럼 엄지가 바깥으로 꺾이면 이 인대가 끊어질 수 있습니다.",
    }
}


# ---------- helpers ----------

def label(text, x, y, tx, ty, anchor="start"):
    """Text at (x,y) with a leader line to target (tx,ty). '|' splits lines."""
    lines = text.split("|")
    lx = x - 4 if anchor == "start" else x + 4 if anchor == "end" else x
    ly = y - 5
    out = [f'<line x1="{lx}" y1="{ly}" x2="{tx}" y2="{ty}" stroke="#4b574f" stroke-width="1"/>',
           f'<circle cx="{tx}" cy="{ty}" r="2.2" fill="#173a2c"/>',
           f'<text x="{x}" y="{y}" text-anchor="{anchor}">']
    for i, ln in enumerate(lines):
        out.append(f'<tspan x="{x}" dy="{0 if i == 0 else "1.15em"}">{ln}</tspan>')
    out.append("</text>")
    return "".join(out)


def zig(w, color=INJ):
    h = w / 2 + 3
    d = f"M{-h:.1f},0 l{w/4:.1f},-3 l{w/4:.1f},5 l{w/4:.1f},-5 l{w/4:.1f},4 l{w/4:.1f},-2"
    return (f'<path d="{d}" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>')


def panel(svg_inner, viewbox, title, fs=14):
    return (f'<div class="fig-panel"><svg viewBox="{viewbox}" role="img" aria-label="{title}" '
            f'style="font-size:{fs}px">{svg_inner}</svg><div class="fig-title">{title}</div></div>')


def figure(panels, caption, cls=""):
    klass = f"guide-fig {cls}".strip()
    return f'<figure class="{klass}"><div class="fig-row">{"".join(panels)}</div><figcaption>{caption}</figcaption></figure>'


# ---------- wrist (PA view, thumb side on the right) ----------

RADIUS = ("M150,380 L148,262 C146,222 130,192 123,170 L121,158 C150,150 200,140 232,128 "
          "L247,114 C253,128 252,150 246,170 C236,200 222,228 212,260 L206,380 Z")
ULNA = ("M72,380 L76,250 C78,215 80,198 78,184 L72,150 L82,158 C88,165 100,165 110,168 "
        "C117,172 117,183 113,193 C108,215 104,250 104,380 Z")
TFCC = "M121,160 L86,147 Q74,148 77,159 L110,167 Q118,166 121,163 Z"


def wrist(uid, scaphoid_hl=False, scaphoid_fx=False, radius_fx=False, tfcc=False, tfcc_tear=False):
    s = []
    # metacarpal bases (faint)
    for x, a in ((112, 8), (142, 3), (170, -2), (200, -7)):
        s.append(f'<rect x="-10" y="-40" width="20" height="56" rx="7" {FAINT} transform="translate({x},40) rotate({a})"/>')
    s.append(f'<rect x="-11" y="-36" width="22" height="50" rx="8" {FAINT} transform="translate(258,52) rotate(-35)"/>')
    s.append(f'<path d="{ULNA}" {BONE}/>')
    s.append(f'<path d="{RADIUS}" {BONE}/>')
    if radius_fx:
        s.append(f'<clipPath id="{uid}r"><path d="{RADIUS}"/></clipPath>')
        d = "M112,214 L134,206 L150,216 L168,204 L186,214 L204,203 L222,212 L252,200"
        s.append(f'<g clip-path="url(#{uid}r)"><path d="{d}" fill="none" stroke="#fff" stroke-width="6"/>'
                 f'<path d="{d}" fill="none" stroke="{INJ}" stroke-width="3" stroke-linejoin="round"/></g>')
    if tfcc:
        s.append(f'<path d="{TFCC}" {HL}/>')
        if tfcc_tear:
            d = "M101,150 L97,156 L103,159 L98,166"
            s.append(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="5"/>'
                     f'<path d="{d}" fill="none" stroke="{INJ}" stroke-width="2.6" stroke-linejoin="round"/>')
    # carpals
    for cx, cy, rx, ry, rot in ((120, 92, 18, 24, -8), (162, 86, 18, 27, 0), (205, 60, 14, 13, 0),
                                (238, 72, 16, 15, 0), (98, 131, 16, 14, -15), (141, 132, 21, 17, 0)):
        s.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" transform="rotate({rot} {cx} {cy})" {BONE}/>')
    sc = HL if scaphoid_hl else BONE
    s.append(f'<g transform="translate(204,103) rotate(-52)"><path d="M-31,0 C-31,-13 -18,-16 -6,-13 '
             f'C4,-10 8,-15 18,-15 C28,-15 32,-7 32,1 C32,11 22,15 10,14 C0,13 -6,16 -16,16 C-26,16 -31,9 -31,0 Z" {sc}/>'
             + (zig(30) if scaphoid_fx else "") + "</g>")
    return "".join(s)


def fig_distal_radius(L, uid):
    vb = "-10 -5 340 395"
    a = wrist(uid + "a") + label(L["radius"], 262, 312, 212, 300) + label(L["ulna"], 58, 312, 84, 300, "end") \
        + label(L["carpals"], 70, 70, 104, 92, "end") \
        + f'<text x="262" y="160" class="muted">{L["thumb_side"]} →</text>'
    b = wrist(uid + "b", radius_fx=True) + label(L["dr_break"], 258, 250, 222, 211) \
        + label(L["radius"], 262, 330, 210, 315) + label(L["ulna"], 58, 312, 84, 300, "end")
    return figure([panel(a, vb, L["normal"]), panel(b, vb, L["dr_title"])], L["dr_cap"])


def fig_scaphoid(L, uid):
    vb = "40 30 290 250"
    a = wrist(uid + "a", scaphoid_hl=True) + label(L["scaphoid"], 262, 124, 214, 108) \
        + label(L["lunate"], 132, 200, 141, 140, "middle") + label(L["radius"], 270, 205, 230, 180) \
        + label(L["ulna"], 66, 215, 90, 200, "end")
    b = wrist(uid + "b", scaphoid_hl=True, scaphoid_fx=True) + label(L["waist"], 266, 118, 212, 108) \
        + label(L["dist"], 262, 52, 222, 78) + label(L["prox"], 128, 205, 186, 124, "middle")
    return figure([panel(a, vb, L["normal"], 13), panel(b, vb, L["sc_title"], 13)], L["sc_cap"])


def fig_tfcc(L, uid):
    vb = "20 70 260 200"
    a = wrist(uid + "a", tfcc=True) + label(L["tfcc"], 150, 238, 100, 160, "start") \
        + label(L["triq"], 60, 108, 92, 128, "end") + label(L["lunate"], 176, 120, 152, 130) \
        + label(L["ulna"], 64, 250, 90, 230, "end") + label(L["radius"], 236, 250, 196, 240)
    b = wrist(uid + "b", tfcc=True, tfcc_tear=True) + label(L["tear"], 150, 228, 100, 158) \
        + label(L["ulna"], 64, 250, 90, 230, "end") + label(L["radius"], 236, 250, 196, 240)
    return figure([panel(a, vb, L["normal"], 12), panel(b, vb, L["tf_title"], 12)], L["tf_cap"])


# ---------- hand skeleton ----------

def ray(bx, by, ang, segs, gap=4):
    d = (math.sin(math.radians(ang)), -math.cos(math.radians(ang)))
    p, out, centers = [bx, by], [], []
    for L_, w in segs:
        cx, cy = p[0] + d[0] * L_ / 2, p[1] + d[1] * L_ / 2
        out.append(f'<rect x="{-w/2}" y="{-L_/2}" width="{w}" height="{L_}" rx="{w*0.45:.1f}" {BONE} '
                   f'transform="translate({cx:.1f},{cy:.1f}) rotate({ang})"/>')
        centers.append((cx, cy, ang, L_, w))
        p = [p[0] + d[0] * (L_ + gap), p[1] + d[1] * (L_ + gap)]
    return out, centers


def hand(fx=False):
    s, C = [], {}
    # forearm stubs + carpals
    s.append(f'<path d="M108,395 L110,350 C112,338 132,334 138,342 L136,395 Z" {BONE}/>')
    s.append(f'<path d="M146,395 L146,345 C150,330 200,326 214,338 L206,395 Z" {BONE}/>')
    for cx, cy, rx, ry in ((122, 316, 13, 12), (146, 320, 15, 13), (182, 318, 17, 12), (126, 293, 13, 15),
                           (152, 292, 13, 17), (176, 290, 11, 12), (202, 296, 13, 13)):
        s.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" {BONE}/>')
    rays = {"index": (178, 274, -6, [(88, 17), (54, 14), (32, 12), (22, 10)]),
            "middle": (153, 272, 0, [(92, 17), (60, 14), (38, 12), (24, 10)]),
            "ring": (130, 276, 7, [(84, 16), (55, 13), (35, 11), (23, 10)]),
            "small": (110, 284, 15, [(74, 15), (44, 12), (26, 10), (21, 9)]),
            "thumb": (210, 290, -38, [(58, 18), (38, 15), (27, 13)])}
    for k, (bx, by, a, segs) in rays.items():
        o, c = ray(bx, by, a, segs)
        s += o
        C[k] = c
    if fx:
        cx, cy, a, L_, w = C["small"][0]
        d = (math.sin(math.radians(a)), -math.cos(math.radians(a)))
        px, py = cx + d[0] * L_ * 0.32, cy + d[1] * L_ * 0.32
        s.append(f'<g transform="translate({px:.1f},{py:.1f}) rotate({a})">{zig(w)}</g>')
        cx, cy, a, L_, w = C["middle"][1]
        s.append(f'<g transform="translate({cx:.1f},{cy:.1f}) rotate({a - 18})">{zig(w + 2)}</g>')
    return "".join(s), C


def fig_hand(L, uid):
    vb = "-30 20 340 380"
    h, C = hand()
    a = h + label(L["phalanges"], 238, 70, 178, 120) + label(L["metacarpals"], 20, 200, 116, 222, "end") \
        + label(L["carpals"], 20, 300, 112, 304, "end")
    h, C = hand(fx=True)
    s = C["small"][0]
    d = (math.sin(math.radians(s[2])), -math.cos(math.radians(s[2])))
    mx, my = s[0] + d[0] * s[3] * 0.32, s[1] + d[1] * s[3] * 0.32
    m = C["middle"][1]
    b = h + label(L["mc_fx"], 20, 196, mx - 7, my, "end") + label(L["ph_fx"], 236, 96, m[0] + 8, m[1])
    return figure([panel(a, vb, L["normal"], 13), panel(b, vb, L["hf_title"], 13)], L["hf_cap"])


# ---------- mallet finger (side view) ----------

def finger(kind, L):
    s = []
    rot = 0 if kind == "normal" else 38
    s.append(f'<path d="M0,74 L122,72 L122,130 L0,128 Z" {SKIN}/>')
    s.append(f'<rect x="10" y="90" width="110" height="22" rx="9" {BONE}/>')
    tip = (f'<g transform="rotate({rot} 128 101)">'
           f'<path d="M118,72 L176,74 C200,76 210,92 208,104 C206,120 192,128 176,128 L118,130 Z" {SKIN}/>'
           f'<path d="M156,74 L190,77 C198,79 202,84 202,88 L158,84 Z" fill="#fbf8f1" stroke="#c2ad86" stroke-width="1.2"/>'
           f'<path d="M133,91 L180,94 C194,96 194,106 180,108 L133,111 Q129,101 133,91 Z" {BONE}/>')
    if kind == "normal":
        tip += f'<path d="M126,90 L140,93" stroke="{TENDON}" stroke-width="5" stroke-linecap="round"/>'
    elif kind == "soft":
        tip += f'<path d="M134,92 L142,93" stroke="{TENDON}" stroke-width="5" stroke-linecap="round"/>'
    tip += "</g>"
    s.append(f'<circle cx="124" cy="101" r="27" fill="#f1e6d3"/>')
    s.append(tip)
    s.append(f'<rect x="10" y="90" width="110" height="22" rx="9" {BONE}/>')
    if kind == "normal":
        s.append(f'<path d="M4,86 L120,86 Q126,87 128,90" fill="none" stroke="{TENDON}" stroke-width="5" stroke-linecap="round"/>')
        s.append(label(L["ext"], 40, 40, 70, 86, "middle") + label(L["tipbone"], 150, 165, 165, 102, "middle"))
    elif kind == "soft":
        s.append(f'<path d="M4,86 L106,86" fill="none" stroke="{TENDON}" stroke-width="5" stroke-linecap="round"/>')
        s.append(f'<path d="M106,86 l6,-4 M106,86 l7,1 M106,86 l6,5" stroke="{TENDON}" stroke-width="2"/>')
        s.append(label(L["torn"], 80, 40, 110, 84, "middle"))
    else:
        s.append(f'<path d="M4,86 L120,86" fill="none" stroke="{TENDON}" stroke-width="5" stroke-linecap="round"/>')
        s.append(f'<path d="M120,83 L134,86 L128,93 L120,92 Z" fill="#fbf8f1" stroke="{INJ}" stroke-width="1.8"/>')
        s.append(label(L["frag"], 90, 34, 127, 86, "middle"))
    return "".join(s)


def fig_mallet(L, uid):
    vb = "-6 0 226 200"
    ps = [panel(finger("normal", L), vb, L["normal"], 12), panel(finger("soft", L), vb, L["soft_title"], 12),
          panel(finger("bony", L), vb, L["bony_title"], 12)]
    return figure(ps, L["mf_cap"])


# ---------- skier's thumb (front view of thumb MCP) ----------

def thumb(torn, L):
    s = []
    rot = 26 if torn else 0
    s.append(f'<path d="M88,330 L88,196 C88,186 92,180 98,178 L136,178 C142,180 146,186 146,196 L146,330 Z" {SKIN}/>')
    s.append(f'<path d="M104,330 L104,210 C100,198 104,188 117,186 C130,188 134,198 130,210 L130,330 Z" {BONE}/>')
    dist = (f'<g transform="rotate({rot} 117 184)">'
            f'<path d="M86,200 L86,90 C86,40 148,40 148,90 L148,200 Z" {SKIN}/>'
            f'<path d="M106,178 C100,176 99,168 104,164 L107,120 L127,120 L130,164 C135,168 134,176 128,178 Z" {BONE}/>'
            f'<path d="M108,114 L109,82 C109,66 125,66 125,82 L126,114 Z" {BONE}/>')
    if torn:
        dist += f'<path d="M102,171 L99,163" stroke="{TENDON}" stroke-width="6" stroke-linecap="round"/>'
    dist += "</g>"
    s.append(dist)
    s.append(f'<path d="M104,240 L104,210 C100,198 104,188 117,186 C130,188 134,198 130,210 L130,240 Z" {BONE}/>')
    if torn:
        s.append(f'<path d="M101,202 L98,192" stroke="{TENDON}" stroke-width="6" stroke-linecap="round"/>')
        s.append(f'<path d="M98,192 l-4,-5 M98,192 l1,-7" stroke="{TENDON}" stroke-width="2"/>')
        s.append(label(L["ucl_torn"], 50, 150, 98, 190, "end"))
    else:
        s.append(f'<path d="M101,204 L101,168" stroke="{TENDON}" stroke-width="6" stroke-linecap="round"/>')
        s.append(label(L["ucl"], 50, 176, 100, 186, "end") + label(L["mcb"], 190, 270, 130, 262)
                 + label(L["pp"], 190, 140, 127, 146))
    s.append(f'<text x="14" y="352" class="muted">← {L["index_side"]}</text>')
    return "".join(s)


def fig_ucl(L, uid):
    vb = "-10 30 270 340"
    return figure([panel(thumb(False, L), vb, L["normal"], 13), panel(thumb(True, L), vb, L["ucl_title"], 13)],
                  L["ucl_cap"])


# ---------- carpal tunnel (palm view of a right hand + cross-section) ----------

NERVE = "#d4a020"


def palm_hand(uid):
    """Right hand, palm toward the viewer, thumb on the left. Drawn thumb-right, then mirrored."""
    parts = [
        '<rect x="110" y="330" width="120" height="110" rx="10"/>',
        '<rect x="95" y="185" width="150" height="165" rx="34"/>',
        '<rect x="-15" y="-105" width="30" height="112" rx="15" transform="translate(113,232) rotate(-9)"/>',
        '<rect x="-16" y="-140" width="32" height="146" rx="16" transform="translate(150,218) rotate(-3)"/>',
        '<rect x="-16" y="-155" width="32" height="160" rx="16" transform="translate(187,214) rotate(1)"/>',
        '<rect x="-16" y="-138" width="32" height="144" rx="16" transform="translate(224,220) rotate(6)"/>',
        '<rect x="-18" y="-112" width="36" height="120" rx="18" transform="translate(240,302) rotate(52)"/>',
    ]
    shape = "".join(parts)
    s = [f'<g transform="translate(340,0) scale(-1,1)">',
         f'<clipPath id="{uid}h">{shape}</clipPath>',
         f'<g fill="none" stroke="#c2ad86" stroke-width="3.2">{shape}</g>',
         f'<g fill="#f1e6d3">{shape}</g>',
         # numb area: thumb, index, middle, thumb half of ring, and the palm below them
         f'<g clip-path="url(#{uid}h)"><path d="M151,0 L420,0 L420,300 L151,300 Z" fill="{INJ}" opacity=".17"/></g>']
    for x0, x1, y1 in ((118, 116, 238), (142, 150, 228), (165, 187, 224), (190, 222, 230), (206, 250, 292)):
        s.append(f'<path d="M{x0},440 L{x0},330 Q{x0},300 {x1},{y1}" fill="none" stroke="{TENDON}" '
                 f'stroke-width="5" stroke-linecap="round" opacity=".55"/>')
    s.append(f'<path d="M172,440 L172,292" fill="none" stroke="{NERVE}" stroke-width="6" stroke-linecap="round"/>')
    for d in ("M172,292 Q206,282 262,246", "M172,292 Q210,250 222,132", "M172,292 Q186,240 189,104",
              "M172,292 Q160,240 157,132"):
        s.append(f'<path d="{d}" fill="none" stroke="{NERVE}" stroke-width="3" stroke-linecap="round"/>')
    s.append('<rect x="106" y="290" width="128" height="32" rx="9" fill="#173a2c" fill-opacity=".24" '
             'stroke="#173a2c" stroke-opacity=".7" stroke-width="1.3"/>')
    s.append("</g>")
    return "".join(s)


def wrist_section():
    s = []
    for cx, cy, rx, ry, rot in ((52, 134, 22, 34, -14), (95, 183, 34, 27, 12), (155, 198, 34, 25, 0),
                                (215, 183, 34, 27, -12), (258, 134, 22, 34, 14)):
        s.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" transform="rotate({rot} {cx} {cy})" {BONE}/>')
    lig = "M48,98 Q155,64 262,98"
    s.append(f'<path d="{lig}" fill="none" stroke="#86662c" stroke-width="13" stroke-linecap="round"/>'
             f'<path d="{lig}" fill="none" stroke="#ead9b5" stroke-width="10" stroke-linecap="round"/>')
    for cx, cy in ((112, 122), (140, 118), (168, 118), (196, 122), (116, 149), (144, 146), (172, 146), (200, 149)):
        s.append(f'<circle cx="{cx}" cy="{cy}" r="13" fill="#f6ecd6" stroke="#a88a4c" stroke-width="1.4"/>')
    s.append('<circle cx="86" cy="128" r="12" fill="#f6ecd6" stroke="#a88a4c" stroke-width="1.4"/>')
    s.append(f'<ellipse cx="155" cy="96" rx="25" ry="7.5" fill="{NERVE}" stroke="#8a6a12" stroke-width="1.4"/>')
    return "".join(s)


def fig_carpal_tunnel(L, uid):
    a = palm_hand(uid) + label(L["ct_numb"], 8, 120, 112, 160, "end") \
        + label(L["ct_nerve"], 262, 402, 168, 396) + label(L["ct_lig"], 262, 300, 214, 306) \
        + f'<text x="-118" y="420" class="muted">← {L["thumb_side"]}</text>'
    b = wrist_section() + label(L["ct_squeezed"], 40, 56, 146, 95, "end") \
        + label(L["ct_lig2"], 272, 56, 232, 88) + label(L["ct_tendons"], 278, 170, 208, 152) \
        + label(L["ct_bones"], 155, 262, 155, 214, "middle") \
        + f'<text x="-88" y="262" class="muted">← {L["thumb_side"]}</text>'
    return figure([panel(a, "-122 30 530 412", L["ct_palm"], 15), panel(b, "-92 26 510 250", L["ct_cross"], 15)],
                  L["ct_cap"], "fig-wide")


def fig_carpal_tunnel_art(L, uid):
    return (f'<figure class="guide-fig fig-art"><img src="/images/anatomy/carpal-tunnel.jpg" alt="{L["ct_alt"]}" '
            f'width="1600" height="1200" loading="lazy"><figcaption>{L["ct_cap"]}</figcaption></figure>')


def fig_boxers(L, uid):
    return (f'<figure class="guide-fig fig-art fig-art-tall"><img src="/images/anatomy/boxers-fracture.jpg" alt="{L["bx_alt"]}" '
            f'width="1000" height="1217" loading="lazy"><figcaption>{L["bx_cap"]}</figcaption></figure>')


def fig_cmc_braces(L, uid):
    imgs = "".join(f'<img src="/images/anatomy/thumb-cmc-{n}.jpg" alt="{L["cmc_" + n + "_alt"]}" width="1000" height="750" loading="lazy">'
                   for n in ("jar", "brace"))
    return f'<figure class="guide-fig fig-duo"><div class="duo">{imgs}</div><figcaption>{L["cmc_cap"]}</figcaption></figure>'


def fig_cmc_xray(L, uid):
    return (f'<figure class="guide-fig fig-xray"><img src="/images/anatomy/thumb-cmc-xray.jpg" alt="{L["cmc_xray_alt"]}" '
            f'width="580" height="660"><figcaption>{L["cmc_xray_cap"]}</figcaption></figure>')


FIGS = {"cmc-xray": fig_cmc_xray, "cmc-braces": fig_cmc_braces, "carpal-tunnel": fig_carpal_tunnel_art, "boxers-fracture": fig_boxers, "carpal-tunnel-drawing": fig_carpal_tunnel, "distal-radius": fig_distal_radius, "hand-fractures": fig_hand, "scaphoid": fig_scaphoid,
        "mallet": fig_mallet, "tfcc": fig_tfcc, "thumb-ucl": fig_ucl}


def render(name, lang):
    return FIGS[name](LABELS[lang], "f" + name.replace("-", "")[:6])
