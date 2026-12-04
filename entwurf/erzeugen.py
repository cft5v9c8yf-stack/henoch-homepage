#!/usr/bin/env python3
"""Erzeugt entwurf/notizen.html – Entwurf der Notiz-App im Henoch-Design."""
import sys


# ---------- Symbole (Linien wie in Henoch, 24er Raster) ----------
I = {
    'search': '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L20 20"/>',
    'back': '<path d="M20 12H5M11 6l-6 6 6 6"/>',
    'chev': '<path d="M9 6l6 6-6 6"/>',
    'down': '<path d="M6 9l6 6 6-6"/>',
    'x': '<path d="M6 6l12 12M18 6L6 18"/>',
    'plus': '<path d="M12 6v12M6 12h12"/>',
    'check': '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l3 3 5-6"/>',
    'pin': '<path d="M9 3h6l-1 6 3 3H7l3-3zM12 12v8"/>',
    'arch': '<rect x="3" y="4" width="18" height="4" rx="1"/><path d="M5 8v11h14V8M10 12h4"/>',
    'exp': '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M12 17v-6M9.5 13.5L12 11l2.5 2.5"/>',
    'del': '<path d="M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13M10 11v6M14 11v6"/>',
    'down2': '<path d="M12 4v11M7.5 10.5L12 15l4.5-4.5M5 20h14"/>',
    'sunrise': '<path d="M3 18h18M7 18a5 5 0 0110 0M12 4v6M9.5 7.5L12 10l2.5-2.5"/>',
    'phone': '<rect x="7" y="3" width="10" height="18" rx="2"/><path d="M11 18h2"/>',
    'pen': '<path d="M5 19l1-4L16 5l3 3L9 18z"/><path d="M14 7l3 3M4 21h7"/>',
    'book': '<path d="M3 5.5C5.5 4.5 8.5 4.6 12 6.5c3.5-1.9 6.5-2 9-1V19c-2.5-1-5.5-.9-9 1-3.5-1.9-6.5-2-9-1z"/><path d="M12 6.5V20"/>',
    'books': '<path d="M4 4h4v16H4zM8 4h4v16H8z"/><path d="M13.5 6.2l3.8-1 3.7 13.6-3.8 1z"/>',
    'page': '<path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4M9 12h7M9 16h5"/>',
    'bible': '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M12 7v8M9 10h6"/>',
    'dots': '<circle cx="5" cy="12" r="1.2"/><circle cx="12" cy="12" r="1.2"/><circle cx="19" cy="12" r="1.2"/>',
    'head': '<path d="M3 7V5h11v2M8.5 5v14M6.5 19h4"/><path d="M14 12v-1.5h7V12M17.5 10.5V19M16 19h3"/>',
    'quote': '<path d="M10 7H6v5h4v1c0 2-1 3.5-3 4.5M19 7h-4v5h4v1c0 2-1 3.5-3 4.5"/>',
    'list': '<path d="M10 7h10M10 12h10M10 17h10"/><circle cx="5" cy="7" r="1"/><circle cx="5" cy="12" r="1"/><circle cx="5" cy="17" r="1"/>',
}


def ic(name, cls=''):
    return f'<svg class="i {cls}" viewBox="0 0 24 24" aria-hidden="true">{I[name]}</svg>'


# Zeichen der App: Hand mit Feder (klein, für die Mitte der Leiste)
MARK_NAV = ('<svg class="i mark" viewBox="4 3 56 56" aria-hidden="true">'
            '<path class="quill" d="M27 32C30 21 39 11 54 5C52 19 43 28 29 33Z"/>'
            '<path d="M14 52L46 18"/>'
            '<path class="hand" d="M21 44C25 40 29 37 34 37C39 37 44 40 49 43L55 46L51 56C46 56 40 56 36 55'
            'C34 54 33 53 32 52C28 51 24 49 21 47C20 46 20 45 21 44Z"/>'
            '<path d="M32 52C31 49 28 47 25 46"/><path d="M7 55H24"/></svg>')

# App-Symbol (groß), hell und dunkel
def app_icon(dark=False, size=180):
    c = (dict(bg='#131a26', ink='#E8E3D8', gold='#D9AE00', hand='#242832') if dark else
         dict(bg='#F6F4EF', ink='#1D2330', gold='#C49C00', hand='#E8E3DB'))
    cid = 'clip' + ('d' if dark else 'l') + str(size)
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 64 64" role="img" aria-label="App-Symbol: Hand mit Feder">'
            f'<defs><clipPath id="{cid}"><rect width="64" height="64" rx="14"/></clipPath></defs>'
            f'<rect width="64" height="64" rx="14" fill="{c["bg"]}"/>'
            f'<g clip-path="url(#{cid})" stroke="{c["ink"]}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M28 33C31 21 40 11 55 5C53 19 44 29 30 34Z" fill="{c["gold"]}" stroke="none"/>'
            f'<path d="M13 53L48 16" fill="none"/>'
            f'<path d="M21 44C25 40 29 37 34 37C39 37 43 40 48 43C54 46 60 49 66 51V66C58 63 50 61 44 60'
            f'C38 59 34 56 32 52C28 51 24 49 21 47C20 46 20 45 21 44Z" fill="{c["hand"]}"/>'
            f'<path d="M32 52C31 49 28 47 25 46" fill="none"/>'
            f'<path d="M5 56H25" stroke-width="3"/></g></svg>')


