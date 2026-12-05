#!/usr/bin/env python3
"""Erzeugt entwurf/lesen.html: Henoch Lesen, die eigene App für Erkenntnisse aus Büchern.

Aufruf aus dem Repo-Stamm:  python3 entwurf/erzeugen-lesen.py entwurf/lesen.html
Farben, Schriften und Bausteine kommen aus erzeugen.py (1:1 Henoch).
"""
import sys

from erzeugen import CSS, I, MARK_NAV, TOGGLE, app_icon, ic, write_page

I.update({
    'shelf': '<path d="M4 4h4v16H4zM8 4h4v16H8z"/><path d="M13.5 6.2l3.8-1 3.7 13.6-3.8 1z"/>',
    'down2': '<path d="M12 4v10M8.5 10.5L12 14l3.5-3.5M4.5 15.5V20h15v-4.5"/>',
})

NAV = [('Bücher', 'shelf'), ('Erkenntnisse', None), ('Mehr', 'dots')]
DATE = 'Samstag, 5. Dezember'


def nav(active):
    out = []
    for label, icon in NAV:
        cls = ' class="on"' if label == active else ''
        sym = MARK_NAV if icon is None else ic(icon)
        out.append(f'<div{cls}>{sym}<span>{label}</span></div>')
    return '<nav class="nav">' + ''.join(out) + '</nav>'


def header(title, back=False, search=True, sub=DATE):
    b = f'<span class="back">{ic("back")}</span>' if back else ''
    s = f'<span class="search">{ic("search")}</span>' if search else ''
    return f'<header class="hd"><div class="hd-row">{b}<h1>{title}</h1>{s}</div><p class="date">{sub}</p></header>'


def phone(body, active, num, title, text, fab=None, overlay=''):
    f = f'<div class="btn">{fab}</div>' if fab else ''
    return (f'<figure><div class="phone"><div class="screen">{body}</div>{f}{nav(active)}{overlay}</div>'
            f'<figcaption><b>{num} · {title}</b>{text}</figcaption></figure>')


def book(title, author):
    return (f'<div class="card lc"><span class="dot">{ic("book")}</span><div class="tx"><h3>{title}</h3>'
            f'<p>{author}</p></div>{ic("chev", "chev")}</div>')


def insight(text, meta, quote=None, pinned=False):
    q = f'<blockquote class="bq"><p>{quote}</p></blockquote>' if quote else ''
    p = ic('pin', 'pinmark') if pinned else ''
    return f'<div class="th">{q}<p class="tt2">{text}</p><p class="meta">{meta}{p}</p></div>'


def entry(title, meta, pinned=False, cls=''):
    p = ic('pin', 'pinmark') if pinned else ''
    return f'<div class="entry {cls}"><h3>{title}{p}</h3><p class="meta">{meta}</p></div>'


SEG3 = ('<div class="seg s3"><span{a}>Ich lese gerade</span><span{b}>Möchte ich lesen</span>'
        '<span{c}>Gelesen</span></div>')


def seg3(on):
    return SEG3.format(**{k: (' class="on"' if k == on else '') for k in 'abc'})


# ---------- 1 · Bücher (Start) ----------
buecher = (header('Bücher') +
           '<blockquote class="verse"><p>Halte an mit Lesen, mit Ermahnen, mit Lehren, bis ich komme.</p>'
           '<cite>1. Timotheus 4,13</cite></blockquote>' +
           seg3('a') +
           '<div class="list">' +
           book('Gemeinsames Leben', 'Dietrich Bonhoeffer') +
           book('Die Pilgerreise', 'John Bunyan') +
           '</div>'
           f'<div class="addrow"><span class="plus">{ic("plus")}</span>Neues Buch</div>')

# ---------- 2 · Ein Buch ----------
QUOTE = ('Christliche Bruderschaft ist nicht ein Ideal, das wir zu verwirklichen hätten, '
         'sondern eine von Gott geschaffene Wirklichkeit in Christus.')
buch = (header('Bücher', back=True) +
        '<div class="acts">' + ic('exp') + ic('del') + '</div>'
        '<h2 class="h2">Gemeinsames Leben</h2><p class="lead">Dietrich Bonhoeffer</p>' +
        seg3('a').replace('seg s3', 'seg s3 small') +
        '<p class="lbl">Erkenntnisse</p>' +
        insight('Nicht die Gemeinschaft lieben, die ich mir ausmale, sondern die Brüder, die Gott mir gibt.',
                'S. 24 · 2. Dez.', quote=QUOTE, pinned=True) +
        insight('Gemeinschaft ist Geschenk, nicht Anspruch. Mit Anna darüber reden.', 'S. 17 · 29. Nov.'))

