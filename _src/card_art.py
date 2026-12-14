"""Small colour illustrations for the recovery guide cards.

Each one is a 320 x 150 band: a hand (forearm on the left, fingers to the right, thumb up)
with the operated area picked out. Hand coordinates are the ones used by figures.palm_hand
before it is mirrored: fingers up, thumb on the right. hand_g() turns them on their side.
"""

NERVE, TENDON, BONE, STEEL = "#ffd75e", "#fff6df", "#fffaf0", "#dfe8ee"
SKIN = {"a": ("#f0cfae", "#d9ae86"), "b": ("#c98f62", "#a87045"), "c": ("#8d5a3a", "#6e4229"), "d": ("#e3b48a", "#c6926a")}

SHAPE = "".join([
    '<path d="M112,700 L112,345 Q112,325 100,305 L240,305 Q228,325 228,345 L228,700 Z"/>',
    '<rect x="95" y="185" width="150" height="155" rx="34"/>',
    '<rect x="-15" y="-105" width="30" height="130" rx="15" transform="translate(113,232) rotate(-9)"/>',
    '<rect x="-16" y="-140" width="32" height="165" rx="16" transform="translate(150,218) rotate(-3)"/>',
    '<rect x="-16" y="-155" width="32" height="180" rx="16" transform="translate(187,214) rotate(1)"/>',
    '<rect x="-16" y="-138" width="32" height="165" rx="16" transform="translate(224,220) rotate(6)"/>',
    '<rect x="-18" y="-112" width="36" height="140" rx="18" transform="translate(240,302) rotate(52)"/>',
])


def hand_g(inner, tone="a", dx=0):
    skin, shade = SKIN[tone]
    return (f'<g transform="matrix(0,-.56,-.56,0,{333 + dx},196)">'
            f'<g fill="#0b1f18" opacity=".2" transform="translate(-9,-9)">{SHAPE}</g>'
            f'<g fill="none" stroke="{shade}" stroke-width="5">{SHAPE}</g><g fill="{skin}">{SHAPE}</g>{inner}</g>')


def line(d, c, w, extra=""):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def bone(x, y, w, h, rot=0):
    return f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="{w * .42:.1f}" fill="{BONE}" stroke="#7d6a4c" stroke-width="2.5" transform="translate({x},{y}) rotate({rot})"/>'


def spot(x, y, r, c="#ffffff"):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity=".35"/><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" stroke-width="4"/>'


RED = "#d8402f"
FOREARM = ('<path d="M168,700 L168,400 Q160,365 156,352 Q190,338 226,346 Q222,380 214,405 L210,700 Z" fill="#fffaf0" stroke="#7d6a4c" stroke-width="2.5"/>'
           '<path d="M122,700 L124,400 Q120,375 122,356 Q136,350 146,358 Q148,380 144,405 L144,700 Z" fill="#fffaf0" stroke="#7d6a4c" stroke-width="2.5"/>')


def carpal():
    s = line("M172,700 L172,292", NERVE, 8)
    for d in ("M172,292 Q206,282 290,256", "M172,292 Q210,250 226,120", "M172,292 Q186,240 189,96", "M172,292 Q160,240 152,120"):
        s += line(d, NERVE, 5)
    return hand_g(s + '<rect x="104" y="288" width="132" height="36" rx="10" fill="#0e2a20" opacity=".55"/>'
                  + line("M172,276 L172,336", "#fff", 5, 'stroke-dasharray="1 11"'), "a")


def cubital():
    skin, shade = SKIN["d"]
    arm = "M50,-30 L142,96 L360,46"
    return (line(arm, "#0b1f18", 66, 'opacity=".18" transform="translate(5,7)"') + line(arm, shade, 64) + line(arm, skin, 59)
            + line("M27,-20 L116,104 Q134,130 168,116 L350,74", NERVE, 5)
            + spot(130, 114, 18) )


def dequervain():
    s = line("M206,700 L212,360 Q222,322 258,288 L320,240", TENDON, 8) + line("M192,700 L200,362 Q212,318 250,300 L286,276", TENDON, 6)
    return hand_g(s + '<rect x="190" y="338" width="42" height="40" rx="9" fill="#d8402f" opacity=".85"/>' + spot(211, 358, 40), "b")


