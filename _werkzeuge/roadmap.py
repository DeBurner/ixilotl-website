"""Baut roadmap/index.html (DE) und en/roadmap/index.html (EN) aus denselben Daten.
Aufruf: python _werkzeuge/roadmap.py   (im Hauptordner der Website)"""
import sys
from pathlib import Path
from html import escape as e

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent.parent

# Reihenfolge der Halte: (id, Seite der Karte, Zustand, Linienfarbe)
HALTE = [
    ("v08", "links", "fertig", "dunkel"),
    ("v09", "rechts", "fertig", "dunkel"),
    ("v091", "links", "jetzt", "dunkel"),
    ("arbeit", "rechts", "arbeit", "dunkel"),
    ("ixi", "links", "geplant", "hell"),
    ("tiefsee", "rechts", "geplant", "hell"),
    ("album", "links", "geplant", "hell"),
]
# Kleine Änderungen, lose neben den Halten (Seite gegenüber der Karte)
LOSE = {
    "ixi": ["m_ueber", "m_neu"],
    "tiefsee": ["design", "menue"],
    "album": ["tiere", "shop"],
}

T = {
    "de": dict(
        lang="de", titel="Kommende Updates – Ixilotl",
        desc="Kommende Updates für Ixilotl: was seit Version 0.8 neu dazugekommen ist und was bis zur 1.0 kommt: die Tiefsee, das Sammelalbum und ein animierter Ixi.",
        pfad="../", canon="https://ixilotl.de/roadmap/", alt_lang="en", alt_href="../en/roadmap/", alt_text="English",
        skip="Zum Inhalt", play="Bei Google Play laden", zurueck="&larr; Zurück zu ixilotl.de",
        h1="Kommende Updates", eyebrow="Roadmap",
        lead="Ixilotl bekommt regelmäßig Updates. Besitzer der Vollversion erhalten alles davon ohne Aufpreis.",
        hinweis="Die bunten Schilder am Rand sind die kleineren Änderungen, die nebenbei kommen.",
        stand="Vergangenes ist mit Datum eingetragen. Alles, was noch kommt, ist geplant, aber weder zeitlich noch inhaltlich zugesagt. Stand: 11. Dezember 2026",
        neu="Neu in dieser Version", jetzt="Du bist hier", geplant="Geplant, vor 1.0",
        ziel_h="Version 1.0", ziel_t="Das Ziel: ein rundes Ixilotl mit Tiefsee, Sammelalbum und lebendigem Ixi.",
        wuensche="Wünsche und Ideen", wuensche_t='Was fehlt Ihnen oder Ihrem Kind? Schreiben Sie uns an <a href="mailto:support@ixilotl.de">support@ixilotl.de</a>.',
        fuss='<a href="../impressum/">Impressum</a><a href="../datenschutz/">Datenschutz</a><a href="../tester-dankeschoen/">Tester-Dankeschön</a><a href="../widerruf/">Widerruf</a>',
        halte=dict(
            v08=dict(ver="0.8", datum="November 2026", titel="Der offene Test",
                     punkte=["Neues Aussehen mit gezeichneten Symbolen und einheitlichen Fenstern",
                             "Bonusmissionen, die sich jede anders spielen",
                             "Ergebnis in zwei Schritten: erst die Feier, dann die Liste",
                             "Malpunkt oder Malkreuz zum Auswählen",
                             "Eigene Lautstärkeregler für Töne und Musik"]),
            v09=dict(ver="0.9", datum="1. Dezember 2026", titel="Das Release",
                     punkte=["Eine richtige Unterwasserwelt mit Ixi und den Tieren",
                             "Jede Reihe hat ihr Tier: Perlen sammeln, Stufen steigen",
                             "Ixi und die Tiere sprechen mit dem Kind",
                             "Ruhiger beim Spielen, keine Sprüche mitten in den Aufgaben",
                             "3 Stunden kostenlos testen, danach einmalig freischalten"]),
            v091=dict(ver="0.9.1", datum="Dezember 2026", titel="Die aktuelle Version",
                      punkte=["Neues Tutorial für den Start",
                              "Diamanten neu verteilt: mehr für die Zeit in Missionen",
                              "Kleine Fehlerbehebungen und abgeschnittene Ränder behoben"]),
            arbeit=dict(kopf="In Arbeit", titel="Daran wird aktuell gearbeitet",
                        punkte=[("Technischer Umbau der Unterwasserwelt", "Der Wechsel zwischen Gesamtansicht und Nahansicht wird fließend, und die Welt wirkt dadurch lebendiger."),
                                ("Bessere Framerate", "Wir beseitigen Ressourcenfresser, damit die App flüssiger läuft."),
                                ("iOS-Version für das iPhone", "Ixilotl wird auch für das iPhone umgesetzt.")]),
            tiefsee=dict(ver="Groß", titel="Die Tiefsee",
                         text="Zehn neue Reihen, 11 bis 20, in einer dunklen, leuchtenden Welt. Dazu zehn neue Tiere, von der Yetikrabbe bis zum Anglerfisch."),
            album=dict(ver="Groß", titel="Das Sammelalbum",
                       text="Sammelkarten statt Trophäen. Zu jedem Reihentier gibt es fünf Karten, die kleine Geschichten über Freundschaft und Vertrauen erzählen."),
            ixi=dict(ver="Groß", titel="Ixi wird lebendig",
                     text="Der Ixilotl-Character bekommt eigene Animationen: Er schwimmt, jubelt und überlegt mit und reagiert auf das, was das Kind gerade tut."),
        ),
        lose=dict(m_ueber="Missionen überarbeiten", m_neu="Neue Missionen", design="Design vereinheitlichen",
                  menue="Menü überarbeiten", tiere="Tieranimationen und Pfade ausbauen", shop="Neue Gegenstände im Shop"),
        alt=dict(yeti="", ixi1="Ixi jubelt", ixi2="Ixi schwimmt", ixi3="Ixi überlegt",
                 k1="Ixi und die Krabbe rennen gleichauf", k2="Ixi zieht an der erstaunten Krabbe vorbei", k3="Ixi ist weit vorne, die Krabbe schaut bewundernd hinterher"),
    ),
    "en": dict(
        lang="en", titel="Upcoming updates – Ixilotl",
        desc="Upcoming Ixilotl updates: what has been added since version 0.8 and what comes before 1.0: the deep sea, the collector's album and an animated Ixi.",
        pfad="../../", canon="https://ixilotl.de/en/roadmap/", alt_lang="de", alt_href="../../roadmap/", alt_text="Deutsch",
        skip="Skip to content", play="Get it on Google Play", zurueck="&larr; Back to ixilotl.de",
        h1="Upcoming updates", eyebrow="Roadmap",
        lead="Ixilotl gets regular updates. Owners of the full version receive all of them at no extra cost.",
        hinweis="The coloured tags at the edge are the smaller changes that arrive along the way.",
        stand="Things that have happened carry a date. Everything still to come is planned, but neither the timing nor the content is promised. As of 11 December 2026",
        neu="New in this version", jetzt="You are here", geplant="Planned, before 1.0",
        ziel_h="Version 1.0", ziel_t="The goal: a well-rounded Ixilotl with the deep sea, a collector's album and a lively Ixi.",
        wuensche="Wishes and ideas", wuensche_t='What are you or your child missing? Write to us at <a href="mailto:support@ixilotl.de">support@ixilotl.de</a>.',
        fuss='<a href="../impressum/">Legal notice</a><a href="../datenschutz/">Privacy policy</a><a href="../nutzungsbedingungen/">Terms of use</a><a href="../widerruf/">Withdrawal</a>',
        halte=dict(
            v08=dict(ver="0.8", datum="November 2026", titel="The open test",
                     punkte=["A new look with drawn icons and consistent windows",
                             "Bonus missions that each play differently",
                             "Results in two steps: the celebration first, then the list",
                             "Multiplication dot or cross, your choice",
                             "Separate volume controls for sounds and music"]),
            v09=dict(ver="0.9", datum="1 December 2026", titel="The release",
                     punkte=["A proper underwater world with Ixi and the animals",
                             "Every table has its animal: collect pearls, climb levels",
                             "Ixi and the animals talk to your child",
                             "Calmer play, no chatter in the middle of the tasks",
                             "3 hours free to try, then a one-time unlock"]),
            v091=dict(ver="0.9.1", datum="December 2026", titel="The current version",
                      punkte=["A new tutorial for getting started",
                              "Diamonds redistributed: more for time spent in missions",
                              "Small bug fixes and cut-off edges fixed"]),
            arbeit=dict(kopf="Work in progress", titel="What we are working on right now",
                        punkte=[("Technical rebuild of the underwater world", "Switching between the overview and the close-up becomes seamless, which makes the world feel more alive."),
                                ("Better frame rate", "We are removing resource hogs so the app runs more smoothly."),
                                ("iOS version for iPhone", "Ixilotl is also being built for the iPhone.")]),
            tiefsee=dict(ver="Big", titel="The deep sea",
                         text="Ten new tables, 11 to 20, in a dark, glowing world. Plus ten new animals, from the yeti crab to the anglerfish."),
            album=dict(ver="Big", titel="The collector's album",
                       text="Collector cards instead of trophies. Every table animal gets five cards that tell small stories about friendship and trust."),
            ixi=dict(ver="Big", titel="Ixi comes alive",
                     text="The Ixilotl character gets animations of its own: it swims, cheers and thinks along, and reacts to what your child is doing."),
        ),
        lose=dict(m_ueber="Reworking missions", m_neu="New missions", design="Unifying the design",
                  menue="Reworking the menu", tiere="More animal animations and paths", shop="New items in the shop"),
        alt=dict(yeti="", ixi1="Ixi cheering", ixi2="Ixi swimming", ixi3="Ixi thinking",
                 k1="Ixi and the crab running neck and neck", k2="Ixi overtakes the astonished crab", k3="Ixi far ahead, the crab watching in admiration"),
    ),
}