NAV = [('Notizen', 'page'), ('Bücher', 'books'), ('Heute', None), ('Stellen', 'bible'), ('Mehr', 'dots')]


def nav(active):
    out = []
    for label, icon in NAV:
        cls = ' class="on"' if label == active else ''
        sym = MARK_NAV if icon is None else ic(icon)
        out.append(f'<div{cls}>{sym}<span>{label}</span></div>')
    return '<nav class="nav">' + ''.join(out) + '</nav>'


def header(title, sub, back=False, search=True):
    b = f'<span class="back">{ic("back")}</span>' if back else ''
    s = f'<span class="search">{ic("search")}</span>' if search else ''
    return f'<header class="hd"><div class="hd-row">{b}<h1>{title}</h1>{s}</div><p class="date">{sub}</p></header>'


def acts(names):
    return '<div class="acts">' + ''.join(ic(n) for n in names) + '</div>'


def phone(body, active, num, title, text, fab=None, overlay='', scroll=0):
    f = f'<div class="btn">{fab}</div>' if fab else ''
    st = f' style="top:-{scroll}px"' if scroll else ''
    return (f'<figure><div class="phone"><div class="screen"{st}>{body}</div>{f}{nav(active)}{overlay}</div>'
            f'<figcaption><b>{num} · {title}</b>{text}</figcaption></figure>')


def entry(title, meta, pinned=False, cls=''):
    p = ic('pin', 'pinmark') if pinned else ''
    return f'<div class="entry {cls}"><h3>{title}{p}</h3><p class="meta">{meta}</p></div>'


def ref(t):
    return f'<span class="ref">{t}</span>'


DATE = 'Freitag, 4. Dezember'
TAG = 'Freitag, 4. Dezember 2026'

# ---------- 1 Heute ----------
heute = (header('Heute', DATE) +
         '<blockquote class="verse"><p>Maria aber behielt alle diese Worte und bewegte sie in ihrem Herzen.</p>'
         '<cite>Lukas 2,19</cite></blockquote>'
         '<p class="lbl">Neue Notiz</p>'
         '<div class="grid2">'
         f'<div class="card gc"><div class="tt">{ic("pen")}<h3>Gedanke</h3></div><p>Frei geschrieben: ein Einfall, ein Dank, eine Bitte</p>{ic("chev","chev")}</div>'
         f'<div class="card gc"><div class="tt">{ic("book")}<h3>Lesenotiz</h3></div><p>Zu Bibel, Buch oder Predigt</p>{ic("chev","chev")}</div>'
         '</div>'
         '<p class="lbl">Angeheftet</p>' +
         ''.join(f'<div class="card pinned">{ic("pin","pin")}<h3>{t}</h3><p class="meta">{m}</p></div>' for t, m in [
             ('Harren, nicht hetzen', f'4. Dez. · {ref("Psalm 27,14")}'),
             ('Fürbitte diese Woche', '1. Dez.'),
             ('Gemeinschaft ist Geschenk', '2. Dez. · Gemeinsames Leben, S. 24')]))

# ---------- 2 Notizen ----------
swipe_l = ('<div class="sw l"><div class="under"><div class="act">' + ic('arch') + '<span>Archivieren</span></div>'
           '<div class="act del">' + ic('del') + '<span>Löschen</span></div></div>' +
           entry('Gemeinschaft ist Geschenk', '2. Dez. · Gemeinsames Leben, S. 24') + '</div>')
notizen_list = (
    '<p class="month first">Dezember</p>' +
    entry('Stille vor dem Tag', f'4. Dez. · {ref("Psalm 27,14")}') +
    entry('Harren, nicht hetzen', f'4. Dez. · {ref("Psalm 27,14")}', pinned=True) +
    entry('Nach dem Gespräch mit Thomas', '3. Dez.'))
notizen = (header('Notizen', DATE) +
           '<div class="seg"><span class="on">Alle</span><span>Gedanken</span><span>Lesenotizen</span></div>' +
           notizen_list + swipe_l +
           entry('Fürbitte diese Woche', '1. Dez.', pinned=True) +
           '<p class="month">November</p>' +
           entry('Der Vater läuft entgegen', f'29. Nov. · Predigt · {ref("Lukas 15,11–32")}') +
           entry('Kein Wunschbild', '29. Nov. · Gemeinsames Leben, S. 17'))

