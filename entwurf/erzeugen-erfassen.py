#!/usr/bin/env python3
"""Erzeugt entwurf/erfassen.html: die Schreibseite von Henoch Lesen.

Aufruf aus dem Repo-Stamm:  python3 entwurf/erzeugen-erfassen.py entwurf/erfassen.html
Farben, Schriften und Symbole kommen aus erzeugen.py (1:1 Henoch).
"""
import sys

from erzeugen import CSS, I, MARK_NAV, TOGGLE, app_icon, ic, write_page

I.update({
    'shelf': '<path d="M4 4h4v16H4zM8 4h4v16H8z"/><path d="M13.5 6.2l3.8-1 3.7 13.6-3.8 1z"/>',
    'marker': '<path d="M14.5 4.5l5 5-8 8H6.5v-5z"/><path d="M12 7l5 5M4 21h9"/>',
    'olist': '<path d="M10 7h10M10 12h10M10 17h10"/><path d="M4 5.5h1.5V9M4 9h3M4 14.2c.4-.6 2.6-.7 2.6.6 0 .9-2.6 1.6-2.6 3.2h2.8"/>',
    'kbdown': '<rect x="3" y="4" width="18" height="11" rx="2"/><path d="M7 8h.01M10 8h.01M13 8h.01M16 8h.01M8 11.5h8M9.5 18.5L12 21l2.5-2.5"/>',
    'cross': '<path d="M12 3v18M7.5 8h9"/>',
    'indent': '<path d="M10 6h10M10 12h10M10 18h10M4 9l3 3-3 3"/>',
    'outdent': '<path d="M10 6h10M10 12h10M10 18h10M7 9l-3 3 3 3"/>',
    'chevd': '<path d="M7 10l5 5 5-5"/>',
    'tick': '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
})

NAV = [('Bücher', 'shelf'), ('Erkenntnisse', None), ('Mehr', 'dots')]


def nav(active):
    return '<nav class="nav">' + ''.join(
        f'<div{" class=on" if label == active else ""}>{MARK_NAV if icon is None else ic(icon)}<span>{label}</span></div>'
        for label, icon in NAV) + '</nav>'


def phone(body, num, title, text, extra='', cls=''):
    return (f'<figure><div class="phone {cls}">{body}{extra}</div>'
            f'<figcaption><b>{num} · {title}</b>{text}</figcaption></figure>')


# ---------------------------------------------------------------- Bausteine

def topbar(book='Gemeinsames Leben'):
    return ('<div class="ed-top">'
            f'<span class="ed-x" title="Schließen">{ic("x")}</span>'
            f'<span class="ed-book"><span class="spine"></span>{book}{ic("chevd")}</span>'
            f'<span class="ed-ok" title="Festhalten">{ic("check")}</span></div>')


def toolbar(on=()):
    def b(key, glyph, title):
        return f'<span class="tb{" on" if key in on else ""}" title="{title}">{glyph}</span>'
    return ('<div class="tbar">'
            + b('aa', '<b class="aa">Aa</b>', 'Textstil')
            + '<i class="sep"></i>'
            + b('b', '<b class="gl">F</b>', 'Fett')
            + b('i', '<i class="gl">K</i>', 'Kursiv')
            + b('m', ic('marker'), 'Markieren')
            + '<i class="sep"></i>'
            + b('ul', ic('list'), 'Liste')
            + b('q', '<b class="qq">“</b>', 'Zitat aus dem Buch')
            + b('ref', ic('cross'), 'Bibelstelle')
            + '<span class="tb end" title="Tastatur ausblenden">' + ic('kbdown') + '</span></div>')


KEYS = ['qwertzuiopü', 'asdfghjklöä']


def keyboard():
    rows = ''.join('<div class="kr">' + ''.join(f'<span class="k">{c}</span>' for c in r) + '</div>' for r in KEYS)
    rows += ('<div class="kr"><span class="k fn">⇧</span>' + ''.join(f'<span class="k">{c}</span>' for c in 'yxcvbnm') +
             '<span class="k fn">⌫</span></div>')
    rows += ('<div class="kr"><span class="k fn w">123</span>'
             '<span class="k space">Leerzeichen</span><span class="k fn w">Eingabe</span></div>')
    return f'<div class="kb">{rows}</div>'


QUOTE = ('Wer seinen Traum von einer christlichen Gemeinschaft mehr liebt als die christliche '
         'Gemeinschaft selbst, der wird zum Zerstörer jeder christlichen Gemeinschaft.')


