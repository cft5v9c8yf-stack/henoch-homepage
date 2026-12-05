#!/usr/bin/env python3
"""Erzeugt entwurf/lesen.html: Henoch Lesen, die ganze App.

Aufruf aus dem Repo-Stamm:  python3 entwurf/erzeugen-lesen.py entwurf/lesen.html
Farben, Schriften und Bausteine kommen aus erzeugen.py (1:1 Henoch), die
Schreibseite aus erzeugen-erfassen.py.
"""
import importlib.util
import os
import sys

from erzeugen import CSS, I, MARK_NAV, TOGGLE, app_icon, ic, write_page

_spec = importlib.util.spec_from_file_location('erfassen', os.path.join(os.path.dirname(__file__), 'erzeugen-erfassen.py'))
E = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(E)

I.update({
    'shelf': '<path d="M4 4h4v16H4zM8 4h4v16H8z"/><path d="M13.5 6.2l3.8-1 3.7 13.6-3.8 1z"/>',
    'insight': '<path d="M5 4.5h14v15H5z"/><path d="M8.5 9h1.8v2.2c0 1.2-.6 2-1.8 2.6M13 9h1.8v2.2c0 1.2-.6 2-1.8 2.6"/>',
    'compose': '<path d="M11.5 4.5H6A1.5 1.5 0 0 0 4.5 6v12A1.5 1.5 0 0 0 6 19.5h12a1.5 1.5 0 0 0 1.5-1.5v-5.5"/><path d="M17.6 3.6l2.8 2.8-8.3 8.3-3.6.8.8-3.6z"/>',
    'down2': '<path d="M12 4v10M8.5 10.5L12 14l3.5-3.5M4.5 15.5V20h15v-4.5"/>',
})

NAV = [('Heute', None), ('Bücher', 'shelf'), ('Erkenntnisse', 'insight'), ('Mehr', 'dots')]
DATE = 'Samstag, 5. Dezember'

# Umschläge: Farben aus Henoch (Dunkelblau, Gold, Grün, Grau), kein Rot (Henoch-Regel 5)
COVERS = {
    'Gemeinsames Leben': ('#2e4057', 'Dietrich Bonhoeffer'),
    'Die Pilgerreise': ('#6b5413', 'John Bunyan'),
    'Nachfolge': ('#3f5a2a', 'Dietrich Bonhoeffer'),
    'Der kleine Katechismus': ('#4a505b', 'Martin Luther'),
    'Wahres Christentum': ('#2e4057', 'Johann Arndt'),
    'Pardon, ich bin Christ': ('#6b5413', 'C. S. Lewis'),
}


def nav(active):
    out = []
    for label, icon in NAV:
        cls = ' class="on"' if label == active else ''
        sym = MARK_NAV if icon is None else ic(icon)
        out.append(f'<div{cls}>{sym}<span>{label}</span></div>')
    return '<nav class="nav n4">' + ''.join(out) + '</nav>'


def header(title, back=False, search=True, sub=DATE, write=False):
    b = f'<span class="back">{ic("back")}</span>' if back else ''
    w = f'<span class="write" title="Schreiben">{ic("compose")}</span>' if write else ''
    s = (f'<span class="search">{ic("search")}</span>' if search else '') + w
    if s:
        s = f'<span class="hd-acts">{s}</span>'
    d = f'<p class="date">{sub}</p>' if sub else ''
    return f'<header class="hd"><div class="hd-row">{b}<h1>{title}</h1>{s}</div>{d}</header>'


def phone(body, active, num, title, text, fab=None, overlay='', bare=False):
    f = f'<div class="btn">{fab}</div>' if fab else ''
    inner = body if bare else f'<div class="screen">{body}</div>'
    n = nav(active) if active else ''
    return (f'<figure><div class="phone">{inner}{f}{n}{overlay}</div>'
            f'<figcaption><b>{num} · {title}</b>{text}</figcaption></figure>')


def cover(title, size='s'):
    color, _ = COVERS[title]
    return f'<span class="cv {size}" style="--cv:{color}"><span class="cv-t">{title}</span></span>'


def cover_card(title, last=None):
    _, author = COVERS[title]
    l = f'<p class="cc-last">{last}</p>' if last else ''
    return f'<div class="cc">{cover(title, "m")}<div class="cc-tx"><b>{title}</b><small>{author}</small>{l}</div></div>'