# ---------- 3 Neue Notiz (Auswahl) ----------
neu_bg = (header('Notizen', DATE) +
          '<div class="seg"><span class="on">Alle</span><span>Gedanken</span><span>Lesenotizen</span></div>' +
          notizen_list)
neu_sheet = ('<div class="dim"></div><div class="sheet"><div class="grab"></div>'
             '<h2 class="h2 tight">Neue Notiz</h2><p class="lead">Was möchtest du festhalten?</p>'
             f'<div class="card lc">{"<span class=dot>" + ic("pen") + "</span>"}<div class="tx"><h3>Gedanke</h3>'
             f'<p>Frei geschrieben: ein Einfall, ein Dank, eine Bitte</p></div>{ic("chev","chev")}</div>'
             f'<div class="card lc">{"<span class=dot>" + ic("book") + "</span>"}<div class="tx"><h3>Lesenotiz</h3>'
             f'<p>Zu Bibel, Buch oder Predigt</p></div>{ic("chev","chev")}</div></div>')

# ---------- 4 Gedanke ----------
def fmt_bar(active=None):
    items = [('head', '<b class="tt">T<small>t</small></b>', 'Überschrift'), ('bold', '<b>F</b>', 'Fett'),
             ('ital', '<i>K</i>', 'Kursiv'), ('quote', '<b class="qq">“</b>', 'Zitat'), ('list', ic('list'), 'Liste')]
    out = ''.join(f'<span class="{k}{" on" if k == active else ""}" title="{t}">{g}</span>' for k, g, t in items)
    return f'<div class="fmt">{out}</div>'


gedanke = (header('Notizen', DATE, back=True) + acts(['check', 'pin', 'arch', 'exp', 'del']) +
           f'<h2 class="dh">{TAG}</h2><p class="dmeta">Gedanke</p>'
           '<label class="fl">Titel</label><div class="in">Stille vor dem Tag</div>'
           '<label class="fl">Bibelstelle <small>wenn du magst</small></label>'
           f'<div class="inrow"><div class="in">Ps 27,14</div>{ic("x","x")}</div><p class="parsed">Psalm 27,14</p>'
           f'<span class="plus">{ic("plus")}</span>'
           '<label class="fl">Was dich bewegt</label>'
           + fmt_bar('bold') + '<div class="ed"><div class="tx">'
           '<p>Früh aufgestanden, bevor das Haus wach war. Erst das Wort, dann das Telefon.</p>'
           '<h4>Was ich mitnehme</h4>'
           '<ul><li><strong>Zuerst Ihn</strong>, dann den Tag</li>'
           '<li>Unruhe benennen und abgeben</li></ul>'
           '<blockquote>Harre des HERRN! Sei getrost und unverzagt und harre des HERRN!</blockquote>'
           '<p>Das will ich heute <strong class="sel">festhalten</strong><span class="caret"></span></p>'
           '</div></div>')

# ---------- 5 Lesenotiz · Bibel ----------
les_bibel = (header('Notizen', DATE, back=True) + acts(['check', 'pin', 'arch', 'exp', 'del']) +
             f'<h2 class="dh">{TAG}</h2><p class="dmeta">Lesenotiz</p>'
             '<label class="fl">Quelle</label>'
             '<div class="seg"><span class="on">Bibel</span><span>Buch</span><span>Predigt</span></div>'
             '<label class="fl">Bibelstelle</label>'
             f'<div class="inrow"><div class="in">Ps 27,14</div>{ic("x","x")}</div><p class="parsed">Psalm 27,14</p>'
             f'<span class="plus">{ic("plus")}</span>'
             '<label class="fl">Titel <small>wenn du magst</small></label><div class="in">Harren, nicht hetzen</div>'
             '<label class="fl">Beobachtung – was steht da?</label>'
             '<div class="ed"><div class="tx"><p>Dreimal „harre“, dazwischen „sei getrost“. Warten ist hier kein Stillstand, sondern Vertrauen.</p></div></div>'
             '<label class="fl">Anwendung – was folgt für mich?</label>'
             + fmt_bar() + '<div class="ed"><div class="tx">'
             '<p>Heute will ich Ihm zuerst meine Unruhe bringen<span class="caret"></span></p></div></div>')