def quote(page='26', text=QUOTE, cls=''):
    return (f'<figure class="bq {cls}"><span class="hang">“</span><blockquote>{text}</blockquote>'
            f'<figcaption>S. {page}</figcaption></figure>')


CARET = '<span class="caret"></span>'

# ---------------------------------------------------------------- 1 · Leeres Blatt

leer = ('<div class="wr">' + topbar() +
        '<div class="ed-page">'
        '<p class="ed-date">Samstag, 5. Dezember</p>'
        '<h2 class="ed-title ph">Titel</h2>'
        '<div class="ghosts">'
        '<span class="ghost"><b class="qq">“</b>Zitat aus dem Buch</span>'
        f'<span class="ghost">{ic("cross")}Bibelstelle</span></div>'
        f'<p class="ed-body ph">{CARET}Was nimmst du mit?</p>'
        '</div></div>' + toolbar() + keyboard())

# ---------------------------------------------------------------- 2 · Schreiben

schreiben = ('<div class="wr">' + topbar() +
             '<div class="ed-page scrolled">'
             '<p class="ed-date">Samstag, 5. Dezember</p>'
             '<h2 class="ed-title">Das Wunschbild muss zerbrechen</h2>' +
             quote() +
             '<div class="ed-body">'
             '<p>Ich liebe oft mein Bild vom Hauskreis mehr als die Männer, die <mark>Gott mir wirklich gegeben</mark> hat.</p>'
             '<h3>Was ich mitnehme</h3>'
             '<ul><li>Dankbar sein, <strong>bevor</strong> ich urteile</li>'
             f'<li>Am Dienstag zuerst zuhören{CARET}</li></ul>'
             '</div></div></div>' + toolbar(on=('ul',)) + keyboard())

# ---------------------------------------------------------------- 3 · Textstil

panel = ('<div class="panel">'
         '<div class="pn-head"><b>Textstil</b><span class="pn-x">' + ic('x') + '</span></div>'
         '<div class="styles">'
         '<span class="st t">Titel</span><span class="st h">Überschrift</span>'
         '<span class="st on">Text</span><span class="st q">Zitat</span></div>'
         '<div class="pn-row">'
         '<div class="grp4"><span class="pb on"><b class="gl">F</b></span><span class="pb"><i class="gl">K</i></span>'
         '<span class="pb"><u class="gl">U</u></span><span class="pb mk">' + ic('marker') + '</span></div>'
         '<div class="grp4 g2"><span class="pb">' + ic('list') + '</span><span class="pb">' + ic('olist') + '</span></div></div>'
         '<div class="pn-row">'
         '<div class="grp4 g2"><span class="pb">' + ic('outdent') + '</span><span class="pb">' + ic('indent') + '</span></div>'
         '<div class="grp4 g2 wide"><span class="pb txt">' + ic('cross') + 'Bibelstelle</span>'
         '<span class="pb txt"><b class="pg">S.</b>Seite</span></div></div>'
         '</div>')

stil = ('<div class="wr">' + topbar() +
        '<div class="ed-page scrolled2">'
        '<h2 class="ed-title">Das Wunschbild muss zerbrechen</h2>' +
        quote() +
        '<div class="ed-body"><p>Ich liebe oft mein Bild vom Hauskreis mehr als die Männer, die '
        '<mark>Gott mir wirklich gegeben</mark> hat. <strong class="sel">Dankbar sein</strong>' + CARET + '</p></div>'
        '</div></div>' + panel)

# ---------------------------------------------------------------- 4 · Buch wählen


def brow(title, author, on=False):
    t = f'<span class="tickmark">{ic("tick")}</span>' if on else ''
    return (f'<div class="brow{" on" if on else ""}"><span class="spine"></span><div><b>{title}</b>'
            f'<small>{author}</small></div>{t}</div>')


buchwahl_sheet = ('<div class="dim"></div><div class="sheet pick"><div class="grab"></div>'
                  '<h2 class="h2 tight">Zu welchem Buch?</h2>'
                  f'<div class="find">{ic("search")}<span>Buch suchen</span></div>'
                  '<p class="lbl">Ich lese gerade</p>' +
                  brow('Gemeinsames Leben', 'Dietrich Bonhoeffer', on=True) +
                  brow('Die Pilgerreise', 'John Bunyan') +
                  '<p class="lbl">Möchte ich lesen</p>' +
                  brow('Der Christ in der Gesellschaft', 'Hermann Bezzel') +
                  f'<div class="addrow"><span class="plus">{ic("plus")}</span>Neues Buch</div></div>')

