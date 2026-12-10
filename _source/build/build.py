# -*- coding: utf-8 -*-
import os, re, sys, shutil
sys.path.insert(0, os.path.dirname(__file__))
import common
from common import render, DOMAIN, UPDATED_ISO
from pages1 import HOME, MPP, IZ, BULK
from pages2 import XMLP, QRP, JDG, PRIV, ABOUT

OUT = os.path.join(os.path.dirname(__file__), "..", "site-v2")
OUT = os.path.abspath(OUT)
MPP["content"] = MPP["content"].replace("&amp;%%()", "&amp;%()")
import extras
IZ["content"] += extras.IZ_EXTRA; QRP["content"] += extras.QR_EXTRA; JDG["content"] += extras.JDG_EXTRA
MPP["content"] += extras.MPP_EXTRA; XMLP["content"] += extras.XML_EXTRA; BULK["content"] += extras.BULK_EXTRA
import v3_tools as V, v3_pages as VP
HOME["content"] += V.HOME_EXTRA; HOME["faq"] = HOME["faq"] + V.HOME_FAQ
MPP["content"] += V.MPP_EXTRA; MPP["faq"] = MPP["faq"] + V.MPP_FAQ
IZ["content"] += V.IZ_EXTRA; IZ["faq"] = IZ["faq"] + V.IZ_FAQ
BULK["content"] += V.BULK_EXTRA; BULK["faq"] = BULK["faq"] + V.BULK_FAQ
XMLP["content"] += V.XML_EXTRA; XMLP["faq"] = XMLP["faq"] + V.XML_FAQ
QRP["content"] += V.QR_EXTRA; QRP["faq"] = QRP["faq"] + V.QR_FAQ
JDG["content"] += V.JDG_EXTRA
JDG["faq"] = [V.JDG_FAQ_REPLACE.get(q, (q, a)) for q, a in JDG["faq"]] + V.JDG_FAQ
ABOUT["content"] += '<p>Zobacz też: <a href="/kontakt/">Kontakt</a> · <a href="/regulamin/">Regulamin</a> · <a href="/polityka-prywatnosci/">Polityka prywatności</a> · <a href="/blog/">Blog</a>.</p>'
ABOUT["desc"] = "NumerKSeF to niezależny serwis z darmowymi narzędziami do numerów KSeF, przelewów MPP i faktur XML. Niezwiązany z MF. Nie stanowi porady podatkowej."

# --- Zasoby: minifikacja JS (terser) i CSS (csso) z build/assets-src; CSS wstawiany inline
import subprocess
subprocess.run(["node", os.path.join(os.path.dirname(__file__), "tools", "minify.js")], check=True)
_cssf = os.path.join(OUT, "assets", ".style.min.css")
common.INLINE_CSS = open(_cssf, encoding="utf-8").read().replace("</", "<\\/")
os.remove(_cssf)
for _f in ("style.css",):
    if os.path.exists(os.path.join(OUT, "assets", _f)):
        os.remove(os.path.join(OUT, "assets", _f))

# --- SEO 2026-11-13: tytuły i H1 dopasowane do najmocniejszych fraz z Google Autocomplete (work/seo/keywords.md)
HOME["title"] = "Numer KSeF w przelewie – sprawdź numer i tytuł przelewu"
HOME["h1"] = "Sprawdź numer KSeF i przygotuj tytuł przelewu"
MPP["title"] = "Numer KSeF w przelewie MPP – generator komunikatu"
MPP["h1"] = "Numer KSeF w przelewie MPP – generator komunikatu split payment"
XMLP["title"] = "Faktura XML KSeF – otwórz plik i skopiuj dane do przelewu"
XMLP["h1"] = "Faktura XML KSeF – otwórz plik i przygotuj przelew z numerem KSeF"
QRP["title"] = "Kod QR KSeF – jak sprawdzić fakturę i wygenerować KOD I"
QRP["h1"] = "Kod QR KSeF – jak sprawdzić fakturę i czy nie jest podróbką"
JDG["title"] = "KSeF JDG od kiedy? Sprawdź, co zmienia się w 2027"
JDG["h1"] = "KSeF dla JDG – od kiedy i co zmienia się 1 stycznia 2027?"
BULK["title"] = "Sprawdź wiele numerów KSeF naraz – lista, CSV, wyciąg"
IZ["title"] = "Identyfikator zbiorczy KSeF – sprawdź poprawność online"