# ---------- 6 Lesenotiz · Buch ----------
les_buch = (header('Bücher', DATE, back=True) + acts(['check', 'pin', 'arch', 'exp', 'del']) +
            f'<h2 class="dh">{TAG}</h2><p class="dmeta">Lesenotiz</p>'
            '<label class="fl">Quelle</label>'
            '<div class="seg"><span>Bibel</span><span class="on">Buch</span><span>Predigt</span></div>'
            '<label class="fl">Buch</label>'
            f'<div class="in sel"><span>Gemeinsames Leben · Bonhoeffer</span>{ic("down")}</div>'
            '<label class="fl">Seite</label><div class="in short">24</div>'
            '<label class="fl">Zitat <small>wörtlich, wenn du magst</small></label>'
            '<div class="ed"><div class="tx ph">Den Satz abschreiben, der dich getroffen hat</div></div>'
            '<label class="fl">Gedanke – was bleibt?</label>'
            + fmt_bar() + '<div class="ed"><div class="tx">'
            '<p>Gemeinschaft ist nicht selbstverständlich, sondern Geschenk. Dankbar sein für die Brüder am Dienstag.<span class="caret"></span></p></div></div>'
            '<label class="fl">Bibelstelle <small>wenn du magst</small></label>'
            f'<span class="plus">{ic("plus")}</span>')

# ---------- 7 Bücher ----------
def book_card(t, s):
    return (f'<div class="card lc"><span class="dot">{ic("book")}</span><div class="tx"><h3>{t}</h3><p>{s}</p></div>'
            f'{ic("chev","chev")}</div>')

buecher = (header('Bücher', DATE) +
           '<p class="lbl">Ich lese gerade</p>' +
           book_card('Gemeinsames Leben', 'Dietrich Bonhoeffer') +
           book_card('Die Pilgerreise', 'John Bunyan') +
           '<p class="lbl">Gelesen</p>' +
           book_card('Pardon, ich bin Christ', 'C. S. Lewis') +
           book_card('Nachfolge', 'Dietrich Bonhoeffer'))

# ---------- 8 Buch ----------
buch = (header('Bücher', DATE, back=True) + acts(['exp', 'del']) +
        '<h2 class="h2">Gemeinsames Leben</h2><p class="lead">Dietrich Bonhoeffer</p>'
        '<div class="seg fit"><span class="on">Ich lese gerade</span><span>Gelesen</span></div>'
        '<p class="lbl">Notizen</p>' +
        entry('Gemeinschaft ist Geschenk', '2. Dez. · S. 24', pinned=True, cls='first') +
        entry('Kein Wunschbild', '29. Nov. · S. 17') +
        entry('Warum ich es lese', '27. Nov. · S. 9'))

# ---------- 9 Stellen ----------
def bk(name, rows):
    r = ''.join(f'<div class="rw"><span>{a}</span><small>{ic("chev")}</small></div>' for a in rows)
    return f'<div class="card bk"><h3>{name}</h3>{r}</div>'

stellen = (header('Stellen', DATE) +
           '<p class="lead">Alle Bibelstellen aus deinen Notizen, geordnet wie die Bibel.</p>'
           '<p class="lbl">Altes Testament</p>' +
           bk('Psalmen', ['Psalm 27,14', 'Psalm 119,105']) +
           bk('Jesaja', ['Jesaja 40,31']) +
           '<p class="lbl">Neues Testament</p>' +
           bk('Matthäus', ['Matthäus 7,13']) +
           bk('Lukas', ['Lukas 2,19', 'Lukas 15,11–32']))

# ---------- 10 Suche ----------
suche = (header('Suche', DATE, back=True, search=False) +
         '<div class="in search-in">Ps 27<span class="caret"></span></div>'
         
         '<p class="lbl">Stellen</p>' +
         bk('Psalmen', ['Psalm <mark>27</mark>,14']) +
         '<p class="lbl">Notizen</p>' +
         entry('Stille vor dem Tag', '4. Dez. · <span class="ref"><mark>Psalm 27</mark>,14</span>', cls='first') +
         entry('Harren, nicht hetzen', '4. Dez. · <span class="ref"><mark>Psalm 27</mark>,14</span>'))

# ---------- 11 Mehr ----------
def gc(icon, t, s, go=False):
    return (f'<div class="card gc"><div class="tt">{ic(icon)}<h3>{t}</h3></div><p>{s}</p>{ic("chev" if go else "down","chev")}</div>')

mehr = (header('Mehr', 'Henoch Notizen') +
        '<p class="lead">Deine Notizen liegen nur auf diesem Gerät. Es gibt kein Konto und keine Übertragung.</p>'
        '<p class="lbl">Deine Notizen</p><div class="grid2">' +
        gc('arch', 'Archiv', 'Abgelegte Notizen', go=True) + gc('exp', 'Exportieren', 'Als Text, PDF oder Sicherung') +
        '</div><p class="lbl">Deine Daten</p><div class="grid2">' +
        gc('check', 'Speicherung', 'Zugesagt') + gc('down2', 'Sicherung einspielen', 'Aus einer Datei') +
        gc('del', 'Alles löschen', 'Alle Notizen und Bücher') +
        '</div><p class="lbl">Die App</p><div class="grid2">' +
        gc('sunrise', 'Farbschema', 'System') + gc('phone', 'App installieren', 'Android und iPhone') +
        '</div><p class="motto">Sola scriptura · Sola gratia · Sola fide · Solus Christus</p>')