buchwahl = ('<div class="wr">' + topbar() +
            '<div class="ed-page"><p class="ed-date">Samstag, 5. Dezember</p>'
            '<h2 class="ed-title">Das Wunschbild muss zerbrechen</h2>' + quote() + '</div></div>')

# ---------------------------------------------------------------- 5 · Fertig

fertig = ('<div class="view">'
          '<div class="v-top">'
          f'<span class="back">{ic("back")}</span><span class="v-src">Gemeinsames Leben</span>'
          f'<span class="v-acts">{ic("pin")}{ic("exp")}{ic("dots")}</span></div>'
          '<div class="ed-page v">'
          '<p class="ed-date">Samstag, 5. Dezember · Dietrich Bonhoeffer</p>'
          '<h2 class="ed-title">Das Wunschbild muss zerbrechen</h2>' +
          quote() +
          '<div class="ed-body">'
          '<p>Ich liebe oft mein Bild vom Hauskreis mehr als die Männer, die <mark>Gott mir wirklich gegeben</mark> hat.</p>'
          '<h3>Was ich mitnehme</h3>'
          '<ul><li>Dankbar sein, <strong>bevor</strong> ich urteile</li>'
          '<li>Am Dienstag zuerst zuhören</li></ul>'
          '<p class="refs"><span class="ref">Römer 12,10</span><span class="ref">Psalm 133,1</span></p>'
          '</div></div></div>' + nav('Bücher'))

SCREENS = [
    ('Eine Erkenntnis festhalten', [
        phone(leer, 1, 'Das leere Blatt',
              'Ein Tipp auf „Erkenntnis festhalten“ öffnet eine ganze Seite, kein Formular. Oben steht das Buch, das du gerade liest, '
              'schon gewählt. Der Cursor wartet im Text: Du kannst sofort losschreiben. Zitat und Bibelstelle sind leise Angebote, keine Pflichtfelder.'),
        phone(schreiben, 2, 'Schreiben',
              'Titel groß, darunter das Zitat wie eine Buchseite: goldenes Anführungszeichen am Rand, kursiv, die Seite klein darunter. '
              'Dein Text mit Überschrift, Liste, fett und dem goldenen Textmarker, wie die Farbstifte in der gedruckten Bibel. '
              'Die Leiste über der Tastatur bleibt beim Schreiben immer in Reichweite des Daumens.'),
        phone(stil, 3, 'Textstil',
              '„Aa“ öffnet anstelle der Tastatur alle Möglichkeiten: Titel, Überschrift, Text, Zitat; fett, kursiv, unterstrichen, '
              'Textmarker; Aufzählung und Nummern; einrücken; Bibelstelle und Seite. Was an der Schreibstelle gilt, ist gold umrandet.'),
    ]),
    ('', [
        phone(buchwahl, 4, 'Buch wählen',
              'Ein Tipp auf das Buch oben öffnet die Auswahl: zuerst, was du gerade liest, dann, was du lesen möchtest. '
              'Ein neues Buch legst du hier an, ohne die Seite zu verlassen.', extra=buchwahl_sheet),
        phone(fertig, 5, 'Festgehalten',
              'Der goldene Haken sichert. So steht die Erkenntnis dann da: ruhig wie eine Buchseite, die Bibelstellen in Gold am Ende. '
              'Oben anheften, exportieren und mehr.'),
    ]),
]