# --- UX 2026-11-13: krótkie intro na telefonie (hero = H1 + jedna linia; pełne intro na ekranach ≥600px)
HOME["intro_m"] = "Wklej numer KSeF – od razu zobaczysz, czy jest poprawny."
MPP["intro_m"] = "Wpisz VAT, NIP i numer KSeF – dostaniesz gotowy komunikat MPP."
IZ["intro_m"] = "Wklej identyfikator zbiorczy – sprawdzimy budowę i sumę kontrolną."
BULK["intro_m"] = "Wklej listę, plik CSV lub wyciąg – sprawdzimy każdy numer."
XMLP["intro_m"] = "Wczytaj plik XML faktury – przygotujemy dane do przelewu."
QRP["intro_m"] = "Sprawdź link z kodu QR albo wygeneruj KOD I z pliku XML."
JDG["intro_m"] = "Odpowiedz na kilka pytań i zobacz listę zmian z datami."

# Blok powiązanych narzędzi i artykułów na każdej stronie (także prawnych)
PRIV["related"] = True; VP.KONTAKT["related"] = True; VP.REGULAMIN["related"] = True
# Blok „Powiązane artykuły” na dole stron
common.ARTICLES[:] = [("/blog/%s/" % p["slug"], p["h1"], p["desc"]) for p in VP.POSTS]
_A1, _A2, _A3 = ["/blog/%s/" % p["slug"] for p in VP.POSTS[:3]]
_B = {p["slug"]: "/blog/%s/" % p["slug"] for p in VP.POSTS}  # tytuł przelewu, gdzie znaleźć, identyfikator zbiorczy
common.ARTICLE_MAP.update({
    "/": [_A1, _A2, _A3], "/przelew-mpp-numer-ksef/": [_A1, _A3, _A2], "/identyfikator-zbiorczy-ksef/": [_A3, _A1, _A2],
    "/sprawdz-wiele-numerow-ksef/": [_A2, _A1, _A3], "/przelew-z-faktury-xml-ksef/": [_A2, _A1, _A3],
    "/kod-qr-ksef/": [_A2, _A1, _A3], "/ksef-od-2027-jdg/": [_A1, _A2, _A3],
})
# 2026-11-14: nowe posty z kalendarza w blokach „Powiązane artykuły”
_W, _Z, _S = _B["jak-wyglada-numer-ksef-przyklad"], _B["z-czego-sklada-sie-numer-ksef"], _B["jak-sprawdzic-czy-numer-ksef-jest-poprawny"]
common.ARTICLE_MAP.update({
    "/": [_S, _A1, _W], "/sprawdz-wiele-numerow-ksef/": [_S, _A2, _A1],
    _A2: [_W, _S, _A1], _A1: [_S, _A2, _A3], _A3: [_W, _A1, _A2],
    _W: [_Z, _S, _A2], _Z: [_S, _W, _A3], _S: [_Z, _W, _A1],
})

# 2026-11-15: posty #4-6
_M, _N, _K = _B["numer-ksef-w-przelewie-mpp"], _B["czy-numer-ksef-to-numer-faktury"], _B["numer-ksef-faktury-korygujacej"]
common.ARTICLE_MAP.update({
    "/przelew-mpp-numer-ksef/": [_M, _N, _A1], "/identyfikator-zbiorczy-ksef/": [_M, _K, _A3],
    "/": [_N, _K, _S], _W: [_N, _S, _A2], _Z: [_N, _S, _A3], _S: [_K, _Z, _W],
    _M: [_N, _K, _A1], _N: [_K, _M, _W], _K: [_N, _M, _A1],
})