def book_row(title, note=None):
    _, author = COVERS[title]
    n = f'<em>{note}</em>' if note else ''
    return (f'<div class="br">{cover(title)}<div class="br-tx"><b>{title}</b><small>{author}</small>{n}</div>'
            f'{ic("chev", "chev")}</div>')


def qcard(quote, src, pinned=True, own=None):
    p = ic('pin', 'qc-pin') if pinned else ''
    o = f'<p class="qc-own">{own}</p>' if own else ''
    return (f'<div class="qc">{p}<span class="qc-hang">“</span><p class="qc-q">{quote}</p>{o}'
            f'<p class="qc-src">{src}</p></div>')


def entry(title, meta, pinned=False, cls=''):
    p = ic('pin', 'pinmark') if pinned else ''
    return f'<div class="entry {cls}"><h3>{title}{p}</h3><p class="meta">{meta}</p></div>'


def seg(items, on, cls=''):
    return f'<div class="seg {cls}">' + ''.join(f'<span{" class=on" if i == on else ""}>{i}</span>' for i in items) + '</div>'


QUOTE = 'Wer seinen Traum von einer christlichen Gemeinschaft mehr liebt als die christliche Gemeinschaft selbst …'

# ================================================================ Heute
heute = (header('Heute', write=True) +
         '<blockquote class="verse"><p>Halte an mit Lesen, mit Ermahnen, mit Lehren, bis ich komme.</p>'
         '<cite>1. Timotheus 4,13</cite></blockquote>'
         '<div class="sec"><p class="lbl">Ich lese gerade</p></div>'
         '<div class="rail">' +
         cover_card('Gemeinsames Leben', 'Zuletzt S. 26, heute') +
         cover_card('Die Pilgerreise', 'Zuletzt S. 48, Montag') +
         '</div>'
         '<div class="sec"><p class="lbl">Angeheftet</p><span class="all">Alle</span></div>' +
         qcard(QUOTE, 'Gemeinsames Leben · S. 26'))

heute2 = ('<div class="scrollup">' + header('Heute', write=True) +
          '<div class="sec"><p class="lbl">Angeheftet</p><span class="all">Alle</span></div>' +
          qcard(QUOTE, 'Gemeinsames Leben · S. 26') +
          qcard('Der Weg ist schmal, aber er führt hinauf.', 'Die Pilgerreise · S. 71') +
          '<div class="sec"><p class="lbl">Merkliste</p><span class="all">Alle</span></div>'
          '<div class="list">' +
          book_row('Wahres Christentum', 'Empfohlen von Thomas') +
          book_row('Der kleine Katechismus') +
          '</div></div>')

# ================================================================ Erster Start
erster = ('<div class="welcome">' + app_icon(False, 96).replace('<svg ', '<svg class="fi-l" ', 1) +
          app_icon(True, 96).replace('<svg ', '<svg class="fi-d" ', 1) +
          '<h2>Was liest du gerade?</h2>'
          '<p>Halte fest, was dir aus einem Buch wichtig wird: einen Satz, eine Seite, einen Gedanken. '
          'Alles bleibt auf diesem Gerät.</p>'
          '<div class="sbtn">Erstes Buch anlegen</div></div>')

# ================================================================ Bücher
STATES = ['Ich lese gerade', 'Merkliste', 'Gelesen']
buecher = (header('Bücher') + seg(STATES, 'Ich lese gerade', 's3') +
           '<div class="list">' + book_row('Gemeinsames Leben') + book_row('Die Pilgerreise') + '</div>'
           f'<div class="addrow"><span class="plus">{ic("plus")}</span>Neues Buch</div>')

gelesen = (header('Bücher') + seg(STATES, 'Gelesen', 's3') +
           '<p class="month first">2026</p><div class="list">' +
           book_row('Nachfolge', 'Gelesen im Oktober') +
           book_row('Pardon, ich bin Christ', 'Gelesen im März') +
           '</div><p class="month">2025</p><div class="list">' +
           book_row('Der kleine Katechismus', 'Gelesen im November') + '</div>')

