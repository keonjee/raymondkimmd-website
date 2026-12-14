#!/usr/bin/env python3
"""Copies the protocol part of Dr. Kim's OT Rx dotphrases into _src/therapists/*.txt.

Only the orthosis, frequency and PROTOCOL blocks are taken: no patient fields.
Re-run after a dotphrase changes, then run build_guides.py.
Files in _src/therapists without a line in LIST are written by hand and left alone.
"""
import glob, os, re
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
    ("boutonniere-chronic-cincy", "boutonniere-chronic", "tendon", "Boutonniere, Chronic (Over 3 Weeks)", "Nonoperative", 29),
    ("extensor-zone2-cincy", "extensor-zone-2", "tendon", "Extensor Tendon Repair, Zone II", "Post-op", 30),
    ("extensor-zone7-8-cincy", "extensor-zone-7-8", "tendon", "Extensor Tendon Repair, Zones VII-VIII", "Post-op", 31),
    ("thumb-extensor-t1-t2-bwh", "thumb-extensor-zone-1-2", "tendon", "Thumb Extensor Injury or Repair, Zones I-II (Mallet Thumb)", "Post-op or nonoperative", 32),
    ("proximal-phalanx-closed-cincy", "proximal-phalanx-closed", "fracture", "Proximal Phalanx Fracture, Closed Treatment", "Nonoperative", 23),
    ("pip-dorsal-fx-dislocation-cincy", "pip-dorsal-fracture-dislocation", "fracture", "PIP Dorsal Fracture-Dislocation, Stable", "Nonoperative", 26),
    ("pip-volar-fx-dislocation-cincy", "pip-volar-fracture-dislocation", "fracture", "PIP Volar Fracture-Dislocation", "Per prescription", 27),
    ("hemi-hamate-arthroplasty-cincy", "hemi-hamate", "fracture", "Hemi-Hamate Arthroplasty (PIP)", "Post-op", 28),
    ("carpal-tunnel-conservative-cincy", "carpal-tunnel-nonoperative", "nerve", "Carpal Tunnel Syndrome", "Nonoperative", 14),
    ("cubital-tunnel-conservative-cincy", "cubital-tunnel-nonoperative", "nerve", "Cubital Tunnel Syndrome", "Nonoperative", 15),
    ("camitz-transfer-cincy", "camitz-transfer", "nerve", "Camitz Transfer (Palmaris Longus to APB)", "Post-op", 16),
    ("fingertip-amputation-*", "fingertip-amputation", "soft", "Fingertip or Partial Finger Amputation", "Post-op", 14),
    ("fingertip-secondary-intention", "fingertip-secondary-intention", "soft", "Fingertip Injury Healing by Secondary Intention", "Post-op", 15),
    ("elbow-orif-bwh", "elbow-orif", "elbow", "Elbow Fracture ORIF (Radial Head or Olecranon)", "Post-op", 20),
    ("medial-epicondylectomy-cincy", "medial-epicondylectomy", "elbow", "Medial Epicondylectomy", "Post-op", 21),
    ("lateral-epicondylitis-cincy", "lateral-epicondylitis", "elbow", "Lateral Epicondylitis (Tennis Elbow)", "Nonoperative", 22),
    ("medial-epicondylitis-cincy", "medial-epicondylitis", "elbow", "Medial Epicondylitis (Golfer's Elbow)", "Nonoperative", 23),
]


# Shown on the page instead of the dotphrase's own protocol name. Sources are listed in the dotphrases folder.
NAMES = {"fingertip-amputation": "Partial Finger Removal",
         "fingertip-secondary-intention": "Fingertip Secondary Intention Healing (adapted in part from published semi-occlusive dressing studies)"}


def wild(s):
    """*** [a / b] in a dotphrase is a choice made on the prescription."""
    s = re.sub(r"\*\*\* \((\d+-\d+)\)", r"\1", s)  # "*** (20-30) degrees": the range stays, the exact number is on the prescription
    s = s.replace("limit *** lbs", "limit per prescription").replace(" *** [or ", ", or *** [")
    s = re.sub(r"\*\*\* \[([^\]]+)\]", lambda m: " or ".join(x.strip() for x in m.group(1).split(" / ")) + " (per prescription)", s)
    assert "***" not in s and "@" not in s and "{" not in s, s
    return s


def main():
    for f, slug, group, title, kind, order in LIST:
        block = open(glob.glob(os.path.join(SRC, f"ot-rx-{f}.md"))[0], encoding="utf-8").read().split("```")[1]
        get = lambda k: re.search(rf"^{re.escape(k)}: (.+)$", block, re.M).group(1)
        name, body = re.search(r"^PROTOCOL: (.+?)\n(.*?)\n+Please do not hesitate", block, re.S | re.M).groups()
        if slug in NAMES:
            name = NAMES[slug]
        out = (f"title: {title}\ngroup: {group}\norder: {order}\nkind: {kind}\nprotocol: {name}\n"
               f"orthosis: {wild(get('Splint / Orthosis'))}\nfrequency: {wild(get('Frequency / Duration'))}\n---\n{wild(body).strip()}\n")
        open(os.path.join(OUT, slug + ".txt"), "w", encoding="utf-8").write(out)
    print("imported", len(LIST))


if __name__ == "__main__":
    main()