SCREENS = [
    ('Ankommen', [
        phone(heute, 'Heute', 1, 'Heute',
              'Mitte der Leiste, Startbildschirm. Ein Leitvers, der bewusste Einstieg in eine neue Notiz, '
              'darunter die angehefteten Notizen (höchstens fünf).'),
        phone(notizen, 'Notizen', 2, 'Notizen',
              'Je Notiz nur Titel, Datum und Quelle. Gezeigt: eine Zeile nach links gewischt (archivieren, löschen). '
              'Nach rechts gewischt: anheften.', fab='Neue Notiz'),
        phone(neu_bg, 'Notizen', 3, 'Neue Notiz',
              'Der Knopf „Neue Notiz“ fragt zuerst, was du festhalten willst. Zwei Arten, nicht mehr. '
              'Tippen außerhalb schließt.', overlay=neu_sheet),
    ]),
    ('Erfassen', [
        phone(gedanke, 'Notizen', 4, 'Gedanke',
              'Aufbau wie das Tagebuch in Henoch: Symbolzeile (Speichern, Anheften, Archivieren, Exportieren, Löschen), '
              'Titel, Bibelstelle, Text.'),
        phone(gedanke, 'Notizen', 5, 'Gedanke beim Schreiben',
              'Nach unten gescrollt. Die Formatierung steht oben über dem Textfeld, als Umschalter wie in Henoch: '
              'Überschrift, Fett, Kursiv, Zitat, Liste. Aktiv ist gold umrandet.', scroll=340),
        phone(les_bibel, 'Notizen', 6, 'Lesenotiz · Bibel',
              'Bibelstelle, Beobachtung, Anwendung. Die Stelle wird frei getippt, auch abgekürzt. '
              'Was erkannt wird, steht in Gold darunter. Keine Bibel eingebaut.'),
        phone(les_buch, 'Bücher', 7, 'Lesenotiz · Buch',
              'Buch aus deiner Liste, Seite, Zitat, Gedanke. Bei „Predigt“: Predigttext, Prediger, Kernaussage, Mitnehmen. '
              'In jedem Textfeld erscheint beim Schreiben dieselbe Formatierung.'),
    ]),
    ('Lesen und Finden', [
        phone(buecher, 'Bücher', 8, 'Bücher',
              'Was du liest und was du gelesen hast. Ohne Seitenzahlen und Fortschritt. Ein neues Buch braucht nur Titel und Autor.',
              fab='Neues Buch'),
        phone(buch, 'Bücher', 9, 'Ein Buch',
              'Alle Lesenotizen zu diesem Buch. Oben: „Ich lese gerade“ oder „Gelesen“.',
              fab='Notiz zu diesem Buch'),
        phone(stellen, 'Stellen', 10, 'Stellen',
              'Jede Bibelstelle aus deinen Notizen, in der Reihenfolge der Bibel. Ein Tipp zeigt alle Notizen dazu. '
              'Das ersetzt Ordner und Schlagworte.'),
        phone(suche, 'Heute', 11, 'Suche',
              'Über die Lupe oben rechts, wie in Henoch. Ein Feld für Text, Titel, Bibelstellen (auch „Ps 27“), Bücher und Autoren.'),
        phone(mehr, 'Mehr', 12, 'Mehr',
              'Archiv, Export, Sicherung, Farbschema. Gleicher Aufbau wie „App und Daten“ in Henoch.'),
    ]),
]

