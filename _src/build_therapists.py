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
# UVA-based protocols first, then Brigham and Women's (some are a second version of a UVA procedure), then the rest.
SETS = [("core", "UVA-Based Protocols", "Adapted from the UVA Health rehabilitation guidelines."),
        ("brigham", "Brigham and Women's Protocols", "Adapted from Brigham and Women's Hospital rehabilitation protocols. Some procedures also have a UVA-based version: follow the one named on the prescription."),
        ("more", "Other Protocols", "Grouped by source. A few procedures also have a version above: follow the one named on the prescription.")]
# Other Protocols are grouped by where they come from (start of the protocol line). Anything else is "Other".
SOURCES = [("Brigham and Women's", "Brigham and Women's"), ("Cincinnati", "Cincinnati"), ("", "Other")]


def source(m):
    if m.get("source", "").startswith("uva-"):
        return ""
    return next(label for start, label in SOURCES if m["protocol"].startswith(start))


def set_of(m):
    return {"": "core", "Brigham and Women's": "brigham"}.get(source(m), "more")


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
        t = re.match(r"(.*?) ?\(((?:Day|[Ww]eek|Month)[^()]*)\)$", rest)
        when = ""
        if t:
            rest, when = t.group(1), t.group(2)[0].upper() + t.group(2)[1:]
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


def groups(items, sid):
    blocks = []
    region = [k for k, _ in GROUPS]
    items = sorted(items, key=lambda i: (region.index(i[2]["group"]), i[0]))
    heads = [label for _, label in GROUPS] if sid != "more" else [x[1] for x in SOURCES]
    for label in heads:
        rows = []
        for _, slug, m, body in items:
            src = source(m)
            if (src if sid == "more" else dict(GROUPS)[m["group"]]) != label:
                continue
            tag = esc(m["kind"]) + (f' <span class="pt-src">{esc(src)}</span>' if src else "")
            rows.append(f'''<details class="pt" id="{slug}">
<summary><span>{esc(rng(m["title"]))}<small>{tag}</small></span></summary>
<div class="pt-body">
<div class="pt-letter"><img src="/images/northwell-lenox-hill-logo.jpg" alt="Northwell Lenox Hill Hospital" width="1869" height="900" loading="lazy"><p>Raymond Kim, MD | Orthopaedic Hand and Upper Extremity Surgery<br>Appointments (718) 208-1440 | Fax (646) 362-3000</p></div>
<h3 class="pt-print-title">{esc(rng(m["title"]))}</h3>
{facts(m)}
<div class="pt-phases">{phases(body)}</div>
<p class="pt-foot">The patient&rsquo;s signed prescription comes first if anything differs. Questions, or progress has stalled? Call (718) 208-1440.</p>
<button type="button" class="btn btn-outline pt-print">Print this protocol</button>
</div>
</details>''')
        if rows:
            blocks.append(f'<div class="pt-group" data-set="{sid}"><h3 class="hub-group">{esc(label)}</h3>{"".join(rows)}</div>')
    return blocks


def build(header, footer, plaus):
    items = []
    for f in glob.glob(os.path.join(HERE, "therapists", "*.txt")):
        meta, body = parse(f)
        items.append((int(meta["order"]), os.path.basename(f)[:-4], meta, body))
    items.sort()
    blocks, jump = [], []
    for sid, stitle, sub in SETS:
        mine = [i for i in items if set_of(i[2]) == sid]
        jump.append(f'<a href="#{sid}">{stitle} ({len(mine)})</a>')
        blocks.append(f'<div class="pt-set" id="{sid}" data-set="{sid}"><h2>{stitle}</h2><p>{sub}</p></div>')
        blocks.extend(groups(mine, sid))
    body_html = f'''  <section class="page-hero guide-hero therapy-hero">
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
      <p class="pt-jump">{"".join(jump)}</p>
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
    h = h.replace("</body>", '<script src="/js/therapists.js?v=2"></script>\n</body>', 1)
    out = os.path.join(ROOT, "therapists", "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(h)
    print(f"built therapists page: {len(items)} protocols")