# 2026-11-16: posty #7-9
_Za, _Ty, _Zn = _B["numer-ksef-faktury-zaliczkowej"], _B["czy-numer-ksef-musi-byc-w-tytule-przelewu"], _B["numer-ksef-ile-znakow"]
common.ARTICLE_MAP.update({
    "/przelew-mpp-numer-ksef/": [_M, _Ty, _Za], "/identyfikator-zbiorczy-ksef/": [_Ty, _Zn, _M],
    "/": [_Ty, _Zn, _N], _W: [_Zn, _N, _Ty], _Z: [_Zn, _N, _Ty], _S: [_Zn, _K, _Ty],
    _M: [_Ty, _Za, _N], _N: [_Zn, _K, _M], _K: [_Za, _N, _M],
    _Za: [_K, _Ty, _M], _Ty: [_M, _Zn, _Za], _Zn: [_Z, _S, _Ty],
})

# 2026-11-17: posty #10-12
_K10, _K11, _K12 = _B["przelew-za-kilka-faktur-ksef"], _B["jak-wygenerowac-identyfikator-zbiorczy-ksef"], _B["komunikat-przelewu-mpp-wzor"]
_K13, _K14, _K15 = _B["kod-qr-ksef-jak-sprawdzic-fakture"], _B["kod-qr-ksef-co-zawiera"], _B["czy-kod-qr-na-fakturze-ksef-jest-obowiazkowy"]
common.ARTICLE_MAP.update({
    "/kod-qr-ksef/": [_K13, _K14, _K15], _K13: [_K14, _K15, _S], _K14: [_K13, _K15, _Zn], _K15: [_K13, _K14, _Ty],
    "/przelew-mpp-numer-ksef/": [_K12, _Ty, _K10], "/identyfikator-zbiorczy-ksef/": [_K11, _K10, _Ty],
    "/sprawdz-wiele-numerow-ksef/": [_K10, _Zn, _S],
    _M: [_K12, _Ty, _Za], _Ty: [_K10, _M, _Zn], _Za: [_K12, _K, _M],
    _K10: [_K11, _K12, _Ty], _K11: [_K10, _K12, _Zn], _K12: [_M, _K10, _K11],
})

# 2026-11-19: posty #16-18
_K16, _K17, _K18 = _B["jak-otworzyc-plik-xml-ksef"], _B["dlaczego-numeru-ksef-nie-ma-w-xml"], _B["czy-numer-ksef-musi-byc-w-jpk"]
common.ARTICLE_MAP.update({
    "/przelew-z-faktury-xml-ksef/": [_K16, _K17, _S], "/sprawdz-wiele-numerow-ksef/": [_K18, _K10, _S],
    "/": [_K17, _K18, _Ty], _K16: [_K17, _K15, _K13], _K17: [_K16, _N, _K], _K18: [_K10, _Ty, _K16],
    _N: [_K17, _Zn, _K], _K15: [_K16, _K13, _K14], _K10: [_K18, _K11, _K12],
})

# 2026-11-20: posty #19-21
_K19, _K20, _K21 = _B["numer-ksef-w-kpir"], _B["czy-numer-ksef-to-nip"], _B["numer-ksef-blad-w-przelewie"]
common.ARTICLE_MAP.update({
    "/ksef-od-2027-jdg/": [_K19, _K20, _K21], "/": [_K20, _K21, _K18], "/sprawdz-wiele-numerow-ksef/": [_K19, _K21, _K18],
    _K19: [_K18, _K20, _K10], _K20: [_K19, _Zn, _W], _K21: [_Ty, _K12, _K20],
    _K18: [_K19, _Ty, _K16], _Ty: [_K21, _K10, _M],
})