def lose_html(t, hid):
    ids = LOSE.get(hid, [])
    if not ids:
        return ""
    chips = "".join(f'<li class="chip">{e(t["lose"][i])}</li>' for i in ids)
    return f'<ul class="lose" aria-label="">{chips}</ul>'


def karte_alt(t, hid, d, zustand):
    ver = e(d["ver"])
    datum = f'<span class="datum">{e(d["datum"])}</span>'
    pill = f'<span class="pill">{e(t["jetzt"])}</span>' if zustand == "jetzt" else ""
    punkte = "".join(f"<li>{e(p)}</li>" for p in d["punkte"])
    return (f'<article class="karte karte--{zustand}"><div class="karte__kopf"><span class="ver">{ver}</span>{datum}{pill}</div>'
            f'<h2>{e(d["titel"])}</h2><p class="neu-t">{e(t["neu"])}</p><ul class="neu">{punkte}</ul></article>')


def karte_arbeit(t, hid, d):
    punkte = "".join(f"<li><strong>{e(a)}</strong><span>{e(b)}</span></li>" for a, b in d["punkte"])
    return (f'<article class="karte karte--arbeit"><div class="karte__kopf"><span class="ver ver--arbeit">{e(d["kopf"])}</span></div>'
            f'<h2>{e(d["titel"])}</h2><ul class="arbeit">{punkte}</ul></article>')


