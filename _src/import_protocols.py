#!/usr/bin/env python3
"""Copies the protocol part of Dr. Kim's OT Rx dotphrases into _src/therapists/*.txt.

Only the orthosis, frequency and PROTOCOL blocks are taken: no patient fields.
Re-run after a dotphrase changes, then run build_guides.py.
Files in _src/therapists without a line in LIST are written by hand and left alone.
"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "..", "template-library", "dotphrases")
OUT = os.path.join(HERE, "therapists")

# UVA Health guidelines are the base set (written by hand in _src/therapists). These fill the gaps UVA does not cover.
# dotphrase file, page slug, group, title, Post-op or Nonoperative, order in group
LIST = [
    ("boutonniere-immobilization-bwh", "boutonniere", "tendon", "Boutonniere, Closed (Extensor Zone III)", "Nonoperative", 27),
    ("sagittal-band-bwh", "sagittal-band", "tendon", "Sagittal Band Injury, Closed", "Nonoperative", 28),
    ("epl-repair-cincy", "epl-repair", "tendon", "Extensor Pollicis Longus (EPL) Repair", "Post-op", 14),
    ("metacarpal-orif-cincy", "metacarpal-orif", "fracture", "Metacarpal Fracture ORIF", "Post-op", 20),
    ("metacarpal-crpp-cincy", "metacarpal-pinning", "fracture", "Metacarpal Fracture, Percutaneous Pinning", "Post-op", 21),
    ("metacarpal-fx-closed-cincy", "metacarpal-closed", "fracture", "Metacarpal Fracture, Closed Treatment", "Nonoperative", 22),
    ("proximal-phalanx-postop-cincy", "proximal-phalanx", "fracture", "Proximal Phalanx Fracture, ORIF or Pinning", "Post-op", 23),
    ("phalanx-im-screw-cincy", "phalanx-im-screw", "fracture", "Phalanx Fracture, Intramedullary Screw", "Post-op", 24),
    ("pip-volar-plate", "pip-volar-plate", "fracture", "PIP Volar Plate Injury, Stable", "Nonoperative", 25),
    ("dorsal-wrist-ganglion-cincy", "dorsal-ganglion", "soft", "Dorsal Wrist Ganglion Excision", "Post-op", 13),
]


def wild(s):
    """*** [a / b] in a dotphrase is a choice made on the prescription."""
    s = re.sub(r"\*\*\* \[([^\]]+)\]", lambda m: " or ".join(x.strip() for x in m.group(1).split(" / ")) + " (per prescription)", s)
    assert "***" not in s and "@" not in s and "{" not in s, s
    return s


def main():
    for f, slug, group, title, kind, order in LIST:
        block = open(os.path.join(SRC, f"ot-rx-{f}.md"), encoding="utf-8").read().split("```")[1]
        get = lambda k: re.search(rf"^{re.escape(k)}: (.+)$", block, re.M).group(1)
        name, body = re.search(r"^PROTOCOL: (.+?)\n(.*?)\n+Please do not hesitate", block, re.S | re.M).groups()
        out = (f"title: {title}\ngroup: {group}\norder: {order}\nkind: {kind}\nprotocol: {name}\n"
               f"orthosis: {wild(get('Splint / Orthosis'))}\nfrequency: {wild(get('Frequency / Duration'))}\n---\n{wild(body).strip()}\n")
        open(os.path.join(OUT, slug + ".txt"), "w", encoding="utf-8").write(out)
    print("imported", len(LIST))


if __name__ == "__main__":
    main()