# ---------- 3 · Erkenntnis festhalten ----------
KEYS = ['qwertzuiopü', 'asdfghjklöä']


def keyboard():
    rows = ''.join('<div class="kr">' + ''.join(f'<span class="k">{c}</span>' for c in r) + '</div>' for r in KEYS)
    rows += ('<div class="kr"><span class="k fn">⇧</span>' + ''.join(f'<span class="k">{c}</span>' for c in 'yxcvbnm') +
             '<span class="k fn">⌫</span></div>')
    rows += ('<div class="kr"><span class="k fn w">123</span>'
             '<span class="k space">Leerzeichen</span><span class="k fn w">Fertig</span></div>')
    return f'<div class="kb">{rows}</div>'


fest = ('<div class="dim"></div>'
        '<div class="qs"><div class="qs-top">'
        f'<span class="x">{ic("x")}</span><h2>Erkenntnis</h2><span class="ok">{ic("check")}</span></div>'
        '<div class="chips"><span class="chip on">Gemeinsames Leben</span><span class="chip">Die Pilgerreise</span></div>'
        '<div class="qrow"><div class="in qz">„Wer seinen Traum von einer christlichen Gemeinschaft mehr liebt …“</div>'
        '<div class="in qp">S. 26</div></div>'
        '<div class="in qf">Ich liebe oft mein Bild vom Hauskreis mehr als die Männer darin<span class="caret"></span></div>'
        f'<div class="chips"><span class="chip ghost">{ic("plus")}Bibelstelle</span></div></div>' + keyboard())

# ---------- 4 · Erkenntnisse ----------
erkenntnisse = (header('Erkenntnisse') +
                '<p class="lbl">Angeheftet</p>' +
                ''.join(f'<div class="card pinned">{ic("pin", "pin")}<h3>{t}</h3><p class="meta">{m}</p></div>' for t, m in [
                    ('Nicht die Gemeinschaft lieben, die ich mir ausmale', 'Gemeinsames Leben · S. 24'),
                    ('Der Weg ist schmal, aber er führt hinauf', 'Die Pilgerreise · S. 71')]) +
                '<p class="month first">Dezember</p>' +
                entry('Ich liebe oft mein Bild vom Hauskreis mehr', 'Gemeinsames Leben · S. 26') +
                entry('Christian lässt die Last am Kreuz', 'Die Pilgerreise · S. 48') +
                '<p class="month">November</p>' +
                entry('Gemeinschaft ist Geschenk, nicht Anspruch', 'Gemeinsames Leben · S. 17') +
                entry('Nachfolge kostet etwas', 'Nachfolge · S. 29'))

# ---------- 5 · Neues Buch ----------
neu = ('<div class="dim"></div><div class="sheet"><div class="grab"></div>'
       '<h2 class="h2 tight">Neues Buch</h2>'
       '<label class="fl">Titel</label><div class="in">Die Pilgerreise<span class="caret"></span></div>'
       '<label class="fl">Autor</label><div class="in ph">John Bunyan</div>'
       '<div class="seg fit"><span class="on">Ich lese gerade</span><span>Möchte ich lesen</span></div>'
       '<div class="sbtn">Buch anlegen</div></div>')

SCREENS = [
    ('Henoch Lesen', [
        phone(buecher, 'Bücher', 1, 'Bücher',
              'Der Start. Oben der Umschalter wie in Henoch: Ich lese gerade, Möchte ich lesen, Gelesen. '
              'Nur Titel und Autor, keine Zahlen. Unten der eine Hauptknopf.', fab='Erkenntnis festhalten'),
        phone(buch, 'Bücher', 2, 'Ein Buch',
              'Die Erkenntnisse stehen im Vordergrund. Das Zitat erscheint wie ein Leitvers in Henoch, '
              'darunter dein Gedanke, dann Seite und Datum. Oben Export und Löschen.', fab='Erkenntnis zu diesem Buch'),
        phone(buecher, 'Bücher', 3, 'Erkenntnis festhalten',
              'Ein Blatt über der Tastatur. Das Buch ist gewählt, das Zitat steht kursiv mit der Seite daneben, '
              'darunter was du mitnimmst. Bibelstelle nur, wenn du magst. Der goldene Haken speichert.', overlay=fest),
        phone(erkenntnisse, 'Erkenntnisse', 4, 'Erkenntnisse',
              'Alle Erkenntnisse über alle Bücher, nach Monat, wie der Rückblick in Henoch. Oben, was du dir merken willst. '
              'Nach rechts wischen heftet an, nach links löscht.'),
        phone(buecher, 'Bücher', 5, 'Neues Buch',
              'Nur Titel und Autor. Dazu, ob du es gerade liest oder lesen möchtest.', overlay=neu),
    ]),
]