# 2026-11-21: posty #22-24
_K22, _K23, _K24 = _B["przelew-faktury-ksef-2026-zaplata-2027"], _B["czy-jdg-bez-vat-podaje-numer-ksef"], _B["ksef-jdg-od-czego-zaczac"]
common.ARTICLE_MAP.update({
    "/ksef-od-2027-jdg/": [_K24, _K23, _K22], "/": [_K22, _K23, _K21], "/przelew-mpp-numer-ksef/": [_K22, _K12, _K4] if "_K4" in globals() else [_K22, _K12, _K21],
    _K22: [_K21, _K23, _Ty], _K23: [_K24, _K20, _K22], _K24: [_K23, _K19, _K16],
    _K20: [_K19, _K23, _W], _K21: [_Ty, _K12, _K22],
})

# 2026-11-22: posty #25-27
_K25, _K26, _K27 = _B["ksef-jdg-ryczalt"], _B["uzgadnianie-wyciagu-bankowego-numery-ksef"], _B["numer-ksef-na-paragonie-z-nip"]
common.ARTICLE_MAP.update({
    _K25: [_K24, _K23, _K19], _K26: [_K12, _K10, _K11], _K27: [_Ty, _K13, _K16],
})
common.ARTICLE_MAP["/ksef-od-2027-jdg/"] = [_K25, _K27, _K24]
common.ARTICLE_MAP["/sprawdz-wiele-numerow-ksef/"] = [_K26] + [x for x in common.ARTICLE_MAP.get("/sprawdz-wiele-numerow-ksef/", [])][:2]

# 2026-11-23: posty #28-30
_K28, _K29, _K30 = _B["wizualizacja-faktury-ksef-jak-wyglada"], _B["faktura-ksef-xml-przyklad"], _B["split-payment-kilka-faktur-ksef"]
common.ARTICLE_MAP.update({
    _K28: [_K27, _K13, _K16], _K29: [_K28, _K12, _K26], _K30: [_K12, _K10, _K29],
})
common.ARTICLE_MAP["/kod-qr-ksef/"] = [_K28] + [x for x in common.ARTICLE_MAP.get("/kod-qr-ksef/", [])][:2]
common.ARTICLE_MAP["/przelew-z-faktury-xml-ksef/"] = [_K29] + [x for x in common.ARTICLE_MAP.get("/przelew-z-faktury-xml-ksef/", [])][:2]
common.ARTICLE_MAP["/przelew-mpp-numer-ksef/"] = [_K30] + [x for x in common.ARTICLE_MAP.get("/przelew-mpp-numer-ksef/", [])][:2]

# 2026-11-24: post #31 (przeniesione tutaj 2026-11-25: wcześniej stało po zapisaniu stron i nie działało)
_K31 = _B["blad-przepisania-numeru-ksef"]
common.ARTICLE_MAP[_K31] = [_S, _W, _K12]
common.ARTICLE_MAP["/sprawdz-wiele-numerow-ksef/"] = [_K31] + [x for x in common.ARTICLE_MAP.get("/sprawdz-wiele-numerow-ksef/", []) if x != _K31][:2]
common.ARTICLE_MAP[_K21] = [_K31] + [x for x in common.ARTICLE_MAP.get(_K21, []) if x != _K31][:2]
common.ARTICLE_MAP[_S] = [_K31] + [x for x in common.ARTICLE_MAP.get(_S, []) if x != _K31][:2]

# 2026-11-25: post #32
_K32 = _B["data-w-numerze-ksef-co-oznacza"]
common.ARTICLE_MAP[_K32] = [_S, _W, _K31]
common.ARTICLE_MAP[_W] = [_K32] + [x for x in common.ARTICLE_MAP.get(_W, []) if x != _K32][:2]
common.ARTICLE_MAP[_Z] = [_K32] + [x for x in common.ARTICLE_MAP.get(_Z, []) if x != _K32][:2]

# 2026-11-26: post #33
_K33 = _B["suma-kontrolna-crc8-numer-ksef"]
common.ARTICLE_MAP[_K33] = [_S, _K31, _Z]
common.ARTICLE_MAP[_S] = [_K33] + [x for x in common.ARTICLE_MAP.get(_S, []) if x != _K33][:2]
common.ARTICLE_MAP[_K31] = [_K33] + [x for x in common.ARTICLE_MAP.get(_K31, []) if x != _K33][:2]
common.ARTICLE_MAP["/"] = [_K33] + [x for x in common.ARTICLE_MAP.get("/", []) if x != _K33][:2]