def radius():
    s = FOREARM + ('<path d="M162,366 Q190,352 222,360 L218,384 Q206,390 202,404 L202,500 Q190,508 180,500 L180,404 Q176,390 162,384 Z" fill="#c3d0d9" stroke="#4b5f6d" stroke-width="3"/>')
    for x, y in ((172, 374), (190, 368), (210, 372), (191, 415), (191, 445), (191, 475)):
        s += f'<circle cx="{x}" cy="{y}" r="5.5" fill="#4b5f6d"/>'
    return hand_g(s, "a", 34)


def ganglion():
    return hand_g('<circle cx="168" cy="322" r="30" fill="#0b1f18" opacity=".2" transform="translate(-6,-5)"/>'
                  '<circle cx="168" cy="322" r="29" fill="#f3d9bf" stroke="#8d5a3a" stroke-width="4"/>'
                  '<ellipse cx="180" cy="312" rx="11" ry="7" fill="#fff" opacity=".75"/>', "b")


def handfx():
    s = bone(122, 252, 17, 78, -11) + bone(152, 246, 18, 88, -4) + bone(185, 244, 18, 92, 1) + bone(217, 248, 18, 86, 6)
    s += bone(107, 183, 14, 46, -9) + bone(147, 166, 14, 56, -3) + bone(188, 158, 15, 60, 1) + bone(228, 168, 14, 56, 6)
    s += '<g transform="translate(152,246) rotate(-4)"><rect x="-7" y="-34" width="14" height="68" rx="6" fill="#c3d0d9" stroke="#4b5f6d" stroke-width="2.5"/>'
    s += "".join(f'<circle cx="0" cy="{y}" r="3.6" fill="#4b5f6d"/>' for y in (-25, -10, 10, 25)) + "</g>"
    s += line("M112,252 l6,-5 l5,6 l6,-6 l6,4", RED, 5)
    return hand_g(s, "c")


def scaphoid():
    s = FOREARM
    for x, y, rx, ry in ((132, 330, 13, 11), (160, 330, 15, 12), (134, 306, 13, 12), (163, 303, 13, 15), (188, 300, 12, 12), (216, 296, 13, 11)):
        s += f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{BONE}" stroke="#7d6a4c" stroke-width="2.5"/>'
    s += '<g transform="translate(199,323) rotate(48)"><rect x="-13" y="-25" width="26" height="50" rx="12" fill="#ffd75e" stroke="#7d5a10" stroke-width="3"/></g>'
    s += line("M185,336 L214,310", "#3d5566", 7) + line("M185,336 L214,310", "#dfe8ee", 3, 'stroke-dasharray="1 6"')
    return hand_g(s, "d")


def cmc():
    s = bone(214, 322, 30, 24, 10) + bone(250, 289, 22, 62, 52) + bone(298, 252, 18, 42, 52)
    return hand_g(s + spot(224, 308, 26, "#ffd75e") + line("M217,296 L234,318", RED, 6), "a")


def ucl():
    s = bone(250, 293, 20, 52, 52) + bone(296, 257, 18, 48, 52)
    return hand_g(s + line("M250,272 Q262,262 284,248", RED, 10) + spot(268, 262, 27), "c")


def trigger():
    s = line("M184,700 L184,300 Q186,250 188,80", TENDON, 8)
    s += '<ellipse cx="187" cy="205" rx="10" ry="15" fill="#fff6df" stroke="#a97b1c" stroke-width="3"/>'
    s += '<rect x="168" y="222" width="38" height="28" rx="8" fill="#d8402f" opacity=".9"/>'
    return hand_g(s + spot(187, 228, 36), "d")


def scope():
    s = hand_g(FOREARM + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{BONE}" stroke="#7d6a4c" stroke-width="2.5"/>' for x, y, rx, ry in
               ((132, 330, 13, 11), (160, 330, 15, 12), (192, 326, 17, 12), (134, 306, 13, 12), (163, 303, 13, 15), (188, 300, 12, 12), (216, 296, 13, 11))), "b")
    s += '<path d="M148,98 L196,86 L190,124 Z" fill="#fff3b0" opacity=".75"/>'
    s += line("M54,12 L148,98", "#33434d", 9) + line("M54,12 L148,98", "#dfe8ee", 5) + line("M34,-6 L66,23", "#33434d", 20)
    return s


