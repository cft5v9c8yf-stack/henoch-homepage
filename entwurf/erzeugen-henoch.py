#!/usr/bin/env python3
"""Erzeugt entwurf/henoch-buecher.html: Bücher und Feder als Teil von Henoch.

Aufruf aus dem Repo-Stamm:  python3 entwurf/erzeugen-henoch.py entwurf/henoch-buecher.html
Farben, Schriften und Bausteine kommen aus erzeugen.py.
"""
import sys

from erzeugen import CSS, I, MARK_NAV, TOGGLE, app_icon, ic, write_page

# Henochs eigene Symbole für die Leiste, nach den Bildschirmfotos nachgezeichnet
I.update({
    'andacht': '<path d="M12 3c-2.6 4-5 8-5 18h10c0-10-2.4-14-5-18z"/><path d="M10 21c0-5.5.8-9.5 2-12.5 1.2 3 2 7 2 12.5"/>',
    'heute': '<path class="arc" d="M8.6 7.4a4.6 4.6 0 016.8 0M6.2 5.2a8 8 0 0111.6 0"/>'
             '<circle class="sun" cx="12" cy="9.6" r="1.7"/><path d="M3 12.5h18M12 12.5c-1.2 4-3.6 6.8-7 8.5M12 12.5c1.2 4 3.6 6.8 7 8.5"/>',
    'arena': '<path d="M12 3l7 3v6c0 4.5-3 7.6-7 9-4-1.4-7-4.5-7-9V6z"/><path d="M12 8v8M9 11h6"/>',
})

HNAV = [('Wort', 'bible'), ('Andacht', 'andacht'), ('Heute', 'heute'), ('Arena', 'arena'), ('Mehr', 'dots')]


def hnav(active):
    return '<nav class="nav">' + ''.join(
        f'<div{" class=on" if label == active else ""}>{ic(icon)}<span>{label}</span></div>'
        for label, icon in HNAV) + '</nav>'


def hheader(title, sub, back=False):
    b = f'<span class="back">{ic("back")}</span>' if back else ''
    return (f'<header class="hd"><div class="hd-row">{b}<h1>{title}</h1>'
            f'<span class="feather" title="Festhalten">{MARK_NAV}</span>'
            f'<span class="search">{ic("search")}</span></div><p class="date">{sub}</p></header>')


def hphone(body, active, num, title, text, fab=None, overlay=''):
    f = f'<div class="btn">{fab}</div>' if fab else ''
    return (f'<figure><div class="phone"><div class="screen">{body}</div>{f}{hnav(active)}{overlay}</div>'
            f'<figcaption><b>{num} · {title}</b>{text}</figcaption></figure>')


DATE = 'Freitag, 4. Dezember'


def book(title, author):
    return (f'<div class="card lc"><span class="dot">{ic("book")}</span><div class="tx"><h3>{title}</h3>'
            f'<p>{author}</p></div>{ic("chev", "chev")}</div>')


# ---------- 1 · Wort → Bücher ----------
wort = (hheader('Wort', DATE) +
        '<blockquote class="verse"><p>Dein Wort ist meines Fußes Leuchte und ein Licht auf meinem Wege.</p>'
        '<cite>Psalm 119,105</cite></blockquote>'
        '<div class="seg"><span>Bibel</span><span>Lehre</span><span class="on">Bücher</span></div>'
        '<p class="lbl">Ich lese gerade</p>' +
        book('Gemeinsames Leben', 'Dietrich Bonhoeffer') +
        book('Die Pilgerreise', 'John Bunyan') +
        '<p class="lbl">Gelesen</p>' +
        book('Pardon, ich bin Christ', 'C. S. Lewis') +
        book('Nachfolge', 'Dietrich Bonhoeffer') +
        f'<div class="addrow"><span class="plus">{ic("plus")}</span>Neues Buch</div>')


# ---------- 2 · Ein Buch ----------
def thought(text, meta, quote=None):
    q = f'<blockquote class="bq"><p>{quote}</p></blockquote>' if quote else ''
    return f'<div class="th">{q}<p class="tt2">{text}</p><p class="meta">{meta}</p></div>'