def karte_gross(t, hid, d):
    p = t["pfad"] + "images/roadmap/"
    a = t["alt"]
    kopf = f'<div class="karte__kopf"><span class="ver ver--gross">{e(t["geplant"])}</span></div>'
    text = f'{kopf}<h2>{e(d["titel"])}</h2><p>{e(d["text"])}</p>'
    if hid == "tiefsee":
        bild = (f'<div class="bild-tiefsee" style="--schlucht:url({p}tiefsee-schlucht.webp)">'
                f'<img class="tt tt--yeti" src="{p}tier-yetikrabbe.webp" alt="" loading="lazy" width="420" height="280">'
                f'<img class="tt tt--angler" src="{p}tier-anglerfisch.webp" alt="" loading="lazy" width="420" height="268">'
                f'<img class="tt tt--blob" src="{p}tier-blobfisch.webp" alt="" loading="lazy" width="420" height="212">'
                f'<img class="tt tt--dumbo" src="{p}tier-dumbo.webp" alt="" loading="lazy" width="420" height="328"></div>')
    elif hid == "album":
        reihe = [("1", "k1"), ("3", "k2"), ("2", "k3")]
        figs = "".join(
            f'<figure class="sk sk--{i + 1}"><img src="{p}album-{n}.webp" alt="{e(a[k])}" loading="lazy" width="560" height="270">'
            f'</figure>' for i, (n, k) in enumerate(reihe))
        bild = f'<div class="bild-album">{figs}</div>'
    else:
        bild = (f'<div class="bild-ixi"><img class="ix ix--1" src="{p}ixi-2.webp" alt="{e(a["ixi2"])}" loading="lazy" width="343" height="342">'
                f'<img class="ix ix--2" src="{p}ixi-1.webp" alt="{e(a["ixi1"])}" loading="lazy" width="280" height="360">'
                f'<img class="ix ix--3" src="{p}ixi-3.webp" alt="{e(a["ixi3"])}" loading="lazy" width="291" height="360"></div>')
    return f'<article class="karte karte--gross karte--{hid}">{bild}<div class="karte__text">{text}</div></article>'


