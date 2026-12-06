#!/usr/bin/env python3
"""Builds /forms/index.html (unlisted, code screen) from note-request-body.html.

The worksheet runs only in the browser (js/note-request.js). The page loads
no analytics and no third-party scripts (fonts only), so nothing a patient types can leave
their device.
Run:  python3 _src/build_note_request.py
"""
import os, re
from build_guides import ROOT, shell, page

HERE = os.path.dirname(os.path.abspath(__file__))


def build():
    header, footer, _plaus = shell()
    body = open(os.path.join(HERE, "note-request-body.html")).read()
    html = page("en", "Patient Forms",
                "Forms provided by Dr. Kim's office.",
                "/forms/", "/forms/", body, header, footer, "")
    # English only for now: drop the hreflang pair.
    html = re.sub(r'<link rel="alternate" hreflang="[a-z]+"[^>]*>\n', "", html)
    # Unlisted: keep search engines out (also left out of the sitemap and robots allowed so the tag is seen).
    html = html.replace('<meta name="theme-color"', '<meta name="robots" content="noindex, nofollow, noarchive">\n<meta name="theme-color"', 1)
    html = re.sub(r'<meta property="og:[^>]*>\n', "", html)
    html = re.sub(r"<link rel=\"canonical\"[^>]*>\n", "", html)
    html = html.replace("</body>", '<script src="/js/note-request.js"></script>\n</body>', 1)
    out = os.path.join(ROOT, "forms", "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w").write(html)
    print("built", os.path.relpath(out, ROOT))


if __name__ == "__main__":
    build()