# 2026-11-27: post #34
_K34 = _B["nip-w-numerze-ksef-jak-sprawdzic"]
_NIP = _B["czy-numer-ksef-to-nip"]
common.ARTICLE_MAP[_K34] = [_NIP, _K33, _K31]
common.ARTICLE_MAP[_NIP] = [_K34] + [x for x in common.ARTICLE_MAP.get(_NIP, []) if x != _K34][:2]
common.ARTICLE_MAP[_K33] = [_K34] + [x for x in common.ARTICLE_MAP.get(_K33, []) if x != _K34][:2]
common.ARTICLE_MAP["/"] = [_K34] + [x for x in common.ARTICLE_MAP.get("/", []) if x != _K34][:2]

# 2026-12-09: post #37
_K37 = _B["czy-numer-ksef-jest-unikalny"]
_NF = _B["czy-numer-ksef-to-numer-faktury"]
common.ARTICLE_MAP[_K37] = [_NF, _K34, _K33]
common.ARTICLE_MAP[_NF] = [_K37] + [x for x in common.ARTICLE_MAP.get(_NF, []) if x != _K37][:2]
common.ARTICLE_MAP[_K34] = [_K37] + [x for x in common.ARTICLE_MAP.get(_K34, []) if x != _K37][:2]

# 2026-12-10: post #38
_K38 = _B["identyfikator-zbiorczy-ksef-limity-i-zasady"]
_IZ = _B["identyfikator-zbiorczy-ksef-co-to-jest"]
_GEN = _B["jak-wygenerowac-identyfikator-zbiorczy-ksef"]
common.ARTICLE_MAP[_K38] = [_IZ, _GEN, _K37]
common.ARTICLE_MAP[_IZ] = [_K38] + [x for x in common.ARTICLE_MAP.get(_IZ, []) if x != _K38][:2]
common.ARTICLE_MAP[_GEN] = [_K38] + [x for x in common.ARTICLE_MAP.get(_GEN, []) if x != _K38][:2]

# 2026-11-28: post #35
_K35 = _B["kto-nadaje-numer-ksef"]
_DZ = _B["z-czego-sklada-sie-numer-ksef"]
common.ARTICLE_MAP[_K35] = [_DZ, _NIP, _K33]
common.ARTICLE_MAP[_DZ] = [_K35] + [x for x in common.ARTICLE_MAP.get(_DZ, []) if x != _K35][:2]
common.ARTICLE_MAP[_NIP] = [_K35] + [x for x in common.ARTICLE_MAP.get(_NIP, []) if x != _K35][:2]
common.ARTICLE_MAP["/"] = [_K35] + [x for x in common.ARTICLE_MAP.get("/", []) if x != _K35][:2]

# 2026-12-08: post #36
_K36 = _B["mala-litera-o-zamiast-zera-numer-ksef"]
_ILE = _B["numer-ksef-ile-znakow"]
common.ARTICLE_MAP[_K36] = [_K31, _ILE, _K33]
common.ARTICLE_MAP[_ILE] = [_K36] + [x for x in common.ARTICLE_MAP.get(_ILE, []) if x != _K36][:2]
common.ARTICLE_MAP[_K31] = [_K36] + [x for x in common.ARTICLE_MAP.get(_K31, []) if x != _K36][:2]
common.ARTICLE_MAP["/"] = [_K36] + [x for x in common.ARTICLE_MAP.get("/", []) if x != _K36][:2]