def seite(sprache):
    t = T[sprache]
    halte = ""
    for hid, seite_, zustand, linie in HALTE:
        d = t["halte"][hid]
        if zustand == "arbeit":
            karte = karte_arbeit(t, hid, d)
        elif zustand in ("fertig", "jetzt"):
            karte = karte_alt(t, hid, d, zustand)
        else:
            karte = karte_gross(t, hid, d)
        halte += (f'<section class="halt halt--{seite_} halt--{zustand} linie--{linie}" id="{hid}">'
                  f'<div class="halt__karte">{karte}</div><span class="halt__punkt" aria-hidden="true"></span>'
                  f'<div class="halt__lose">{lose_html(t, hid)}</div></section>\n')
    return f'''<!DOCTYPE html>
<html lang="{t["lang"]}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{e(t["titel"])}</title>
  <meta name="description" content="{e(t["desc"])}">
  <link rel="icon" type="image/png" href="{t["pfad"]}images/ixilotl-icon.png">
  <link rel="apple-touch-icon" href="{t["pfad"]}images/ixilotl-icon.png">
  <meta name="theme-color" content="#f6fafb">
  <link rel="canonical" href="{t["canon"]}">
  <link rel="alternate" hreflang="{t["alt_lang"]}" href="https://ixilotl.de{"/en" if t["alt_lang"] == "en" else ""}/roadmap/">
  <link rel="stylesheet" href="{t["pfad"]}fonts/fonts.css">
  <link rel="stylesheet" href="{t["pfad"]}css/seite.css">
  <link rel="stylesheet" href="{t["pfad"]}css/roadmap.css">
  <script>document.documentElement.className += " js";</script>
</head>
<body>
<a class="skip" href="#inhalt">{e(t["skip"])}</a>
<header class="kopf"><div class="kopf__in">
  <a class="logo" href="{"../" if sprache == "de" else "../"}"><img src="{t["pfad"]}images/ixilotl-icon.png" alt="" width="32" height="32">Ixilotl</a>
  <a class="btn" href="https://play.google.com/store/apps/details?id=com.ixilotl.ixilotl">{e(t["play"])}</a>
</div></header>

<main id="inhalt" class="fahrplan-seite">
<a class="zurueck" href="{"../" if sprache == "de" else "../"}">{t["zurueck"]}</a> · <a class="zurueck" href="{t["alt_href"]}" lang="{t["alt_lang"]}">{e(t["alt_text"])}</a>
<header class="meer-kopf">
  <div class="meer-kopf__text"><span class="eyebrow">{e(t["eyebrow"])}</span><h1>{e(t["h1"])}</h1>
  <p class="meer-kopf__lead">{e(t["lead"])}</p></div>
  <div class="meer-kopf__bild" aria-hidden="true">
    <img class="mk mk--ixi" src="{t["pfad"]}images/roadmap/ixi-2.webp" alt="" width="343" height="342">
    <img class="mk mk--clown" src="{t["pfad"]}images/roadmap/hero-clownfisch.webp" alt="" width="260" height="169">
    <img class="mk mk--qualle" src="{t["pfad"]}images/roadmap/hero-qualle.webp" alt="" width="260" height="252">
    <img class="mk mk--kugel" src="{t["pfad"]}images/roadmap/hero-kugelfisch.webp" alt="" width="260" height="190">
    <img class="mk mk--krebs" src="{t["pfad"]}images/roadmap/hero-krebs.webp" alt="" width="260" height="203">
    <span class="blase b1"></span><span class="blase b2"></span><span class="blase b3"></span><span class="blase b4"></span><span class="blase b5"></span>
  </div>
</header>
<p class="stand stand--vor">{e(t["hinweis"])} {e(t["stand"])}</p>

<div class="fahrplan">
{halte}<section class="ziel"><span class="ziel__punkt" aria-hidden="true">1.0</span><h2>{e(t["ziel_h"])}</h2><p>{e(t["ziel_t"])}</p></section>
</div>

<h2 class="wunsch">{e(t["wuensche"])}</h2>
<p>{t["wuensche_t"]}</p>
</main>

<footer class="fuss"><div class="fuss__in">
  <span>&copy; 2026 Sumpfsoftwarestudio</span>
  {t["fuss"]}<a href="mailto:support@ixilotl.de">support@ixilotl.de</a>
</div></footer>
<script>
(function () {{
  var h = document.querySelectorAll(".halt, .ziel");
  if (!("IntersectionObserver" in window)) {{ h.forEach(function (x) {{ x.classList.add("sichtbar"); }}); return; }}
  var o = new IntersectionObserver(function (l) {{
    l.forEach(function (x) {{ if (x.isIntersecting) {{ x.target.classList.add("sichtbar"); o.unobserve(x.target); }} }});
  }}, {{ rootMargin: "0px 0px -8% 0px", threshold: 0.08 }});
  h.forEach(function (x) {{ o.observe(x); }});
}})();
</script>
</body>
</html>
'''


if __name__ == "__main__":
    (ROOT / "roadmap" / "index.html").write_text(seite("de"), encoding="utf-8", newline="\n")
    (ROOT / "en" / "roadmap" / "index.html").write_text(seite("en"), encoding="utf-8", newline="\n")
    print("roadmap/index.html und en/roadmap/index.html geschrieben")