# ================================================================ Ein Buch
buch = (header('Bücher', back=True, sub=None) +
        '<div class="bh">' + cover('Gemeinsames Leben', 'l') +
        '<div class="bh-tx"><h2>Gemeinsames Leben</h2><p>Dietrich Bonhoeffer</p>'
        f'<div class="bh-acts">{ic("exp")}{ic("dots")}</div></div></div>' +
        seg(STATES, 'Ich lese gerade', 's3') +
        '<div class="sec"><p class="lbl">Erkenntnisse</p></div>' +
        qcard(QUOTE, 'S. 26 · Das Wunschbild muss zerbrechen',
              own='Ich liebe oft mein Bild vom Hauskreis mehr als die Männer, die Gott mir gegeben hat.') +
        '<div class="qc plain"><p class="qc-title">Gemeinschaft ist Geschenk</p>'
        '<p class="qc-own">Nicht selbstverständlich. Dankbar sein für die Brüder am Dienstag.</p>'
        '<p class="qc-src">S. 17 · 29. November</p></div>')

# ================================================================ Erkenntnisse
# Die Sammlung: alles, was du aus allen Büchern mitgenommen hast, ganz zu lesen,
# mit der Suche oben. Hier und in einem Buch wird geschrieben.
SEARCH_PH = (f'<div class="in search-in sf ph">{ic("search")}Erkenntnisse durchsuchen</div>')
erk = (header('Erkenntnisse', search=False, write=True) + SEARCH_PH +
       '<p class="month first">Dezember</p>' +
       qcard(QUOTE, 'Gemeinsames Leben · S. 26 · Das Wunschbild muss zerbrechen',
             own='Ich liebe oft mein Bild vom Hauskreis mehr als die Männer, die Gott mir gegeben hat.') +
       qcard('Christian lief, bis er zu einem Kreuz kam; da fiel die Last von seinen Schultern.',
             'Die Pilgerreise · S. 48', pinned=False,
             own='Nicht ich lege die Last ab. Sie fällt am Kreuz.'))

erk2 = ('<div class="scrollup">' + header('Erkenntnisse', search=False, write=True) + SEARCH_PH +
        '<div class="qc plain"><p class="qc-title">Gehorsam kommt vor dem Verstehen</p>'
        '<p class="qc-own">Nicht erst alles begreifen wollen. Den nächsten Schritt tun, den ich schon kenne.</p>'
        '<p class="qc-src">Nachfolge · S. 61 · 2. Dezember</p></div>'
        '<p class="month">November</p>' +
        '<div class="qc plain"><p class="qc-title">Gemeinschaft ist Geschenk</p>'
        '<p class="qc-own">Nicht selbstverständlich. Dankbar sein für die Brüder am Dienstag.</p>'
        '<p class="qc-src">Gemeinsames Leben · S. 17 · 29. November</p></div>' +
        qcard('Der Weg ist schmal, aber er führt hinauf.', 'Die Pilgerreise · S. 71') + '</div>')

import re as _re
FERTIG = _re.sub(r'<nav.*?</nav>', lambda m: nav('Erkenntnisse'), E.fertig, flags=_re.S)

# ================================================================ Suche
suche = (header('Erkenntnisse', search=False, write=True) +
         f'<div class="in search-in sf">{ic("search")}Gemeinschaft<span class="caret"></span></div>'
         '<p class="lbl">2 Erkenntnisse</p>' +
         entry('Das Wunschbild muss zerbrechen', '„… christlichen <mark>Gemeinschaft</mark> mehr liebt …“', cls='first') +
         entry('<mark>Gemeinschaft</mark> ist Geschenk', 'Gemeinsames Leben · S. 17') +
         '<p class="lbl">Bücher</p><div class="list">' + book_row('Gemeinsames Leben') + '</div>')

# ================================================================ Mehr


def gc(icon, t, s, go=False):
    return f'<div class="card gc"><div class="tt">{ic(icon)}<h3>{t}</h3></div><p>{s}</p>{ic("chev" if go else "down", "chev")}</div>'


