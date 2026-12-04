# Henoch Notizen – Konzept

> **Hinweis:** `ANALYSE.md` empfiehlt, keine eigene App zu bauen, sondern Bücher und Schnellnotiz in Henoch aufzunehmen. Dieses Konzept bleibt als Grundlage für Gestaltung und Bausteine.

Arbeitstitel. Stand: 4. Dezember 2026. Entwurf zum Ansehen: `entwurf/notizen.html` (hell und dunkel umschaltbar, Schriften eingebettet). Er wird mit `python3 entwurf/erzeugen.py entwurf/notizen.html` aus dem Repo-Stamm neu erzeugt.

## 1. Worum es geht

Eine App, in der du **bewusst festhältst**, was Gott dir zeigt: einen Gedanken oder eine Lesenotiz zu Bibel, Buch oder Predigt. Sie ist kein Werkzeug für Aufgaben, Projekte oder Ablage. Sie ist ein stilles Heft.

Drei Grundsätze entscheiden jede Einzelfrage:

1. **1:1 Henoch.** Dieselben Farben, Schriften, Karten, Umschalter, Symbole und dieselbe Leiste. Wer Henoch kennt, muss nichts neu lernen.
2. **Einfach in der Bedienung.** Jeder Bildschirm hat eine Aufgabe. Es gibt zwei Arten von Notizen, nicht mehr. Kein Feld ist Pflicht.
3. **Still im Layout.** Wenig Text pro Eintrag. Keine Zahlen und Zähler, keine Fortschrittsbalken, Serien, Farben pro Notiz, Schlagworte oder Ordner.

## 2. Das Zeichen

Eine **Hand hält eine Feder** und schreibt auf einer Linie.

- Die Linie entspricht dem Horizont im Henoch-Logo, die **goldene Feder** der goldenen Sonne. Es bleibt bei einem einzigen Gold-Element.
- Linien in Tinte (`#1D2330`, dunkel `#E8E3D8`), die Hand im Ton des Weges (`#E8E3DB`, dunkel `#242832`), Grund in Papier (`#F6F4EF`, dunkel `#131A26`).
- Dateien: `entwurf/symbol.svg` und `entwurf/symbol-dunkel.svg`.
- Dasselbe Zeichen, vereinfacht, steht in der Mitte der Leiste. So hält es auch Henoch: Das Logo ist zugleich das Symbol für „Heute“.

## 3. Gestaltung

Alle Werte stammen aus `style.css` (dort aus der App übernommen).

| Rolle | Hell | Dunkel | Einsatz |
|---|---|---|---|
| Papier | `#f6f4ef` | `#131a26` | Hintergrund |
| Blatt | `#ffffff` | `#1b2432` | Karten, Felder |
| Tinte | `#1d2330` | `#e8e3d8` | Text |
| Grau | `#636a76` | `#9aa2af` | Datum, Hinweise, Abschnittsnamen |
| Linie | `#ddd8ce` | `#2c3748` | Ränder, Trennlinien |
| Gold | `#7a5d00` / `#a78100` | `#e0b93a` / `#d9ae00` | Bibelstellen, Symbole, aktiver Rahmen, Monatsnamen |
| Goldgrund | `#f7efd6` | `#2e2a1c` | aktiver Umschalter, Wisch-Aktionen, Markierung |
| Dunkelblau | `#2e4057` | `#d8d0c0` | der eine Hauptknopf pro Bildschirm |
| Rot | `#8c2f2f` | `#e07a6e` | nur „Löschen“ |

**Schriften:** Literata für Titel, Notiztext und Bibelstellen. Source Sans 3 für Datum, Beschriftungen und Knöpfe.

**Bausteine, alle aus Henoch übernommen:**