buch = (hheader('Wort', DATE, back=True) +
        '<div class="acts">' + ic('exp') + ic('del') + '</div>'
        '<h2 class="h2">Gemeinsames Leben</h2><p class="lead">Dietrich Bonhoeffer</p>'
        '<div class="seg fit"><span class="on">Ich lese gerade</span><span>Gelesen</span></div>'
        '<p class="lbl">Gedanken</p>' +
        thought('Gemeinschaft ist Geschenk, nicht Anspruch. Heute Abend mit Anna darüber reden.',
                'Heute · unterwegs') +
        thought('Nicht die Gemeinschaft lieben, die ich mir ausmale, sondern die Brüder, die Gott mir gibt.',
                f'2. Dez. · S. 24 · {ic("pin", "pinmark")}', quote='Christliche Bruderschaft ist nicht ein Ideal, das wir zu verwirklichen hätten, sondern es ist eine von Gott geschaffene Wirklichkeit in Christus, an der wir teilhaben dürfen.') +
        thought('Warum ich es lese: Wie leben wir als Hauskreis zusammen?', '27. Nov. · Vesper'))


# ---------- 3 · Die Feder ----------
heute_bg = (hheader('Heute', DATE) +
            '<div class="grid2" style="margin-top:22px">'
            '<div class="card gc"><p class="meta">05:30 · 45 Min.</p><h3>Stille Zeit</h3><p>abgeschlossen</p></div>'
            '<div class="card gc"><p class="meta">18:30 · 20:45</p><h3>Vesper und Nachtgebet</h3><p>offen</p></div></div>')

KEYS = ['qwertzuiopü', 'asdfghjklöä']


def keyboard():
    rows = ''.join('<div class="kr">' + ''.join(f'<span class="k">{c}</span>' for c in r) + '</div>' for r in KEYS)
    rows += ('<div class="kr"><span class="k fn">⇧</span>' + ''.join(f'<span class="k">{c}</span>' for c in 'yxcvbnm') +
             '<span class="k fn">⌫</span></div>')
    mic = '<svg class="i" viewBox="0 0 24 24"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11a6.5 6.5 0 0013 0M12 17.5V21"/></svg>'
    rows += (f'<div class="kr"><span class="k fn w">123</span><span class="k fn mic">{mic}</span>'
             '<span class="k space">Leerzeichen</span><span class="k fn w">Fertig</span></div>')
    return f'<div class="kb">{rows}</div>'


feder_sheet = ('<div class="dim"></div>'
               '<div class="qs"><div class="qs-top">'
               f'<span class="x">{ic("x")}</span><h2>Festhalten</h2><span class="ok">{ic("check")}</span></div>'
               '<div class="in qf">Gemeinschaft ist Geschenk, nicht Anspruch. Heute Abend mit Anna darüber reden.<span class="caret"></span></div>'
               '<p class="qlbl">Zu einem Buch <small>wenn du magst</small></p>'
               '<div class="chips"><span class="chip on">Gemeinsames Leben</span><span class="chip">Die Pilgerreise</span>'
               f'<span class="chip ghost">{ic("plus")}Bibelstelle</span></div></div>' + keyboard())

SCREENS = [
    ('Bücher und Feder in Henoch', [
        hphone(wort, 'Wort', 1, 'Wort → Bücher',
               'Bücher stehen in „Wort“ neben Bibel und Lehre, wo das Lesen schon zu Hause ist. Kein neuer Platz in der Leiste. '
               'Nur Titel und Autor, keine Zahlen. Oben rechts neu: die Feder neben der Lupe, auf jedem Bildschirm.'),
        hphone(buch, 'Wort', 2, 'Ein Buch',
               'Die Gedanken stehen im Vordergrund, nicht Titel oder Felder. Ein Zitat erscheint wie ein Leitvers in Henoch. '
               'Darunter nur, wann und wo: Seite, unterwegs oder Vesper.',
               fab='Gedanke zu diesem Buch'),
        hphone(heute_bg, 'Heute', 3, 'Die Feder',
               'Ein Tipp auf die Feder, egal wo: ein Feld, die Tastatur ist offen, das Mikrofon diktiert. '
               'Das Buch, das du gerade liest, steht zum Antippen darunter. Der Haken sichert. Abends kommt der Gedanke '
               'unter „Dank und Rückschau“ wieder.', overlay=feder_sheet),
    ]),
]