def cast():
    s = '<path d="M98,700 L98,345 Q92,300 88,240 Q88,206 112,206 L228,206 Q250,210 250,246 Q262,262 268,290 Q250,318 242,345 L242,700 Z" fill="#fff" stroke="#9fb3bd" stroke-width="4"/>'
    for y in range(240, 700, 34):
        s += line(f"M94,{y + 16} L246,{y - 8}", "#bfd3dc", 5)
    return hand_g(s, "c")


def home():
    s = hand_g("", "a")
    arrow = '<path d="M0,0 l-13,-4 l7,14 Z" fill="#ffd75e"/>'
    s += line("M268,28 Q306,44 300,88", "#ffd75e", 6) + f'<path d="M300,102 l-10,-17 l19,1 Z" fill="#ffd75e"/>'
    s += line("M36,128 L36,40", "#fff", 7) + '<path d="M36,20 l-14,24 h28 Z" fill="#fff"/>'
    return s


def prepare():
    s = ('<rect x="104" y="18" width="112" height="150" rx="10" fill="#0b1f18" opacity=".2" transform="translate(6,6)"/>'
         '<rect x="104" y="18" width="112" height="150" rx="10" fill="#a8703c"/><rect x="114" y="32" width="92" height="140" rx="4" fill="#fffdf6"/>'
         '<rect x="138" y="10" width="44" height="22" rx="7" fill="#dfe8ee" stroke="#4b5f6d" stroke-width="3"/>')
    for y in (54, 82, 110):
        s += f'<rect x="124" y="{y - 8}" width="17" height="17" rx="4" fill="#1e7a5a"/>' + line(f"M128,{y + 1} l4,4 l6,-8", "#fff", 3) + line(f"M152,{y} H196", "#9db0a6", 6)
    return s + f'<rect x="124" y="130" width="17" height="17" rx="4" fill="none" stroke="#1e7a5a" stroke-width="3"/>' + line("M152,138 H184", "#9db0a6", 6)


def work():
    s = ('<rect x="52" y="30" width="136" height="86" rx="8" fill="#22343d"/><rect x="60" y="38" width="120" height="70" rx="3" fill="#bfe3ea"/>'
         + line("M74,56 H140 M74,72 H160 M74,88 H122", "#2c7a8c", 6) + '<path d="M36,116 H204 L214,130 H26 Z" fill="#dfe8ee"/>')
    s += ('<circle cx="252" cy="78" r="42" fill="none" stroke="#22343d" stroke-width="13"/><circle cx="252" cy="78" r="13" fill="#22343d"/>'
          + line("M252,78 L214,72 M252,78 L290,72 M252,78 V118", "#22343d", 9))
    return s


def injection():
    s = hand_g(spot(196, 250, 28), "d", -18)
    return s + ('<g transform="translate(176,84) rotate(-52)">' + line("M2,0 H44", "#33434d", 3) +
                '<rect x="42" y="-13" width="78" height="26" rx="5" fill="#fff" stroke="#33434d" stroke-width="3"/><rect x="45" y="-10" width="40" height="20" fill="#7fd0e0"/>'
                + line("M120,0 H148 M148,-12 V12 M120,-18 V18", "#33434d", 5) + "</g>")


# guide slug: (background colour, drawing)
ART = {
    "carpal-tunnel-release": ("#1b6b74", carpal), "cubital-tunnel-release": ("#2f5d8c", cubital),
    "de-quervain-release": ("#3f7d5c", dequervain), "distal-radius-orif": ("#c2603a", radius),
    "ganglion-excision": ("#e0a93b", ganglion), "hand-fracture-fixation": ("#5fa3b5", handfx),
    "scaphoid-fixation": ("#7b4468", scaphoid), "thumb-cmc-arthroplasty": ("#24466f", cmc),
    "thumb-ucl-repair": ("#dd8a4c", ucl), "trigger-finger-release": ("#256150", trigger),
    "wrist-arthroscopy": ("#8fb08a", scope), "cast-splint-care": ("#d0684f", cast),
    "home-hand-care": ("#1b6b74", home), "preparing-for-surgery": ("#e0b659", prepare),
    "returning-to-work": ("#8fb9a4", work), "steroid-injection-aftercare": ("#7b4468", injection),
}


def render(slug):
    bg, fn = ART[slug]
    return (f'<span class="res-art" style="background:{bg}"><svg viewBox="0 0 320 150" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">'
            f'<circle cx="262" cy="20" r="120" fill="#fff" opacity=".1"/>{fn()}</svg></span>')
