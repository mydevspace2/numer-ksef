# -*- coding: utf-8 -*-
"""Search Console (07.12.2026): 8 stron zaindeksowanych, 41 „Wykryta – obecnie nie zindeksowana” (blog, /blog/, strony prawne, XML).
Zapytania: „numer ksef w przelewie” (24 wyśw., poz. 85,4) -> /blog/jak-wpisac-numer-ksef-w-tytule-przelewu/.
Zmiany: (1) tytuł, sekcja i FAQ wpisu o numerze KSeF w przelewie; (2) bloki linków z zaindeksowanych stron (strona główna + narzędzia)
do tematycznych poradników, żeby Google szybciej odkrył i ocenił wpisy z kolejki „Wykryta”; (3) 6 zamiast 3 powiązanych artykułów (common.related_articles).
Treść bez nowych danych: wszystkie fakty pochodzą z istniejących wpisów i ich źródeł (MF, ustawa o VAT art. 108g).
"""
import common
import v3_pages as VP
from pages1 import HOME, MPP, IZ, BULK
from pages2 import XMLP, QRP, JDG

BY = {p["slug"]: p for p in VP.POSTS}

# ---------------------------------------------------------------- 1. wpis „numer KSeF w przelewie”
P1 = BY["jak-wpisac-numer-ksef-w-tytule-przelewu"]
P1["title"] = "Numer KSeF w przelewie: jak wpisać go w tytule? Wzory 2027"
P1["desc"] = "Numer KSeF w przelewie od 1 stycznia 2027 r.: jak wpisać go w tytule przelewu przy jednej i kilku fakturach, z identyfikatorem zbiorczym i w MPP. Wzory."
P1["content"] = P1["content"].replace('<h2 id="kogo-dotyczy">', """<h2 id="w-skrocie">Numer KSeF w przelewie – w skrócie</h2>
<ul>
<li><strong>Od kiedy:</strong> od 1 stycznia 2027 r. (art. 108g ustawy o VAT).</li>
<li><strong>Gdzie:</strong> w tytule przelewu albo w polu <code>/INV/</code> komunikatu MPP.</li>
<li><strong>Jak:</strong> cały numer (35 znaków), skopiowany, na początku tytułu; przy 4+ fakturach – identyfikator zbiorczy.</li>
</ul>
<h2 id="kogo-dotyczy">""", 1)
P1["faq"] = (P1.get("faq") or []) + [
    ("Od kiedy trzeba podawać numer KSeF w przelewie?", "Od 1 stycznia 2027 r. Do końca 2026 r. Ministerstwo Finansów odroczyło obowiązek podawania numeru KSeF przy płatnościach między czynnymi podatnikami VAT, także w MPP."),
    ("Gdzie wpisać numer KSeF w przelewie?", "W tytule zwykłego przelewu (najlepiej na początku), a w przelewie MPP w polu /INV/ komunikatu, które ma dokładnie 35 znaków – tyle, ile numer KSeF."),
    ("Ile numerów KSeF zmieści się w jednym przelewie?", "Trzy – 3 × 35 znaków z separatorami mieści się w limicie 140 znaków tytułu. Przy czterech i więcej fakturach jednego sprzedawcy użyj identyfikatora zbiorczego."),
    ("Czy zamiast numeru KSeF mogę wpisać numer faktury?", "Nie. Własny numer faktury (np. FV/12/2027) może być tylko dodatkiem w tytule; obowiązkowy jest numer KSeF albo identyfikator zbiorczy."),
]

# ---------------------------------------------------------------- 2. bloki linków z zaindeksowanych stron
GROUPS = {
    "przelew": ("Poradniki: numer KSeF w przelewie", ["czy-numer-ksef-musi-byc-w-tytule-przelewu", "numer-ksef-w-przelewie-mpp", "komunikat-przelewu-mpp-wzor",
                "przelew-za-kilka-faktur-ksef", "split-payment-kilka-faktur-ksef", "numer-ksef-blad-w-przelewie", "przelew-faktury-ksef-2026-zaplata-2027",
                "uzgadnianie-wyciagu-bankowego-numery-ksef"]),
    "numer": ("Poradniki: jak zbudowany jest numer KSeF", ["jak-wyglada-numer-ksef-przyklad", "z-czego-sklada-sie-numer-ksef", "numer-ksef-ile-znakow",
              "suma-kontrolna-crc8-numer-ksef", "data-w-numerze-ksef-co-oznacza", "nip-w-numerze-ksef-jak-sprawdzic", "czy-numer-ksef-to-nip",
              "czy-numer-ksef-to-numer-faktury", "jak-sprawdzic-czy-numer-ksef-jest-poprawny", "blad-przepisania-numeru-ksef", "kto-nadaje-numer-ksef"]),
    "iz": ("Poradniki: identyfikator zbiorczy", ["identyfikator-zbiorczy-ksef-co-to-jest", "jak-wygenerowac-identyfikator-zbiorczy-ksef", "przelew-za-kilka-faktur-ksef",
           "split-payment-kilka-faktur-ksef"]),
    "qr": ("Poradniki: kod QR i wizualizacja faktury", ["kod-qr-ksef-co-zawiera", "kod-qr-ksef-jak-sprawdzic-fakture", "czy-kod-qr-na-fakturze-ksef-jest-obowiazkowy",
           "wizualizacja-faktury-ksef-jak-wyglada"]),
    "xml": ("Poradniki: plik XML faktury KSeF", ["faktura-ksef-xml-przyklad", "jak-otworzyc-plik-xml-ksef", "dlaczego-numeru-ksef-nie-ma-w-xml",
            "numer-ksef-faktury-korygujacej", "numer-ksef-faktury-zaliczkowej"]),
    "jdg": ("Poradniki dla JDG", ["ksef-jdg-od-czego-zaczac", "ksef-jdg-ryczalt", "czy-jdg-bez-vat-podaje-numer-ksef", "numer-ksef-na-paragonie-z-nip",
            "numer-ksef-w-kpir", "czy-numer-ksef-musi-byc-w-jpk"]),
}


def block(key, hid):
    title, slugs = GROUPS[key]
    cards = "".join('<a href="/blog/%s/"><strong>%s</strong><span>%s</span></a>' % (s, common.e(BY[s]["h1"]), common.e(BY[s]["desc"])) for s in slugs if s in BY)
    return '<h2 id="%s">%s</h2><div class="hub">%s</div>' % (hid, common.e(title), cards)


HOME["content"] = HOME["content"] + block("przelew", "poradniki-przelew") + block("numer", "poradniki-numer")
MPP["content"] = MPP["content"] + block("przelew", "poradniki-przelew")
IZ["content"] = IZ["content"] + block("iz", "poradniki-iz") + block("przelew", "poradniki-przelew")
BULK["content"] = BULK["content"] + block("numer", "poradniki-numer")
QRP["content"] = QRP["content"] + block("qr", "poradniki-qr")
XMLP["content"] = XMLP["content"] + block("xml", "poradniki-xml")
JDG["content"] = JDG["content"] + block("jdg", "poradniki-jdg")
# wpis „gdzie znaleźć numer KSeF” jest zaindeksowany: dorzucamy z niego linki do wpisów o budowie numeru
_G = BY["gdzie-znalezc-numer-ksef-faktury"]
_G["content"] = _G["content"] + block("numer", "poradniki-numer")
P1["content"] = P1["content"] + block("przelew", "poradniki-przelew")