EXTRA = r"""
.hd .feather{display:flex;color:var(--muted)}
.hd .feather .mark{width:30px;height:30px;stroke-width:3.4}
.hd .feather .quill{fill:var(--icon-gold);stroke:none}
.hd .feather .hand{fill:var(--paper)}
.nav .sun{fill:var(--icon-gold);stroke:none}
.nav .arc{stroke:var(--muted);opacity:.55}
.nav .on .arc{stroke:var(--muted)}
.addrow{display:flex;align-items:center;gap:12px;margin-top:16px;font:600 15.5px var(--sans);color:var(--link)}
.addrow .plus{margin-top:0}
.th{padding:14px 0 13px;border-bottom:1px solid var(--rule)}
.lbl+.th{border-top:1px solid var(--rule)}
.tt2{font:400 17.5px/1.5 var(--serif)}
.th .meta{margin-top:5px;display:flex;align-items:center;gap:6px}
.th .pinmark{margin:0}
.bq{border-left:3px solid var(--rule);padding:1px 0 1px 12px;margin-bottom:8px}
.bq p{font:italic 400 16px/1.5 var(--serif);color:var(--muted)}
.gc .meta{margin-bottom:2px}
.gc h3{margin-top:2px}
/* Feder: Blatt über der Tastatur */
.qs{position:absolute;left:0;right:0;bottom:292px;background:var(--paper);border-radius:22px 22px 0 0;padding:16px 18px 16px}
.qs-top{display:flex;align-items:center;gap:12px;margin-bottom:12px}
.qs-top h2{flex:1;text-align:center;font:600 20px var(--serif)}
.qs-top .x{color:var(--muted);display:flex}
.qs-top .ok{color:var(--icon-gold);display:flex}
.qs-top .ok .i{width:30px;height:30px}
.qf{min-height:112px}
.qlbl{font:600 14px var(--sans);margin:14px 0 8px}
.qlbl small{font-weight:400;color:var(--muted)}
.chips{display:flex;gap:8px;flex-wrap:wrap}
.chip{display:inline-flex;align-items:center;gap:4px;padding:8px 14px;border-radius:999px;border:1.5px solid var(--rule);background:var(--sheet);font:600 14px var(--sans);color:var(--muted)}
.chip.on{background:var(--gold-soft);border-color:var(--gold);color:var(--ink)}
.chip.ghost{border-style:dashed;color:var(--link)}
.chip .i{width:16px;height:16px}
.kb{position:absolute;left:0;right:0;bottom:0;height:292px;background:var(--kbbg);padding:10px 4px 36px;display:flex;flex-direction:column;gap:11px}
.kr{display:flex;gap:5px;justify-content:center}
.k{flex:1;max-width:32px;height:43px;border-radius:6px;background:var(--kkey);box-shadow:0 1px 0 rgba(0,0,0,.3);display:grid;place-items:center;font:400 21px var(--sans);color:var(--ink)}
.kr:nth-child(2){padding:0 4px}
.k.fn{background:var(--kfn);max-width:44px;font-size:17px}
.k.w{max-width:64px;font-size:15px}
.k.space{max-width:none;flex:4;font-size:15px}
.k.mic{max-width:44px;color:var(--ink)}
.k.mic .i{width:22px;height:22px}
:root{--kbbg:#d1d4da;--kkey:#ffffff;--kfn:#adb2bc}
[data-theme=dark]{--kbbg:#2b2f37;--kkey:#4a4f58;--kfn:#3a3e46}
"""

INTRO = ('<div class="intro"><div class="icons">'
         f'<figure>{app_icon(False, 110)}<figcaption>Die Feder</figcaption></figure></div>'
         '<div><h1>Bücher und Feder in Henoch – Entwurf</h1>'
         '<p>Statt einer eigenen App bekommt Henoch zwei Dinge: Bücher unter „Wort“ und die Feder zum schnellen Festhalten. '
         'Alles andere bleibt, wie es ist. Gestaltung, Leiste und Texte wie in Henoch. Begründung in <code>ANALYSE.md</code>.</p>'
         + TOGGLE + '</div></div>\n')

if __name__ == '__main__':
    write_page(sys.argv[1], 'Henoch · Bücher und Feder – Entwurf', INTRO, SCREENS, css=CSS + EXTRA)
    print('ok')