- **Kopf:** großer Titel, darunter das Datum in Grau, rechts die Lupe. Auf Unterseiten links der goldene Pfeil zurück.
- **Leitvers:** kursiv, grauer Rand links, Stelle in Gold. Nur auf „Heute“.
- **Abschnittsname:** Großbuchstaben, gesperrt, grau („ANGEHEFTET“).
- **Karte:** weiß, feiner Rand, runde Ecken. Als Kachel (zwei nebeneinander, Symbol in Gold) oder als Zeile (Symbol im goldenen Kreis, Pfeil rechts).
- **Umschalter:** Pille, der aktive Teil hat Goldgrund und Goldrand.
- **Eingabefeld:** Beschriftung darüber, Feld mit Rand. Eine erkannte Bibelstelle steht in Gold darunter. Weitere Stellen kommen über das gestrichelte „+“ dazu.
- **Symbolzeile:** goldene Linien-Symbole oben auf jeder Notiz, wie im Tagebuch der Arena.
- **Liste:** wie der Rückblick: Monat in Gold mit Linie, je Eintrag nur zwei Zeilen: der Titel, darunter klein Datum und Quelle („4. Dez. · Psalm 27,14“). Kein Auszug.
- **Hauptknopf:** dunkelblau, volle Breite, schwebt über der Leiste.
- **Leiste:** schwebende Pille, fünf Plätze, der aktive gold umrandet.

## 4. Aufbau und Navigation

```
Notizen · Bücher · [ Heute ] · Stellen · Mehr
```

| Platz | Inhalt |
|---|---|
| **Heute** (Mitte, Start) | Leitvers, Einstieg in eine neue Notiz, angeheftete Notizen |
| **Notizen** | alle Notizen nach Datum |
| **Bücher** | was du liest und gelesen hast, je Buch die Lesenotizen |
| **Stellen** | jede Bibelstelle aus deinen Notizen, geordnet wie die Bibel |
| **Mehr** | Archiv, Export, Sicherung, Farbschema |

- **Suche** sitzt wie in Henoch als Lupe oben rechts auf jedem Bildschirm. Darum braucht sie keinen Platz in der Leiste.
- **Stellen** nimmt diesen Platz ein. Bücher ordnen die Lesenotizen nach Buch, Stellen ordnen alle Notizen nach Bibelstelle. Beides entsteht von selbst aus dem, was du einträgst. Ordner und Schlagworte braucht es so nicht.
- Die Leiste ist auf jedem Bildschirm sichtbar, auch beim Schreiben, so wie in Henoch.

## 5. Zwei Arten von Notizen

### Gedanke

Frei geschrieben: ein Einfall, ein Dank, eine Bitte, ein Gebetsanliegen.

| Feld | |
|---|---|
| Titel | wie die Notiz in der Liste heißt |
| Bibelstelle | wenn du magst, mehrere möglich |
| Was dich bewegt | der Text, mit Formatierung |

### Lesenotiz

Zu etwas, das du liest oder hörst. Oben wählst du die **Quelle**: Bibel, Buch oder Predigt. Die Felder richten sich danach.

| Quelle | Felder |
|---|---|
| **Bibel** | Bibelstelle · Titel (wenn du magst) · Beobachtung – was steht da? · Anwendung – was folgt für mich? |
| **Buch** | Buch (aus deiner Liste) · Seite · Zitat (wörtlich, wenn du magst) · Gedanke – was bleibt? · Bibelstelle (wenn du magst) |
| **Predigt** | Predigttext (Bibelstelle) · Prediger und Ort · Kernaussage – in einem Satz · Mitnehmen – was nehme ich mit? |

**Kein Feld ist Pflicht.** Eine Notiz ohne Titel heißt in der Liste nach ihren ersten Worten.

In der Liste steht unter dem Titel nur Datum und Quelle: „4. Dez. · Psalm 27,14“, „2. Dez. · Gemeinsames Leben, S. 24“, „29. Nov. · Predigt · Lukas 15,11–32“. Ein Gedanke ohne Bibelstelle zeigt nur das Datum. Ob Gedanke oder Lesenotiz, muss nicht dastehen: Der Umschalter oben trennt beides.

## 6. Erfassen