mehr = (header('Mehr', sub='Henoch Lesen') +
        '<p class="lead">Deine Bücher und Erkenntnisse liegen nur auf diesem Gerät. Es gibt kein Konto und keine Übertragung.</p>'
        '<p class="lbl">Deine Daten</p><div class="grid2">' +
        gc('exp', 'Exportieren', 'Als Text, PDF oder Sicherung') + gc('down2', 'Sicherung einspielen', 'Aus einer Datei') +
        gc('check', 'Speicherung', 'Zugesagt') + gc('del', 'Alles löschen', 'Alle Bücher und Erkenntnisse') +
        '</div><p class="lbl">Die App</p><div class="grid2">' +
        gc('sunrise', 'Farbschema', 'System') + gc('phone', 'App installieren', 'iPhone und Android') +
        '</div><p class="motto">Sola scriptura · Sola gratia · Sola fide · Solus Christus</p>')

# ================================================================ Neues Buch
neu = ('<div class="dim"></div><div class="sheet"><div class="grab"></div>'
       '<h2 class="h2 tight">Neues Buch</h2>'
       '<label class="fl">Titel</label><div class="in">Wahres Christentum<span class="caret"></span></div>'
       '<label class="fl">Autor</label><div class="in">Johann Arndt</div>'
       '<label class="fl">Wohin</label>' + seg(['Ich lese gerade', 'Merkliste'], 'Merkliste', 'fit') +
       '<label class="fl">Notiz <small>wenn du magst</small></label>'
       '<div class="in ph">Empfohlen von Thomas</div>'
       '<div class="sbtn">Buch anlegen</div></div>')

# ================================================================ Bildschirme
SCREENS = [
    ('Heute', [
        phone(heute, 'Heute', 1, 'Heute',
              'Der Start, mit dem Zeichen der App als Symbol, wie das Logo in Henoch. Oben der Leitvers, darunter die Bücher, '
              'die du gerade liest, als Umschläge zum Wischen, mit der zuletzt notierten Seite. '
              'Ein Tipp auf ein Buch öffnet es, und dort schreibst du. Oben rechts neben der Lupe das kleine Schreib-Symbol für den schnellen Weg.'),
        phone(heute2, 'Heute', 2, 'Heute, weiter unten',
              'Angeheftet: was du dir merken willst, als Zitat mit Quelle. Darunter die Merkliste: '
              'was du lesen möchtest, mit einer kurzen Notiz, z. B. wer es empfohlen hat. Heute ist zum Ansehen da, nicht zum Schreiben.'),
        phone(erster, None, 3, 'Beim ersten Öffnen',
              'Kein leerer Bildschirm, sondern eine Frage. Ein Buch anlegen, und Heute füllt sich.', bare=True),
    ]),
    ('Bücher', [
        phone(buecher, 'Bücher', 4, 'Bücher',
              'Umschalter wie in Henoch: Ich lese gerade, Merkliste, Gelesen. Jedes Buch bekommt einen schlichten Umschlag '
              'in den Farben von Henoch, damit du es mit einem Blick erkennst.'),
        phone(gelesen, 'Bücher', 5, 'Gelesen',
              'Die gelesenen Bücher nach Jahr, mit dem Monat, in dem du sie beendet hast. Keine Zahlen, keine Statistik.'),
        phone(buch, 'Bücher', 6, 'Ein Buch',
              'Umschlag, Titel, Autor, Stand. Darunter die Erkenntnisse: das Zitat gesetzt wie im Buch, dein Gedanke, '
              'Seite und Titel. Oben exportieren (Text oder PDF) und mehr.', fab='Erkenntnis zu diesem Buch'),
    ]),
    ('Festhalten', [
        phone(E.leer, None, 7, 'Aus dem Buch',
              'Der Hauptweg: Bücher, das Buch, „Erkenntnis zu diesem Buch“. Eine ganze Schreibseite, das Buch schon gewählt, '
              'der Cursor im Text. Einzelheiten im Entwurf <code>erfassen.html</code>.',
              bare=True),
        phone(E.leer, None, 8, 'Über das Schreib-Symbol',
              'Das kleine Symbol oben rechts auf Heute und Erkenntnisse. Es öffnet die Schreibseite und fragt zuerst: '
              'Zu welchem Buch? Oben die Bücher, die du gerade liest.', bare=True, overlay=E.buchwahl_sheet.replace('Möchte ich lesen', 'Merkliste')),
        phone(E.schreiben, None, 9, 'Schreiben',
              'Titel, Zitat mit Seite, dein Text mit Überschrift, Liste, fett und goldenem Textmarker. '
              'Die Werkzeuge liegen über der Tastatur, alles Weitere hinter „Aa“.', bare=True),
        phone(buecher, 'Bücher', 10, 'Neues Buch',
              'Titel, Autor und wohin es gehört. Dazu eine kurze Notiz, wenn du magst.', overlay=neu),
    ]),
    ('Erkenntnisse und Mehr', [
        phone(erk, 'Erkenntnisse', 11, 'Erkenntnisse',
              'Deine Sammlung: was du aus allen Büchern mitgenommen hast, ganz zu lesen, die neueste oben, nach Monat. '
              'Hier liest du nach, was Gott dir durch Bücher gezeigt hat. Oben die Suche; kein großer Schreibknopf, '
              'nur das kleine Schreib-Symbol oben rechts.'),
        phone(erk2, 'Erkenntnisse', 12, 'Weiter unten',
              'Erkenntnisse mit Zitat tragen das goldene Anführungszeichen, eigene Gedanken stehen mit Titel. '
              'Ein Tipp öffnet die Erkenntnis wie eine Buchseite.'),
        phone(FERTIG, None, 13, 'Eine Erkenntnis',
              'Ruhig gesetzt wie eine Seite. Oben anheften, exportieren und mehr.', bare=True),
        phone(suche, 'Erkenntnisse', 14, 'Suchen',
              'Das Feld oben in Erkenntnisse; die Lupe auf den anderen Bildschirmen führt hierher. '
              'Sie findet in Titeln, Zitaten, Gedanken, Bibelstellen, Büchern und Autoren.'),
        phone(mehr, 'Mehr', 15, 'Mehr',
              'Aufgebaut wie „App und Daten“ in Henoch. Alles bleibt auf dem Gerät, Mitnehmen über die Sicherung.'),
    ]),
]

