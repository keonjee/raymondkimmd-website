"""Top-bar language switch shared by every page: EN with the US flag, 한국어 with the Korean flag.
Flag drawings are the public-domain Wikimedia Commons SVGs (Flag_of_the_United_States.svg, Flag_of_South_Korea.svg)."""

US_FLAG = '<svg class="flag flag-us" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 7410 3900"><path d="M0,0h7410v3900H0" fill="#b31942"/><path d="M0,450H7410m0,600H0m0,600H7410m0,600H0m0,600H7410m0,600H0" stroke="#FFF" stroke-width="300"/><path d="M0,0h2964v2100H0" fill="#0a3161"/><g fill="#FFF"><g id="us-s18"><g id="us-s9"><g id="us-s5"><g id="us-s4"><path id="us-s" d="M247,90 317.534230,307.082039 132.873218,172.917961H361.126782L176.465770,307.082039z"/><use href="#us-s" y="420"/><use href="#us-s" y="840"/><use href="#us-s" y="1260"/></g><use href="#us-s" y="1680"/></g><use href="#us-s4" x="247" y="210"/></g><use href="#us-s9" x="494"/></g><use href="#us-s18" x="988"/><use href="#us-s9" x="1976"/><use href="#us-s5" x="2470"/></g></svg>'
KR_FLAG = '<svg class="flag flag-kr" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" viewBox="-72 -48 144 96"><path fill="#fff" d="M-72-48v96H72v-96z"/><g stroke="#000" stroke-width="4"><path transform="rotate(33.69006752598)" d="M-50-12v24m6 0v-24m6 0v24m76 0V1m0-2v-11m6 0v11m0 2v11m6 0V1m0-2v-11"/><path transform="rotate(-33.69006752598)" d="M-50-12v24m6 0V1m0-2v-11m6 0v24m76 0V1m0-2v-11m6 0v24m6 0V1m0-2v-11"/></g><g transform="rotate(33.69006752598)"><path fill="#cd2e3a" d="M12 0a18 18 0 11-36 0 24 24 0 1148 0"/><path fill="#0047a0" d="M-24 0a24 24 0 1048 0A12 12 0 100 0a12 12 0 11-24 0"/></g></svg>'


def lang_pick(en_href, ko_href, current):
    """current is "en", "ko", or anything else (Spanish pages: neither button is marked current)."""
    def btn(l, href, flag, label, aria):
        cur = ' aria-current="true"' if l == current else ""
        return f'<a class="lp" href="{href}" hreflang="{l}" lang="{l}" aria-label="{aria}"{cur}>{flag}<span>{label}</span></a>'
    return ('<div class="lang-pick">' + btn("en", en_href, US_FLAG, "EN", "English")
            + btn("ko", ko_href, KR_FLAG, "한국어", "한국어") + "</div>")