import seo1207  # GSC 07.12.2026: tytuł wpisu o numerze KSeF w przelewie + bloki linków do poradników (indeksowanie)
# >>> NOWE bloki ARTICLE_MAP dodawaj POWYŻEJ tej linii: poniżej strony są już renderowane i zapisywane. <<<
PAGES = [
    ("/", HOME), ("/przelew-mpp-numer-ksef/", MPP), ("/identyfikator-zbiorczy-ksef/", IZ),
    ("/sprawdz-wiele-numerow-ksef/", BULK), ("/przelew-z-faktury-xml-ksef/", XMLP), ("/kod-qr-ksef/", QRP),
    ("/ksef-od-2027-jdg/", JDG), ("/polityka-prywatnosci/", PRIV), ("/o-serwisie/", ABOUT),
    ("/kontakt/", VP.KONTAKT), ("/regulamin/", VP.REGULAMIN), ("/blog/", VP.blog_index()),
]
for _p in VP.POSTS:
    _page, _url = VP.post_page(_p)
    PAGES.append((_url, _page))

def write(rel, content):
    p = os.path.join(OUT, rel.lstrip("/"))
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(content)

for path, page in PAGES:
    write(path + "index.html" if path.endswith("/") else path, render(page, path))

NF = dict(
    title="Nie znaleziono strony (404) – NumerKSeF",
    desc="Ta strona nie istnieje. Przejdź do darmowych narzędzi KSeF: walidator numeru, przelew MPP, identyfikator zbiorczy i kod QR.",
    app=False, trust=False, noindex=True,
    h1="Nie znaleziono strony",
    intro="Adres mógł się zmienić albo zawiera literówkę. Wybierz jedno z narzędzi poniżej.",
    trail=[("Strona główna", "/"), ("Błąd 404", "/404.html")],
    content='<p><a class="btn" href="/">Przejdź do walidatora numeru KSeF</a></p>',
)
write("/404.html", render(NF, "/404.html"))

# lastmod: nowa data tylko dla stron, które zmieniły się względem wdrożonej kopii (repo/)
import re as _re, datetime as _dt
REPO = os.path.abspath(os.path.join(OUT, "..", "repo"))
_old = {}
try:
    for _loc, _lm in _re.findall(r"<loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>", open(os.path.join(REPO, "sitemap.xml"), encoding="utf-8").read()):
        if re.match(r"^\d{4}-\d{2}-\d{2}", _lm or ""):
            _old[_loc.replace(DOMAIN, "")] = _lm
except OSError:
    pass
NOW = (os.environ.get("NUMERKSEF_LASTMOD") if re.match(r"^\d{4}-\d{2}-\d{2}", os.environ.get("NUMERKSEF_LASTMOD") or "") else None) or _dt.datetime.now(_dt.timezone(_dt.timedelta(hours=5))).replace(microsecond=0).isoformat()
def lastmod(u):
    newf = os.path.join(OUT, u.lstrip("/"), "index.html")
    oldf = os.path.join(REPO, u.lstrip("/"), "index.html")
    try:
        if u in _old and open(newf, encoding="utf-8").read() == open(oldf, encoding="utf-8").read():
            return _old[u]
    except OSError:
        pass
    return NOW

urls = [p for p, _ in PAGES]
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in urls:
    pr = "1.0" if u == "/" else ("0.3" if u in ("/polityka-prywatnosci/", "/o-serwisie/", "/kontakt/", "/regulamin/") else ("0.6" if u.startswith("/blog/") else "0.8"))
    sm.append("  <url><loc>%s%s</loc><lastmod>%s</lastmod><priority>%s</priority></url>" % (DOMAIN, u, lastmod(u), pr))
sm.append("</urlset>\n")
write("/sitemap.xml", "\n".join(sm))
# Wyszukiwarki i roboty AI wymienione wprost (jedna grupa, te same reguły)
_BOTS = ["*", "Googlebot", "Bingbot", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "PerplexityBot", "Google-Extended", "CCBot"]
write("/robots.txt", "".join("User-agent: %s\n" % b for b in _BOTS) + "Allow: /\nDisallow: /_source/\n\nSitemap: %s/sitemap.xml\n" % DOMAIN)
# /llms.txt (format llmstxt.org): czym jest serwis i jego główne strony – dla asystentów AI
_ll = ["# %s" % common.SITE, "", "> Niezależny serwis z darmowymi narzędziami do numerów KSeF (Krajowy System e-Faktur): walidator numeru KSeF (CRC-8, NIP, data), "
       "tytuł przelewu i komunikat MPP z numerem KSeF, identyfikator zbiorczy, masowa weryfikacja, przelew z faktury XML FA(3) i kod QR KSeF. "
       "Wszystko działa w przeglądarce, bez rejestracji. Niezwiązany z Ministerstwem Finansów; treści informacyjne, nie porada podatkowa.", "", "## Narzędzia", ""]