1. **„Neue Notiz“** gibt es an zwei Stellen: als zwei Kacheln auf „Heute“ und als dunkelblauer Knopf unter „Notizen“. Der Knopf öffnet von unten die Frage **„Was möchtest du festhalten?“** mit *Gedanke* und *Lesenotiz*. Das ist der bewusste Schritt.
2. **„Notiz zu diesem Buch“** auf einer Buchseite öffnet direkt eine Lesenotiz mit Quelle Buch und vorgewähltem Buch.
3. **Datum** setzt die App selbst. Es steht groß über der Notiz und lässt sich antippen, um nachzutragen.
4. **Speichern:** Der Haken in der Symbolzeile speichert und schließt. Zusätzlich sichert die App beim Schreiben laufend. Wer die Notiz über den Pfeil verlässt, verliert nichts.

## 7. Schreiben und Formatieren

Die Formatierung steht **oben über dem Textfeld**, als Umschalter wie in Henoch:

| Knopf | Wirkung |
|---|---|
| **Tt** | Überschrift (eine Stufe) |
| **F** | fett |
| ***K*** | kursiv |
| **“** | Zitat: kursiv, grauer Rand links, wie die Leitverse |
| **Liste** | Aufzählung mit Punkten |

- Der Knopf, der an der Schreibstelle gilt, ist gold umrandet.
- Bei der Lesenotiz erscheint die Zeile im Feld, in dem du gerade schreibst.
- Bewusst nur eine Überschriftenstufe, keine Farben, keine Schriftgrößen, keine Tabellen.

## 8. Aktionen und Gesten

**Symbolzeile einer Notiz** (Gold, von links): Speichern · Anheften · Archivieren · Exportieren · Löschen.

**Wischen in jeder Liste:**

| Geste | Aktion |
|---|---|
| nach rechts | **Anheften** (oder Lösen, wenn schon angeheftet) |
| nach links | **Archivieren** und **Löschen** |

- **Löschen** fragt einmal nach: „Notiz löschen? Das lässt sich nicht rückgängig machen.“
- **Archivieren** und **Anheften** fragen nicht. Unten erscheint kurz „Archiviert · Rückgängig“.
- Im **Archiv** gilt: rechts *Zurückholen*, links *Löschen*.

## 9. Heute

- Leitvers (Vorschlag: Lukas 2,19).
- **Neue Notiz:** zwei Kacheln, *Gedanke* und *Lesenotiz*.
- **Angeheftet:** höchstens fünf Notizen als Karten, nur Titel, Datum und Quelle, mit goldener Nadel. Beim Versuch, eine sechste anzuheften, kommt der Hinweis: „Es sind schon fünf angeheftet. Löse zuerst eine.“
- Ohne angeheftete Notizen steht dort: „Noch nichts angeheftet. Wische eine Notiz nach rechts, um sie hier zu behalten.“

## 10. Notizen

- Oben der Umschalter **Alle · Gedanken · Lesenotizen**. Mehr Filter gibt es nicht.
- Darunter die Liste nach Monat. Die Jahreszahl steht nur bei früheren Jahren am Monat („Dezember 2025“). Angeheftete Notizen tragen eine kleine Nadel neben dem Titel.
- Leer: „Noch nichts aufgeschrieben. Was hat Gott dir heute gezeigt?“

## 11. Bücher

- Zwei Abschnitte: **Ich lese gerade** und **Gelesen**.
- **Neues Buch** fragt nur nach Titel und Autor. Keine Seitenzahl, kein Fortschritt, kein Cover.
- Die Karten zeigen nur Titel und Autor.
- Die **Buchseite** zeigt Titel, Autor, den Umschalter *Ich lese gerade · Gelesen* und alle Lesenotizen zu diesem Buch, nach Datum, je mit Datum und Seite.
- Ein Buch zu löschen löscht seine Notizen nicht. Sie behalten Titel und Autor als Quelle.

## 12. Stellen