EXTRA = r"""
.list{margin-top:4px}
.seg.s3 span{font-size:13.5px;padding:9px 2px;white-space:nowrap}
.addrow{display:flex;align-items:center;gap:12px;margin-top:16px;font:600 15.5px var(--sans);color:var(--link)}
.addrow .plus{margin-top:0}
.th{padding:14px 0 13px;border-bottom:1px solid var(--rule)}
.lbl+.th{border-top:1px solid var(--rule)}
.tt2{font:400 17.5px/1.5 var(--serif)}
.th .meta{margin-top:5px;display:flex;align-items:center;gap:6px}
.th .pinmark{margin:0}
.bq{border-left:3px solid var(--rule);padding:1px 0 1px 12px;margin-bottom:8px}
.bq p{font:italic 400 16px/1.5 var(--serif);color:var(--muted)}
.pinned h3{font-size:17px}
/* Blatt über der Tastatur */
.qs{position:absolute;left:0;right:0;bottom:250px;background:var(--paper);border-radius:22px 22px 0 0;padding:16px 18px 14px}
.qs-top{display:flex;align-items:center;gap:12px;margin-bottom:12px}
.qs-top h2{flex:1;text-align:center;font:600 20px var(--serif)}
.qs-top .x{color:var(--muted);display:flex}
.qs-top .ok{color:var(--icon-gold);display:flex}
.qs-top .ok .i{width:30px;height:30px}
.qrow{display:flex;gap:8px;margin-top:12px}
.qz{flex:1;font-style:italic;color:var(--muted);font-size:16px}
.qp{width:70px;text-align:center;font-family:var(--sans);font-size:16px;color:var(--muted)}
.qf{min-height:84px;margin-top:8px}
.qs .chips{margin-top:2px}
.qs .chips+.chips{margin-top:10px}
.chips{display:flex;gap:8px;flex-wrap:wrap}
.chip{display:inline-flex;align-items:center;gap:4px;padding:8px 14px;border-radius:999px;border:1.5px solid var(--rule);background:var(--sheet);font:600 14px var(--sans);color:var(--muted)}
.chip.on{background:var(--gold-soft);border-color:var(--gold);color:var(--ink)}
.chip.ghost{border-style:dashed;color:var(--link)}
.chip .i{width:16px;height:16px}
.kb{position:absolute;left:0;right:0;bottom:0;height:250px;background:var(--kbbg);padding:10px 4px 30px;display:flex;flex-direction:column;gap:10px}
.kr{display:flex;gap:5px;justify-content:center}
.k{flex:1;max-width:32px;height:40px;border-radius:6px;background:var(--kkey);box-shadow:0 1px 0 rgba(0,0,0,.3);display:grid;place-items:center;font:400 20px var(--sans);color:var(--ink)}
.kr:nth-child(2){padding:0 4px}
.k.fn{background:var(--kfn);max-width:44px;font-size:17px}
.k.w{max-width:72px;font-size:15px}
.k.space{max-width:none;flex:4;font-size:15px}
:root{--kbbg:#d1d4da;--kkey:#ffffff;--kfn:#adb2bc}
[data-theme=dark]{--kbbg:#2b2f37;--kkey:#4a4f58;--kfn:#3a3e46}
.sheet .in.ph{color:var(--ink)}
.sheet .seg.fit{margin-top:20px}
.sbtn{margin-top:22px;background:var(--accent);color:var(--on-accent);border-radius:14px;padding:15px;text-align:center;font:600 17px var(--sans)}
.nav div span{white-space:nowrap}
"""

INTRO = ('<div class="intro"><div class="icons">'
         f'<figure>{app_icon(False, 110)}<figcaption>Hell</figcaption></figure>'
         f'<figure>{app_icon(True, 110)}<figcaption>Dunkel</figcaption></figure></div>'
         '<div><h1>Henoch Lesen – Entwurf</h1>'
         '<p>Eine eigene, kleine App nur für Erkenntnisse aus Büchern. Henoch bleibt bei Gebet und Bibel. '
         'Gestaltung, Symbole, Schriften und Aufbau der Seiten 1:1 wie Henoch. Drei Plätze in der Leiste, '
         'in der Mitte das Zeichen: die Hand mit der goldenen Feder. Konzept in <code>KONZEPT.md</code>. '
         'Die Texte sind Beispiele.</p>'
         + TOGGLE + '</div></div>\n')

if __name__ == '__main__':
    write_page(sys.argv[1], 'Henoch Lesen – Entwurf', INTRO, SCREENS, css=CSS + EXTRA)
    print('ok')