for _u, _p in PAGES:
    if _p.get("app", True) and not _p.get("article"):
        _ll.append("- [%s](%s%s): %s" % (_p["title"], DOMAIN, _u, _p["desc"]))
_ll += ["", "## Poradniki", ""]
for _u, _p in PAGES:
    if _p.get("article"):
        _ll.append("- [%s](%s%s): %s" % (_p["title"], DOMAIN, _u, _p["desc"]))
_ll += ["", "## Serwis", ""]
for _u, _p in PAGES:
    if not _p.get("article") and not _p.get("app", True):
        _ll.append("- [%s](%s%s): %s" % (_p["title"], DOMAIN, _u, _p["desc"]))
write("/llms.txt", "\n".join(_ll) + "\n")
# Kontrola linkowania: każdy artykuł musi mieć >= 2 linki wewnętrzne z innych stron
_inb = {u: 0 for u, _ in PAGES}
for _u, _ in PAGES:
    _h = open(os.path.join(OUT, _u.lstrip("/"), "index.html"), encoding="utf-8").read()
    for _t in set(_re.findall(r'href="(/[^"#?]*)"', _h)):
        if _t in _inb and _t != _u:
            _inb[_t] += 1
_weak = [(u, n) for u, n in _inb.items() if n < 2 and u != "/"]
print("weak inbound (<2):", _weak)

FAV = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="8" fill="#1747c9"/>'
       '<path d="M9 9h3v6.2L17.6 9h3.7l-6 6.6L21.6 23h-3.8l-4.6-5.4-1.2 1.3V23H9z" fill="#fff"/>'
       '<circle cx="24.5" cy="24.5" r="4.5" fill="#22c55e" stroke="#fff" stroke-width="1.5"/>'
       '<path d="M22.4 24.6l1.4 1.4 2.7-2.8" fill="none" stroke="#fff" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>\n')
write("/favicon.svg", FAV)
write("/site.webmanifest", """{
  "name": "Numer KSeF – darmowe narzędzia",
  "short_name": "NumerKSeF",
  "description": "Darmowe narzędzia KSeF: walidator numeru, przelew MPP, identyfikator zbiorczy, faktura XML, kod QR.",
  "lang": "pl",
  "start_url": "/",
  "scope": "/",
  "display": "standalone",
  "background_color": "#f6f8fb",
  "theme_color": "#1747c9",
  "icons": [{ "src": "/favicon.svg", "sizes": "any", "type": "image/svg+xml", "purpose": "any" },
            { "src": "/assets/logo-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any" }]
}
""")
shutil.copy(os.path.join(OUT, "..", "repo", "CNAME"), os.path.join(OUT, "CNAME"))
write("/.nojekyll", "")
# IndexNow: plik klucza w katalogu głównym
write("/%s.txt" % common.INDEXNOW_KEY, common.INDEXNOW_KEY)
# Obraz OG 1200x630 i logo 512 – generowane lokalnie (PIL)
import og_image
og_image.og(os.path.join(OUT, "assets", "og-numerksef.png"))
og_image.logo(os.path.join(OUT, "assets", "logo-512.png"))
# Favicon PNG/ICO (Google: wielokrotność 48 px) – z logo 512
import subprocess
_l = os.path.join(OUT, "assets", "logo-512.png")
subprocess.run(["convert", _l, "-resize", "96x96", os.path.join(OUT, "assets", "favicon-96.png")], check=True)
subprocess.run(["convert", _l, "-define", "icon:auto-resize=48,32,16", os.path.join(OUT, "favicon.ico")], check=True)
print("built", OUT)