EXTRA = r"""
/* ------------------------------------------------ Schreibseite */
.wr,.view{position:absolute;inset:0;background:var(--paper)}
.ed-top{position:relative;z-index:2;background:var(--paper);display:flex;align-items:center;justify-content:space-between;padding:22px 16px 10px}
.ed-x,.ed-ok{width:44px;height:44px;display:grid;place-items:center;border-radius:50%}
.ed-x{color:var(--muted)}
.ed-ok{color:var(--icon-gold)}
.ed-ok .i{width:32px;height:32px;stroke-width:1.6}
.ed-book{display:inline-flex;align-items:center;gap:8px;padding:7px 10px 7px 8px;border-radius:999px;background:var(--sheet);
  border:1px solid var(--rule);font:600 15px var(--sans);color:var(--ink);box-shadow:0 1px 4px rgba(20,25,35,.05)}
.ed-book .i{width:16px;height:16px;color:var(--muted)}
.spine{width:12px;height:18px;border-radius:2px 3px 3px 2px;background:linear-gradient(90deg,var(--icon-gold) 0 3px,var(--gold-soft) 3px);
  box-shadow:inset 0 0 0 1px var(--icon-gold);flex:none}
.ed-page{padding:10px 26px 0}
.ed-page.scrolled{margin-top:-112px}
.ed-page.scrolled2{margin-top:-96px}
.ed-date{font:400 13.5px var(--sans);color:var(--muted);letter-spacing:.02em}
.ed-title{font:600 27px/1.22 var(--serif);margin-top:6px;letter-spacing:-.005em}
.ed-title.ph{color:var(--muted);opacity:.45}
.ghosts{display:flex;gap:8px;margin:18px 0 22px}
.ghost{display:inline-flex;align-items:center;gap:6px;padding:7px 13px 7px 11px;border-radius:999px;border:1px dashed var(--field);
  font:600 14px var(--sans);color:var(--link)}
.ghost .i{width:16px;height:16px}
.ghost .qq{font:600 24px/0 var(--serif);color:var(--icon-gold);margin-top:10px}
.ed-body{font:400 18px/1.62 var(--serif);margin-top:14px}
.ed-body.ph{color:var(--muted)}
.ed-body p+p{margin-top:10px}
.ed-body h3{font:600 20px/1.3 var(--serif);margin:16px 0 4px}
.ed-body ul{padding-left:0;list-style:none}
.ed-body li{position:relative;padding-left:22px;margin-top:4px}
.ed-body li::before{content:'';position:absolute;left:4px;top:.72em;width:6px;height:6px;border-radius:50%;background:var(--icon-gold)}
.ed-body strong{font-weight:600}
mark{background:linear-gradient(transparent 52%,var(--gold-soft) 52%);color:inherit;box-shadow:inset 0 -2px 0 var(--icon-gold);padding:0 1px}
[data-theme=dark] mark{background:linear-gradient(transparent 45%,rgba(217,174,0,.28) 45%);box-shadow:none}
.sel{background:rgba(167,129,0,.22);border-radius:2px}
.caret{display:inline-block;width:2px;height:1.15em;background:var(--icon-gold);vertical-align:-3px;margin-left:1px}

/* Zitat aus dem Buch: wie eine gesetzte Seite */
.bq{position:relative;margin:20px 0 6px;padding:2px 0 0 24px;width:auto}
.bq .hang{position:absolute;left:-6px;top:-6px;font:600 56px/1 var(--serif);color:var(--icon-gold)}
.bq blockquote{font:italic 400 18.5px/1.55 var(--serif);color:var(--ink)}
.bq figcaption{margin-top:8px;font:600 12.5px var(--sans);letter-spacing:.14em;color:var(--link);text-transform:uppercase}

/* Leiste über der Tastatur */
.tbar{position:absolute;left:0;right:0;bottom:262px;height:54px;background:var(--navbg);border-top:1px solid var(--rule);
  display:flex;align-items:center;gap:2px;padding:0 8px}
.tb{width:40px;height:40px;display:grid;place-items:center;border-radius:12px;color:var(--ink);border:1.5px solid transparent}
.tb .i{width:22px;height:22px}
.tb.on{background:var(--gold-soft);border-color:var(--gold)}
.tb.end{margin-left:auto;color:var(--muted)}
.gl{font-family:var(--serif);font-size:20px;line-height:1}
b.gl{font-weight:600}
i.gl{font-style:italic;font-weight:400;font-size:21px}
u.gl{font-size:19px}
.aa{font:600 17px var(--serif);letter-spacing:-.02em}
.tbar .qq{font:600 34px/0 var(--serif);margin-top:16px}
.sep{width:1px;height:22px;background:var(--rule);margin:0 4px}

/* Tastatur */
.kb{position:absolute;left:0;right:0;bottom:0;height:262px;background:var(--kbbg);padding:10px 4px 34px;display:flex;flex-direction:column;gap:10px}
.kr{display:flex;gap:5px;justify-content:center}
.k{flex:1;max-width:32px;height:42px;border-radius:6px;background:var(--kkey);box-shadow:0 1px 0 rgba(0,0,0,.3);display:grid;place-items:center;font:400 20px var(--sans);color:var(--ink)}
.kr:nth-child(2){padding:0 4px}
.k.fn{background:var(--kfn);max-width:44px;font-size:17px}
.k.w{max-width:110px;font-size:14px}
.k.w:first-child{max-width:72px}
.k.space{max-width:none;flex:4;font-size:15px}
:root{--kbbg:#d1d4da;--kkey:#ffffff;--kfn:#adb2bc}
[data-theme=dark]{--kbbg:#2b2f37;--kkey:#4a4f58;--kfn:#3a3e46}

/* Textstil anstelle der Tastatur */
.panel{position:absolute;left:0;right:0;bottom:0;height:316px;background:var(--navbg);border-top:1px solid var(--rule);
  border-radius:22px 22px 0 0;box-shadow:0 -6px 24px rgba(20,25,35,.08);padding:14px 16px 30px}
.pn-head{display:flex;align-items:center;justify-content:space-between;margin-bottom:14px}
.pn-head b{font:600 19px var(--serif)}
.pn-x{width:32px;height:32px;border-radius:50%;background:var(--paper);display:grid;place-items:center;color:var(--muted)}
.pn-x .i{width:18px;height:18px}
.styles{display:grid;grid-template-columns:.9fr 1.3fr .85fr .9fr;gap:6px}
.st{text-align:center;white-space:nowrap;padding:10px 2px;border-radius:12px;border:1.5px solid var(--rule);background:var(--sheet);color:var(--ink);font:400 15px var(--serif)}
.st.t{font:600 18px/1.1 var(--serif);padding:9px 2px}
.st.h{font:600 13.5px/1.5 var(--serif)}
.st.q{font-style:italic}
.st.on{background:var(--gold-soft);border-color:var(--gold)}
.pn-row{display:flex;gap:10px;margin-top:12px}
.grp4{flex:1.4;display:flex;background:var(--sheet);border:1px solid var(--rule);border-radius:14px;padding:3px;gap:2px}
.grp4.g2{flex:1}
.grp4.wide{flex:1.7}
.pb{flex:1;height:44px;display:grid;place-items:center;border-radius:11px;border:1.5px solid transparent;color:var(--ink)}
.pb .i{width:22px;height:22px}
.pb.on{background:var(--gold-soft);border-color:var(--gold)}
.pb.mk{color:var(--icon-gold)}
.pb.txt{display:flex;gap:6px;font:600 14px var(--sans)}
.pb.txt .i{width:18px;height:18px;color:var(--icon-gold)}
.pg{font:600 15px var(--serif);color:var(--icon-gold)}

/* Buch wählen */
.sheet.pick{padding-bottom:34px}
.find{display:flex;align-items:center;gap:10px;margin-top:14px;padding:11px 14px;border-radius:12px;background:var(--sheet);border:1px solid var(--rule);
  color:var(--muted);font:400 16px var(--sans)}
.find .i{width:20px;height:20px}
.pick .lbl{margin:20px 0 6px}
.brow{display:flex;align-items:center;gap:14px;padding:12px 4px;border-bottom:1px solid var(--rule)}
.brow .spine{width:16px;height:24px}
.brow div{flex:1}
.brow b{display:block;font:600 17px/1.3 var(--serif)}
.brow small{font:400 14px var(--sans);color:var(--muted)}
.tickmark{color:var(--icon-gold)}
.addrow{display:flex;align-items:center;gap:12px;margin-top:14px;font:600 15.5px var(--sans);color:var(--link)}
.addrow .plus{margin-top:0}

/* Fertig */
.v-top{display:flex;align-items:center;gap:12px;padding:26px 18px 6px}
.v-top .back{color:var(--icon-gold);display:flex}
.v-top .back .i{width:26px;height:26px}
.v-src{flex:1;font:600 15px var(--sans);color:var(--muted)}
.v-acts{display:flex;gap:20px;color:var(--icon-gold)}
.v-acts .i{width:24px;height:24px}
.ed-page.v{padding-top:14px}
.refs{display:flex;gap:16px;margin-top:18px !important;padding-top:14px;border-top:1px solid var(--rule)}
.ref{font:600 14.5px var(--sans);color:var(--link)}
"""

INTRO = ('<div class="intro"><div class="icons">'
         f'<figure>{app_icon(False, 96)}<figcaption>Henoch Lesen</figcaption></figure></div>'
         '<div><h1>Eine Erkenntnis festhalten – Entwurf</h1>'
         '<p>Die Erfassung als ganze Schreibseite statt als Formular. Ein Blatt Papier, ein Titel, das Zitat gesetzt wie in einem Buch, '
         'dein Text mit richtiger Formatierung. Die Werkzeuge liegen über der Tastatur in Reichweite des Daumens, '
         'alles Weitere hinter „Aa“. Farben, Schriften und Symbole wie in Henoch. Die Texte sind Beispiele.</p>'
         + TOGGLE + '</div></div>\n')

if __name__ == '__main__':
    write_page(sys.argv[1], 'Henoch Lesen – Erkenntnis festhalten', INTRO, SCREENS, css=CSS + EXTRA)
    print('ok')