EXTRA = E.EXTRA + r"""
.nav.n4 .i{width:28px;height:28px}
.nav.n4 span{font-size:12.5px}
.sec{display:flex;align-items:baseline;justify-content:space-between}
.sec .all{font:600 14px var(--sans);color:var(--link)}
.list{display:flex;flex-direction:column}
/* Umschläge */
.cv{position:relative;display:block;flex:none;border-radius:3px 6px 6px 3px;background:var(--cv);overflow:hidden;
  box-shadow:0 1px 2px rgba(20,25,35,.18),inset 4px 0 0 rgba(0,0,0,.18)}
.cv::after{content:'';position:absolute;left:14%;right:12%;bottom:15%;height:1.5px;background:#e0b93a;opacity:.9}
.cv-t{position:absolute;left:14%;right:10%;top:12%;font:600 9px/1.15 var(--serif);color:#f6f4ef;overflow-wrap:anywhere;hyphens:auto}
.cv.s{width:38px;height:54px}
.cv.s .cv-t{display:none}
.cv.s::after{bottom:20%}
.cv.m{width:84px;height:122px}
.cv.m .cv-t{font-size:12px}
.cv.l{width:84px;height:122px}
.cv.l .cv-t{font-size:12px}
/* Lese-Leiste auf Heute */
.rail{display:flex;gap:12px;margin:0 -18px;padding:0 18px 4px;overflow:hidden}
.cc{flex:none;width:268px;display:flex;gap:14px;background:var(--sheet);border:1px solid var(--rule);border-radius:16px;padding:12px}
.cc-tx{display:flex;flex-direction:column;min-width:0;padding:2px 0}
.cc-tx b{font:600 18px/1.25 var(--serif)}
.cc-tx small{font:400 14px var(--sans);color:var(--muted);margin-top:3px}
.cc-last{margin-top:auto;font:600 13px var(--sans);color:var(--link)}
/* Zitatkarten */
.qc{position:relative;background:var(--sheet);border:1px solid var(--rule);border-radius:16px;padding:16px 16px 14px 40px}
.qc+.qc{margin-top:12px}
.qc.plain{padding-left:16px}
.qc-hang{position:absolute;left:12px;top:8px;font:600 40px/1 var(--serif);color:var(--icon-gold)}
.qc-pin{position:absolute;right:14px;top:14px;width:18px;height:18px;color:var(--icon-gold)}
.qc-q{font:italic 400 17px/1.5 var(--serif);padding-right:14px}
.qc-title{font:600 18px/1.3 var(--serif)}
.qc-own{font:400 16px/1.5 var(--serif);margin-top:8px}
.qc-src{font:600 12.5px var(--sans);letter-spacing:.06em;color:var(--link);margin-top:10px}
/* Buchzeilen */
.br{display:flex;align-items:center;gap:14px;padding:12px 0;border-bottom:1px solid var(--rule)}
.list .br:first-child{border-top:1px solid var(--rule)}
.br-tx{flex:1;min-width:0;display:flex;flex-direction:column}
.br-tx b{font:600 18px/1.25 var(--serif)}
.br-tx small{font:400 14.5px var(--sans);color:var(--muted);margin-top:2px}
.br-tx em{font:italic 400 14px var(--serif);color:var(--muted);margin-top:3px}
.br .chev{color:var(--muted);width:20px;height:20px}
.seg.s3 span{font-size:14px;white-space:nowrap;padding:9px 2px}
.seg+.list{margin-top:14px}
/* Buchkopf */
.bh{display:flex;gap:18px;margin-top:18px}
.bh-tx{flex:1;display:flex;flex-direction:column}
.bh-tx h2{font:600 25px/1.2 var(--serif)}
.bh-tx p{font:400 15.5px var(--sans);color:var(--muted);margin-top:4px}
.bh-acts{display:flex;gap:22px;margin-top:auto;color:var(--icon-gold)}
.bh-acts .i{width:24px;height:24px}
/* Nach Buch */
.grpb{display:flex;align-items:center;gap:12px;margin:22px 0 0;padding-bottom:10px;border-bottom:1px solid var(--rule)}
.grpb .cv.s{width:26px;height:38px}
.grpb b{font:600 16px var(--sans);color:var(--link)}
/* Erster Start */
.welcome{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 36px 60px}
.welcome svg{border-radius:22px;box-shadow:0 6px 24px rgba(20,25,35,.12)}
.fi-d{display:none}
[data-theme=dark] .fi-l{display:none}
[data-theme=dark] .fi-d{display:block}
.welcome h2{font:600 27px/1.2 var(--serif);margin-top:28px}
.welcome p{font:400 16.5px/1.55 var(--sans);color:var(--muted);margin-top:10px}
.welcome .sbtn{align-self:stretch;margin-top:30px}
.sbtn{margin-top:22px;background:var(--accent);color:var(--on-accent);border-radius:14px;padding:15px;text-align:center;font:600 17px var(--sans)}
.sheet .seg.fit{margin-top:0}
.sheet .in.ph{color:var(--muted)}
.search-in{margin-top:18px}
.hd-acts{margin-left:auto;display:flex;align-items:center;gap:18px}
.hd-acts .search{margin-left:0}
.hd .write{color:var(--icon-gold);display:flex}
.hd .write .i{width:25px;height:25px}
.sf{display:flex;align-items:center;gap:10px}
.sf .i{width:20px;height:20px;color:var(--muted)}
.in.ph{color:var(--muted)}
.sw.r .entry{padding-right:114px}
.sw.r .entry h3{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.motto{text-align:center;font:italic 400 14px var(--serif);color:var(--link);margin-top:26px}
.entry mark,.meta mark{background:var(--gold-soft);box-shadow:none;color:inherit;border-radius:2px;padding:0 2px}
"""

INTRO = ('<div class="intro"><div class="icons">'
         f'<figure>{app_icon(False, 120)}<figcaption>Hell</figcaption></figure>'
         f'<figure>{app_icon(True, 120)}<figcaption>Dunkel</figcaption></figure></div>'
         '<div><h1>Henoch Lesen – die ganze App</h1>'
         '<p>Eine eigene, kleine App für Erkenntnisse aus Büchern. Henoch bleibt bei Gebet und Bibel. '
         'Vier Plätze in der Leiste: Heute mit dem Zeichen der App, Bücher, Erkenntnisse, Mehr. '
         'Gestaltung, Symbole, Schriften und Aufbau der Seiten wie Henoch. Konzept in <code>KONZEPT.md</code>. '
         'Titel, Zitate und Seiten sind Beispiele.</p>'
         + TOGGLE + '</div></div>\n')

if __name__ == '__main__':
    write_page(sys.argv[1], 'Henoch Lesen – Entwurf', INTRO, SCREENS, css=CSS + EXTRA)
    print('ok')