- Jede Bibelstelle, die in einer Notiz steht, egal ob Gedanke oder Lesenotiz. Geordnet wie die Bibel: Altes Testament, Neues Testament, je Buch eine Karte.
- Ein Tipp auf eine Stelle zeigt alle Notizen dazu.
- Leer: „Hier erscheinen die Bibelstellen aus deinen Notizen.“

**Bibelstellen ohne eingebaute Bibel:**

- Die Stelle wird frei getippt. Die App erkennt übliche Schreibweisen und Abkürzungen („Ps 27,14“, „1. Kor 10,13“, „Lk 15,11-32“) und zeigt die erkannte Form in Gold darunter: „Psalm 27,14“.
- Wird nichts erkannt, bleibt die Eingabe als freier Text stehen. Sie erscheint dann nicht unter *Stellen*.
- Es gibt keinen Bibeltext in der App, keine Auswahlliste und keine Verknüpfung nach außen.

## 13. Suche

- Lupe oben rechts, auf jedem Bildschirm.
- **Ein Feld** sucht in Titel und Text, in Bibelstellen (auch abgekürzt: „Ps 27“ findet „Psalm 27,14“), in Buchtiteln und Autoren.
- Treffer gegliedert nach **Stellen**, **Notizen** und **Bücher**, Fundstellen mit Goldgrund markiert. Keine Trefferzahl.
- Das Archiv wird mit durchsucht. Archivierte Treffer tragen den Zusatz „Archiv“.

## 14. Mehr

Aufbau wie „App und Daten“ in Henoch:

- **Deine Notizen:** Archiv · Exportieren (als Text, PDF oder Sicherung).
- **Deine Daten:** Speicherung (dem Browser zusagen lassen, wie in Henoch) · Sicherung einspielen · Alles löschen (mit Rückfrage).
- **Die App:** Farbschema (System, Hell, Dunkel) · App installieren.
- Unten: *Sola scriptura · Sola gratia · Sola fide · Solus Christus*.

## 15. Daten

- Alles bleibt **nur auf dem Gerät**. Kein Konto, keine Übertragung, kein Abgleich zwischen Geräten, wie bei Henoch.
- Mitnehmen auf ein anderes Gerät geht über *Exportieren → Sicherung* und *Sicherung einspielen*.
- PDF-Export einer einzelnen Notiz oder eines Buches über die Symbolzeile.

## 16. Sprache

- Du-Anrede, kurz, ohne Ausrufezeichen.
- Fürwörter für Gott groß („Ihm“), Zitate wie in der Quelle.
- Bibeltexte in der App (nur die Leitverse) nach der Lutherbibel 1912, Wort für Wort geprüft.

## 17. Bewusst weggelassen

Ordner, Schlagworte, Farben pro Notiz, Zahlen und Zähler (Anzahl der Notizen, Treffer, Notizen je Buch oder Stelle), Auszüge in Listen, Teilen mit anderen, Erinnerungen, Statistiken, Serien, Fortschritt bei Büchern, Tageszeit an der Notiz, eingebaute Bibel, Konto und Abgleich.

## 18. Offen

1. **Name** der App: Arbeitstitel „Henoch Notizen“.
2. **Eigene App oder Teil von Henoch?** Der Entwurf ist als eigene App gedacht. Als Teil von Henoch könnten die Notizen unter *Mehr* oder in der *Arena* liegen. Leitvers, Daten und Gestaltung passen in beiden Fällen.
3. **Handschrift:** Henoch kennt im Tagebuch „Tastatur / Handschrift“. Für den Anfang ist sie weggelassen, damit das Schreiben ruhig bleibt. Sie ließe sich später über demselben Textfeld ergänzen.
4. **Leitvers** auf „Heute“: Lukas 2,19 ist ein Vorschlag. Der Wortlaut ist vor der Umsetzung an der Lutherbibel 1912 zu prüfen.
5. **Wischrichtungen:** angelehnt an übliche Apps. Falls Henoch selbst schon Wischgesten hat, gelten dieselben Richtungen.
