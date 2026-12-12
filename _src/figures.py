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
        "normal": "정상", "radius": "요골", "ulna": "척골", "carpals": "손목뼈",
        "thumb_side": "엄지 쪽",
        "dr_title": "원위 요골 골절", "dr_break": "요골 끝부분|근처 골절",
        "dr_cap": "요골은 엄지 쪽에 있는 더 큰 아래팔뼈입니다. 원위 요골 골절은 이 뼈의 손목 쪽 끝 근처가 부러진 것으로, 손을 짚으며 넘어진 뒤에 자주 생깁니다.",
        "phalanges": "지골|(손가락뼈)", "metacarpals": "중수골|(손바닥뼈)",
        "hf_title": "흔한 골절 부위", "mc_fx": "중수골|골절", "ph_fx": "지골|골절",
        "hf_cap": "손가락마다 작은 뼈(지골)가 세 개씩 있고 엄지에는 두 개가 있습니다. 중수골은 손바닥을 이룹니다. 이 뼈들 중 어디든 부러질 수 있으며, 새끼손가락 중수골 골절(\"복서 골절\")이 가장 흔한 골절 중 하나입니다.",
        "scaphoid": "주상골", "lunate": "월상골", "sc_title": "주상골 허리 골절",
        "waist": "허리|골절", "prox": "근위극", "dist": "원위극",
        "sc_cap": "주상골은 엄지 아래쪽에 있는 작고 휘어진 손목뼈입니다. 대부분 가운데 부분, 즉 허리에서 부러집니다. 혈액이 먼 쪽 끝에서 들어오기 때문에 일부 골절은 천천히 붙습니다.",
        "ext": "신전건|(펴는 힘줄)", "tipbone": "손끝뼈",
        "soft_title": "힘줄형 망치 손가락", "bony_title": "골성 망치 손가락",
        "torn": "끊어진|힘줄", "frag": "떨어져 나간|작은 뼛조각",
        "mf_cap": "힘줄형 망치 손가락은 손끝을 펴는 힘줄이 끊어진 것입니다. 골성 망치 손가락은 힘줄은 붙어 있지만 작은 뼛조각이 떨어져 나간 것입니다. 어느 경우든 손끝이 처집니다.",
        "tfcc": "TFCC|(연골 쿠션)", "triq": "삼각골", "tf_title": "TFCC 파열", "tear": "파열",
        "tf_cap": "삼각섬유연골복합체(TFCC)는 손목의 새끼손가락 쪽, 척골과 손목뼈 사이에 있는 연골과 인대로 된 쿠션입니다. 손목의 충격을 흡수하고 안정시킵니다. 파열되면 손목을 비틀 때 통증과 딸깍거림이 생길 수 있습니다.",
        "mcb": "중수골", "pp": "근위|지골", "ucl": "UCL|(인대)", "index_side": "검지 쪽",
        "ucl_title": "UCL 파열 (스키어 엄지)", "ucl_torn": "끊어진|인대",
        "ucl_cap": "척측 측부인대(UCL)는 엄지 마디의 안쪽, 검지를 향한 쪽에 있습니다. 물건을 집을 때 엄지를 안정시킵니다. 스키 폴을 잡은 채 넘어질 때처럼 엄지가 바깥으로 꺾이면 이 인대가 끊어질 수 있습니다.",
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


def figure(panels, caption):
    return f'<figure class="guide-fig"><div class="fig-row">{"".join(panels)}</div><figcaption>{caption}</figcaption></figure>'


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


FIGS = {"distal-radius": fig_distal_radius, "hand-fractures": fig_hand, "scaphoid": fig_scaphoid,
        "mallet": fig_mallet, "tfcc": fig_tfcc, "thumb-ucl": fig_ucl}


def render(name, lang):
    return FIGS[name](LABELS[lang], "f" + name.replace("-", "")[:6])