CSS = r"""
@font-face{font-family:'Literata';font-weight:400;src:url('FONT:literata-latin-400-normal.woff2') format('woff2')}
@font-face{font-family:'Literata';font-weight:600;src:url('FONT:literata-latin-600-normal.woff2') format('woff2')}
@font-face{font-family:'Literata';font-style:italic;font-weight:400;src:url('FONT:literata-latin-400-italic.woff2') format('woff2')}
@font-face{font-family:'Source Sans 3';font-weight:400;src:url('FONT:source-sans-3-latin-400-normal.woff2') format('woff2')}
@font-face{font-family:'Source Sans 3';font-weight:600;src:url('FONT:source-sans-3-latin-600-normal.woff2') format('woff2')}
:root{
  --paper:#f6f4ef;--sheet:#fff;--ink:#1d2330;--muted:#636a76;--rule:#ddd8ce;--field:#8a8478;
  --rubric:#8c2f2f;--accent:#2e4057;--on-accent:#fff;--link:#7a5d00;--gold:#7f6200;--icon-gold:#a78100;
  --gold-soft:#f7efd6;--way:#e8e3db;--navbg:#fffdf7;--navicon:#4a505b;--stage:#e6e1d6;
  --serif:'Literata',Georgia,'Times New Roman',serif;
  --sans:'Source Sans 3',-apple-system,'Segoe UI',Helvetica,Arial,sans-serif}
[data-theme=dark]{
  --paper:#131a26;--sheet:#1b2432;--ink:#e8e3d8;--muted:#9aa2af;--rule:#2c3748;--field:#6b7a90;
  --rubric:#e07a6e;--accent:#d8d0c0;--on-accent:#131a26;--link:#e0b93a;--gold:#e0b93a;--icon-gold:#d9ae00;
  --gold-soft:#2e2a1c;--way:#242832;--navbg:#1b2432;--navicon:#c4cad3;--stage:#0b1019}
*{box-sizing:border-box;margin:0;padding:0}
body{background:var(--stage);color:var(--ink);font-family:var(--sans);padding:36px 24px 80px}
.page{max-width:1250px;margin:0 auto}
.intro{display:flex;gap:32px;align-items:center;flex-wrap:wrap}
.intro .icons{display:flex;gap:18px;align-items:flex-end}
.intro .icons figure{width:auto;text-align:center}
.intro .icons figcaption{margin-top:8px;font-size:13px}
.intro h1{font:600 30px/1.2 var(--serif)}
.intro p{color:var(--muted);font-size:16px;line-height:1.55;max-width:620px;margin-top:8px}
.tog{margin-top:16px;font:600 14px var(--sans);border:1px solid var(--rule);background:var(--sheet);color:var(--ink);border-radius:999px;padding:9px 18px;cursor:pointer}
.grp{margin-top:48px}
.grp>h2{font:600 13px var(--sans);letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin-bottom:18px}
.row{display:flex;gap:30px;flex-wrap:wrap}
figure{width:390px}
figcaption{margin-top:14px;font-size:14.5px;color:var(--muted);line-height:1.5}
figcaption b{display:block;color:var(--ink);font-weight:600;font-size:15px;margin-bottom:2px}

.phone{position:relative;width:390px;height:844px;background:var(--paper);border:10px solid #0d1117;border-radius:48px;overflow:hidden;color:var(--ink)}
.screen{position:absolute;inset:0;overflow:hidden;padding:0 18px 150px}
.i{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round;flex:none}

/* Kopf wie in Henoch */
.hd{padding-top:26px}
.hd-row{display:flex;align-items:center;gap:14px}
.hd h1{flex:1;font:600 30px/1.15 var(--serif)}
.hd .back{color:var(--icon-gold);display:flex}
.hd .back .i{width:26px;height:26px}
.hd .search{color:var(--muted);display:flex}
.hd .search .i{width:26px;height:26px}
.date{font-size:15.5px;color:var(--muted);margin-top:6px}

.verse{margin-top:18px;border-left:3px solid var(--rule);padding:2px 0 2px 14px}
.verse p{font:italic 400 19px/1.5 var(--serif)}
.verse cite{display:block;font:600 13.5px var(--sans);font-style:normal;color:var(--link);margin-top:4px}

.h2{font:600 25px/1.2 var(--serif);margin-top:22px}
.h2.tight{margin-top:4px}
.lead{font-size:15.5px;line-height:1.5;color:var(--muted);margin-top:6px}
.lbl{font:600 13px var(--sans);letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin:26px 0 10px}

.card{background:var(--sheet);border:1px solid var(--rule);border-radius:16px;padding:16px}
.card+.card{margin-top:12px}
.grid2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:12px}
.grid2 .card{padding:15px 14px}
.gc .tt{gap:8px!important}
.gc h3{font-size:17px!important}
.grid2 .card+.card{margin-top:0}
.gc{min-height:118px;display:flex;flex-direction:column}
.gc .tt{display:flex;gap:10px;align-items:flex-start}
.gc .tt .i{color:var(--icon-gold);margin-top:1px}
.gc h3{font:600 17.5px/1.25 var(--serif)}
.gc p{font-size:14.5px;line-height:1.4;color:var(--muted);margin-top:6px}
.gc .chev{margin-top:auto;align-self:flex-end;color:var(--icon-gold);width:20px;height:20px}

.lc{display:flex;align-items:center;gap:14px}
.lc .dot{width:48px;height:48px;border-radius:50%;background:var(--gold-soft);display:grid;place-items:center;color:var(--icon-gold);flex:none}
.lc .tx{flex:1;min-width:0}
.lc h3{font:600 18.5px/1.25 var(--serif)}
.lc p{font-size:14.5px;color:var(--muted);margin-top:3px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.lc .chev{color:var(--muted);width:20px;height:20px}

.pinned{position:relative;padding-right:44px}
.pinned .pin{position:absolute;top:15px;right:14px;color:var(--icon-gold);width:20px;height:20px}
.meta{font-size:14px;color:var(--muted);line-height:1.4}
.ref{color:var(--link);font-weight:600}
.card h3,.entry h3{font:600 18.5px/1.3 var(--serif);margin-top:3px}
.ex{font:400 15.5px/1.5 var(--serif);color:var(--muted);margin-top:3px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.pinmark{width:17px;height:17px;color:var(--icon-gold);margin-left:8px;vertical-align:-2px}

/* Umschalter wie in Henoch */
.seg{display:flex;background:var(--sheet);border:1px solid var(--rule);border-radius:999px;padding:4px;margin-top:18px}
.seg span{flex:1;text-align:center;padding:9px 6px;border-radius:999px;border:1.5px solid transparent;font:600 15px var(--sans);color:var(--muted)}
.seg .on{background:var(--gold-soft);border-color:var(--gold);color:var(--ink)}
.seg.fit{display:inline-flex}
.seg.fit span{flex:none;padding:9px 18px}

/* Liste wie Rückblick */
.count{font:400 17px var(--serif);color:var(--muted);margin-top:16px}
.year{font:600 21px var(--serif);margin-top:16px}
.month{font:600 16px var(--sans);color:var(--link);padding:10px 0 9px;border-bottom:1px solid var(--rule)}
.entry{padding:13px 0 12px;border-bottom:1px solid var(--rule);background:var(--paper)}
.entry .meta,.pinned .meta{margin-top:2px}
.month.first{margin-top:18px}
.month{margin-top:20px}
.entry.first{border-top:1px solid var(--rule)}

/* Wischen */
.sw{position:relative;margin:0 -18px;overflow:hidden;border-bottom:1px solid var(--rule)}
.sw .entry{padding:14px 18px;border-bottom:0;position:relative}
.sw .under{position:absolute;inset:0;display:flex}
.sw.l .under{justify-content:flex-end}
.sw.r .entry{transform:translateX(96px)}
.sw.l .entry{transform:translateX(-184px)}
.sw .act{padding:8px 0}
.act{width:92px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;background:var(--gold-soft);color:var(--icon-gold)}
.act span{font:600 13px var(--sans);color:var(--ink)}
.act.del{color:var(--rubric)}
.act.del span{color:var(--rubric)}
.act+.act{border-left:1px solid var(--rule)}

/* Formulare wie das Tagebuch */
.acts{display:flex;gap:30px;margin-top:20px;color:var(--icon-gold)}
.acts .i{width:26px;height:26px}
.dh{font:600 25px/1.2 var(--serif);margin-top:24px}
.dmeta{font-size:15px;color:var(--muted);margin-top:4px}
.fl{display:block;font:600 15.5px var(--sans);margin:20px 0 8px}
.fl small{font-weight:400;color:var(--muted);font-size:14.5px}
.in{background:var(--sheet);border:1px solid var(--field);border-radius:12px;padding:12px 14px;font:400 17.5px/1.45 var(--serif);min-height:50px}
.in.short{width:96px}
.in.sel{display:flex;justify-content:space-between;align-items:center}
.inrow{display:flex;align-items:center;gap:14px}
.inrow .in{flex:1}
.inrow .x{color:var(--muted)}
.parsed{font:600 16.5px var(--serif);color:var(--link);margin:8px 0 0 8px}
.plus{width:36px;height:36px;border-radius:50%;border:1px dashed var(--field);display:grid;place-items:center;color:var(--icon-gold);margin-top:10px}
.plus .i{width:20px;height:20px}

/* Textfeld mit Formatierung oben */
.ed{background:var(--sheet);border:1px solid var(--field);border-radius:12px;overflow:hidden;margin-top:10px}
.fl+.ed{margin-top:0}
.fmt{display:flex;background:var(--sheet);border:1px solid var(--rule);border-radius:999px;padding:4px;margin-bottom:10px}
.fmt span{flex:1;height:40px;display:grid;place-items:center;border-radius:999px;border:1.5px solid transparent;color:var(--ink)}
.fmt b,.fmt i{font-family:var(--serif);line-height:1}
.fmt b{font-weight:600;font-size:19px}
.fmt i{font-style:italic;font-size:20px}
.fmt .tt{font-size:20px}.fmt .tt small{font-size:15px}
.fmt .qq{font-size:36px;height:16px;line-height:36px}
.fmt .i{width:22px;height:22px;stroke-width:1.7}
.fmt .on{background:var(--gold-soft);border-color:var(--gold)}
.fmt+.ed{margin-top:0}
.ed .tx{padding:12px 14px 14px;font:400 17.5px/1.6 var(--serif)}
.ed .tx.ph{color:var(--muted)}
.ed h4{font:600 19.5px/1.3 var(--serif);margin:10px 0 2px}
.ed p+p{margin-top:8px}
.ed ul{padding-left:22px}
.ed blockquote{border-left:3px solid var(--rule);padding-left:12px;font-style:italic;color:var(--muted);margin:10px 0}
.sel{background:var(--gold-soft);box-shadow:0 0 0 2px var(--gold-soft);border-radius:2px}
.caret{display:inline-block;width:2px;height:1.15em;background:var(--icon-gold);vertical-align:-3px;margin-left:1px}
mark{background:var(--gold-soft);color:inherit;border-radius:3px;box-shadow:0 0 0 2px var(--gold-soft)}

/* Knopf und Leiste wie in Henoch */
.btn{position:absolute;left:18px;right:18px;bottom:108px;background:var(--accent);color:var(--on-accent);border-radius:14px;padding:15px;text-align:center;font:600 17px var(--sans);box-shadow:0 2px 10px rgba(20,25,35,.12)}
.nav{position:absolute;left:8px;right:8px;bottom:10px;background:var(--navbg);border:1px solid var(--rule);border-radius:36px;box-shadow:0 2px 18px rgba(20,25,35,.12);display:flex;padding:7px;gap:2px}
.nav div{flex:1;display:flex;flex-direction:column;align-items:center;gap:4px;padding:9px 0 8px;border-radius:26px;border:1.5px solid transparent}
.nav span{font:600 13px var(--sans);color:var(--muted)}
.nav .i{width:30px;height:30px;color:var(--navicon);stroke-width:1.6}
.nav .on{border-color:var(--gold)}
.nav .on span{color:var(--ink)}
.nav .on .i{color:var(--ink)}
.nav .mark{stroke-width:3.4}
.nav .mark .quill{fill:var(--icon-gold);stroke:none}
.nav .mark .hand{fill:var(--navbg)}
.motto{text-align:center;font:italic 400 15px var(--serif);color:var(--link);margin-top:30px}

/* Auswahl von unten */
.dim{position:absolute;inset:0;background:rgba(13,17,23,.42)}
.sheet{position:absolute;left:0;right:0;bottom:0;background:var(--paper);border-radius:24px 24px 0 0;padding:10px 18px 40px}
.grab{width:42px;height:5px;border-radius:3px;background:var(--rule);margin:0 auto 16px}
.sheet .lead{margin-bottom:16px}

/* Stellen */
.bk h3{font:600 19px var(--serif);margin:0 0 6px}
.bk .rw{display:flex;justify-content:space-between;align-items:center;padding:12px 0;border-top:1px solid var(--rule);font:400 17.5px var(--serif)}
.bk .rw:last-child{padding-bottom:2px}
.bk .rw small{display:flex;align-items:center;gap:4px;font:400 14.5px var(--sans);color:var(--muted)}
.bk .rw small .i{width:18px;height:18px}
.search-in{margin-top:20px}
"""

