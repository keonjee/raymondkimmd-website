"""Builds /therapists/ (hand therapy protocols behind the code screen) from _src/therapists/*.txt.

The code is a courtesy screen, not real security: the site and its repository are public.
No PHI ever goes here. Not in the sitemap, marked noindex.
"""
import glob, html, os, re
from build_guides import ROOT, page, parse
from langpick import lang_pick

HERE = os.path.dirname(os.path.abspath(__file__))
GROUPS = [("tendon", "Tendon"), ("fracture", "Fracture and Joint Injury"), ("nerve", "Nerve"),
          ("arthritis", "Thumb and Finger Arthritis"), ("ligament", "Ligament and TFCC"),
          ("wrist", "Wrist Reconstruction"), ("soft", "Trigger Finger, De Quervain and Soft Tissue"), ("elbow", "Elbow")]
esc = lambda s: html.escape(s, quote=False)


def rng(s):
    return re.sub(r"(?<=\d)-(?=\d)|(?<=[IVX])-(?=[IVX]+\b)", "–", s)


def li(i):
    m = re.match(r"(Precautions|Orthosis)(, [A-Z]+)?: (.*)$", i)
    if not m:
        return f"<li>{esc(rng(i))}</li>"
    cls = "warn" if m.group(1) == "Precautions" else "orth"
    text = m.group(3)[0].upper() + m.group(3)[1:]
    return f'<li class="{cls}"><b>{m.group(1)}{m.group(2) or ""}:</b> {esc(rng(text))}</li>'


def phases(body):
    out = []
    for chunk in re.split(r"\n\s*\n", body.strip()):
        head, items = None, []
        for l in chunk.splitlines():
            if l.startswith("- "):
                items.append(l[2:])
            elif head is None and not items:
                head = l
            else:
                raise ValueError(l)
        m = re.match(r"(Phase [IVX]+): (.*)$", head)
        kicker, rest = (m.group(1), m.group(2)) if m else ("", head)
        t = re.match(r"(.*?) ?\(((?:Day|Week|Month)[^()]*)\)$", rest)
        when = ""
        if t:
            rest, when = t.groups()
        elif re.match(r"(Day|Week)s? ", rest):
            rest, when = "", rest
        lis = "".join(li(i) for i in items)
        name = ": ".join(x for x in (kicker, rest) if x)
        out.append(f'<section class="pt-phase"><h4>{esc(rng(name))}' + (f' <span class="pt-when">{esc(rng(when))}</span>' if when else "")
                   + "</h4>" + (f"<ul>{lis}</ul>" if lis else "") + "</section>")
    return "".join(out)


def facts(m):
    rows = [("Protocol", m["protocol"]), ("Splint / orthosis", m.get("orthosis")),
            ("Frequency", m.get("frequency", "Per the patient's prescription"))]
    return '<dl class="pt-facts">' + "".join(f"<div><dt>{k}</dt><dd>{esc(rng(v))}</dd></div>" for k, v in rows if v) + "</dl>"


def build(header, footer, plaus):
    items = []
    for f in glob.glob(os.path.join(HERE, "therapists", "*.txt")):
        meta, body = parse(f)
        items.append((int(meta["order"]), os.path.basename(f)[:-4], meta, body))
    items.sort()
    blocks = []
    for key, label in GROUPS:
        rows = []
        for _, slug, m, body in items:
            if m["group"] != key:
                continue
            rows.append(f'''<details class="pt" id="{slug}">
<summary><span>{esc(rng(m["title"]))}<small>{esc(m["kind"])}</small></span></summary>
<div class="pt-body">
<div class="pt-letter"><img src="/images/northwell-lenox-hill-logo.jpg" alt="Northwell Lenox Hill Hospital" width="1869" height="900" loading="lazy"><p>Raymond Kim, MD | Orthopaedic Hand and Upper Extremity Surgery<br>Appointments (718) 208-1440 | Fax (646) 362-3000</p></div>
<h3 class="pt-print-title">{esc(rng(m["title"]))}</h3>
{facts(m)}
<div class="pt-phases">{phases(body)}</div>
<p class="pt-foot">The patient&rsquo;s signed prescription comes first if anything differs. Questions, or progress has stalled? Call (718) 208-1440.</p>
<button type="button" class="btn btn-outline pt-print">Print this protocol</button>
</div>
</details>''')
        blocks.append(f'<div class="pt-group"><h2 class="hub-group">{label}</h2>{"".join(rows)}</div>')
    body_html = f'''  <section class="page-hero guide-hero">
    <div class="wrap">
      <p class="eyebrow">For Therapists</p>
      <h1>Hand Therapy Protocols</h1>
      <p>Dr. Kim&rsquo;s rehabilitation protocols for hand and occupational therapists. Enter the code from our office to continue.</p>
    </div>
  </section>
  <section class="block guide" id="gate">
    <div class="wrap nr-wrap">
      <form class="nr-gate" id="gate-form" novalidate>
        <label for="gate-code">Enter the code</label>
        <div class="nr-gate-row"><input id="gate-code" inputmode="numeric" autocomplete="off" required><button type="submit" class="btn">Continue</button></div>
        <p class="nr-err" id="gate-err" role="alert" hidden>That code is not correct. Please check with Dr. Kim&rsquo;s office at <a href="tel:+17182081440">(718) 208-1440</a>.</p>
      </form>
      <noscript><p>This page needs JavaScript. Please call (718) 208-1440 for a protocol.</p></noscript>
    </div>
  </section>
  <section class="block hub" id="pt-content" hidden>
    <div class="wrap pt-wrap">
      <p class="pt-note"><strong>Follow the patient&rsquo;s signed prescription first.</strong> If it differs from the protocol here, follow the prescription or call (718) 208-1440. Dr. Kim may change the timeline for an individual repair or fracture.</p>
      <label class="pt-search" for="pt-q">Find a protocol<input id="pt-q" type="search" placeholder="Try flexor, mallet, distal radius" autocomplete="off"></label>
      {"".join(blocks)}
      <p id="pt-none" hidden>No protocol matches that search. Call (718) 208-1440 and we will help.</p>
    </div>
  </section>'''
    h = page("en", "Hand Therapy Protocols for Therapists", "Hand therapy protocols from Dr. Kim's office.",
             "/therapists/", "/therapists/", body_html, header, footer, "")
    # English only, unlisted
    h = re.sub(r'<link rel="alternate" hreflang="[a-z]+"[^>]*>\n', "", h)
    h = re.sub(r'<meta property="og:[^>]*>\n', "", h)
    h = re.sub(r'<link rel="canonical"[^>]*>\n', "", h)
    h = re.sub(r'<div class="lang-pick">.*?</div>', lambda m: lang_pick("/therapists/", "/patients-ko.html#therapy", "en"), h, count=1, flags=re.S)
    h = h.replace('<meta name="theme-color"', '<meta name="robots" content="noindex, nofollow, noarchive">\n<meta name="theme-color"', 1)
    h = h.replace("</body>", '<script src="/js/therapists.js"></script>\n</body>', 1)
    out = os.path.join(ROOT, "therapists", "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(h)
    print(f"built therapists page: {len(items)} protocols")