def embed_fonts(html):
    import base64, os, re
    fonts = os.environ.get('FONTS', 'fonts')
    def emb(m):
        data = base64.b64encode(open(os.path.join(fonts, m.group(1) + '.woff2'), 'rb').read()).decode()
        return "url('data:font/woff2;base64," + data + "')"
    return re.sub(r"url\('FONT:([a-z0-9-]+)\.woff2'\)", emb, html)


TOGGLE = ('<button class="tog" onclick="var r=document.documentElement;'
          'r.dataset.theme=r.dataset.theme===\'dark\'?\'\':\'dark\'">Hell / Dunkel</button>')


def write_page(out, title, intro, screens, css=None):
    parts = ['<!DOCTYPE html>\n<html lang="de">\n<head>\n<meta charset="utf-8">\n'
             '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
             '<meta name="robots" content="noindex">\n'
             f'<title>{title}</title>\n<style>' + (css or CSS) + '</style>\n</head>\n<body>\n<div class="page">\n',
             intro]
    for name, phones in screens:
        parts.append(f'<section class="grp"><h2>{name}</h2><div class="row">\n' + '\n'.join(phones) + '\n</div></section>\n')
    parts.append('</div>\n</body>\n</html>\n')
    with open(out, 'w', encoding='utf-8') as f:
        f.write(embed_fonts(''.join(parts)))


INTRO = ('<div class="intro"><div class="icons">'
         f'<figure>{app_icon(False, 150)}<figcaption>Hell</figcaption></figure>'
         f'<figure>{app_icon(True, 150)}<figcaption>Dunkel</figcaption></figure>'
         f'<figure>{app_icon(False, 60)}<figcaption>Auf dem Bildschirm</figcaption></figure></div>'
         '<div><h1>Henoch Notizen – Entwurf</h1>'
         '<p>Gedanken und Lesenotizen bewusst festhalten. Gestaltet wie Henoch: dieselben Farben, Schriften, Karten, '
         'Umschalter und dieselbe Leiste. Das Zeichen ist eine Hand mit Feder, die auf einer Linie schreibt – '
         'die Linie wie der Horizont im Henoch-Logo, die Feder in Gold wie die Sonne. '
         'Texte und Bücher sind Beispiele. Das Konzept steht in <code>KONZEPT.md</code>.</p>' + TOGGLE +
         '</div></div>\n')

if __name__ == '__main__':
    write_page(sys.argv[1], 'Henoch Notizen – Entwurf', INTRO, SCREENS)
    print('ok')
