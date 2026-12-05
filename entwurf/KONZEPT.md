# Henoch Lesen – Konzept

Arbeitstitel. Stand: 5. Dezember 2026. Ersetzt das Konzept der Notiz-App vom 4. Dezember.

Entwürfe zum Ansehen, erzeugt aus dem Repo-Stamm:

- `entwurf/lesen.html`: die ganze App (`python3 entwurf/erzeugen-lesen.py entwurf/lesen.html`)
- `entwurf/erfassen.html`: die Schreibseite im Einzelnen (`python3 entwurf/erzeugen-erfassen.py entwurf/erfassen.html`)

## 1. Die Entscheidung

**Eine eigene App, nur für Erkenntnisse aus Büchern.**

Henoch bleibt bei dem, wofür es da ist: Gebet, Bibellesen und wie du als Mann, Vater und Christ reifst. Bücher in Henoch einzubauen hat sich in der Vorschau nicht bewährt (1.46, wieder herausgenommen). Henoch wurde voller, und der Weg war zu lang: unten *Wort*, oben *Bücher*, dann das Buch, dann der Gedanke.

Allgemeine Notizen gibt es nicht. Was Gott dir beim Bibellesen und im Gebet zeigt, gehört weiter in Henoch (Stille Zeit, Gebetskammer). Die neue App kennt nur **Bücher** und **Erkenntnisse**.

## 2. Was die App können muss

1. **Festhalten in zwei Tipps:** App öffnen, „Erkenntnis festhalten“, schreiben, Haken.
2. **Wiederfinden:** auf *Heute*, je Buch, über alle Bücher, über die Suche.
3. **Im Blick behalten,** was du gerade liest, was du dir merken willst und was du noch lesen möchtest.

Alles andere ist zweitrangig.

## 3. Aufbau

Vier Plätze in der Leiste, wie in Henoch:

```
[ Heute ] · Bücher · Erkenntnisse · Mehr
```

- **Heute** trägt als Symbol das Zeichen der App, die Hand mit der goldenen Feder, so wie in Henoch das Logo in der Leiste steht. Hier öffnet die App.
- **Bücher:** Regal.
- **Erkenntnisse:** Seite mit Anführungszeichen.
- **Mehr:** drei Punkte.
- Die **Lupe** steht wie in Henoch oben rechts, auf jedem Bildschirm.
- Unten über der Leiste der Hauptknopf **Erkenntnis festhalten** (auf *Heute* und *Bücher*; auf der Seite eines Buches **Erkenntnis zu diesem Buch**).

## 4. Heute

Der Start. Eine ruhige Seite, die zeigt, wo du gerade stehst. Von oben nach unten:

1. **Titel und Datum** wie in Henoch („Heute“, „Samstag, 5. Dezember“).
2. **Leitvers:** „Halte an mit Lesen, mit Ermahnen, mit Lehren, bis ich komme.“ (1. Timotheus 4,13, Luther 1912; vor der Umsetzung noch einmal am Text prüfen).
3. **Ich lese gerade:** die Bücher als Karten nebeneinander, zum Wischen. Je Karte Umschlag, Titel, Autor und die zuletzt notierte Seite („Zuletzt S. 26, heute“). Ein Tipp öffnet das Buch.
4. **Angeheftet:** die Erkenntnisse, die du dir merken willst, als Zitatkarten mit Buch und Seite. Rechts „Alle“.
5. **Merkliste:** die Bücher, die du lesen möchtest, mit der kurzen Notiz, z. B. „Empfohlen von Thomas“. Rechts „Alle“.

Keine Zahlen, keine Ziele, kein „Du hast drei Tage nicht gelesen“.

**Beim ersten Öffnen** ist Heute kein leerer Bildschirm, sondern eine Frage: das Zeichen der App, „Was liest du gerade?“, ein Satz dazu und der Knopf **Erstes Buch anlegen**.

## 5. Bücher

- Oben der Umschalter wie in Henoch: **Ich lese gerade · Merkliste · Gelesen**.
- Die Bücher als Zeilen: Umschlag, Titel, Autor, Pfeil. Darunter „Neues Buch“.
- **Gelesen** ist nach Jahren gruppiert, je Buch mit dem Monat, in dem du es beendet hast („Gelesen im Oktober“).
- **Umschläge:** Es gibt keine Bilder aus dem Netz. Jedes Buch bekommt einen schlichten Umschlag in einer der Farben von Henoch (Blau, Gold, Grün, Grau, nie Rot), mit dem Titel in der Schrift von Henoch und einem goldenen Strich. So erkennst du ein Buch mit einem Blick.

### Neues Buch

Ein Blatt von unten: **Titel**, **Autor**, **Wohin** (*Ich lese gerade* oder *Merkliste*) und eine **Notiz**, wenn du magst. Dann „Buch anlegen“.

### Ein Buch

- Oben großer Umschlag, Titel, Autor; daneben Export (Text oder PDF des Buches) und „Mehr“ (Bearbeiten, Löschen).
- Darunter der Umschalter *Ich lese gerade · Merkliste · Gelesen*. Wer ein Buch auf *Gelesen* stellt, setzt damit den Monat.
- Darunter die Erkenntnisse, die neueste oben, als Karten: das Zitat kursiv mit goldenem Anführungszeichen, darunter dein Gedanke, darunter klein Seite und Titel.
- Unten fest der Knopf **Erkenntnis zu diesem Buch**.

## 6. Erkenntnisse

- Alle Erkenntnisse über alle Bücher. Umschalter **Nach Datum · Nach Buch**.
- **Nach Datum:** nach Monat, wie der Rückblick in Henoch; je Zeile Titel, darunter Buch und Seite. Angeheftete tragen eine kleine goldene Nadel.
- **Nach Buch:** dieselben Erkenntnisse unter dem kleinen Umschlag ihres Buches.
- Mehr Ordnung braucht es nicht: keine Ordner, keine Schlagworte.

## 7. Suchen

Die Lupe oben rechts. Sie findet in Titeln, Zitaten, Gedanken, Bibelstellen, Büchern und Autoren, zeigt Erkenntnisse und Bücher getrennt und markiert die Fundstelle golden.

## 8. Mehr

Aufgebaut wie „App und Daten“ in Henoch, als Kacheln:

- **Deine Daten:** Exportieren (Text, PDF, Sicherung), Sicherung einspielen, Speicherung, Alles löschen.
- **Die App:** Farbschema, App installieren.
- Darüber ein Satz: Alles liegt nur auf diesem Gerät, es gibt kein Konto und keine Übertragung.
- Unten die vier Solas.

## 9. Eine Erkenntnis festhalten

Eine ganze Schreibseite, kein Formular. Einzelheiten in `entwurf/erfassen.html`.

- **Oben:** Schließen links, in der Mitte das Buch als Pille, rechts der goldene Haken. Vorgewählt ist das Buch, in dem du zuletzt geschrieben hast, oder das Buch, aus dem du kommst. Ein Tipp auf die Pille öffnet „Zu welchem Buch?“ mit Suche, *Ich lese gerade*, *Merkliste* und „Neues Buch“.
- **Die Seite:** Papier, keine Kästen. Das Datum klein, darunter ein großer **Titel**, darunter der Text. Der Cursor steht sofort im Text.
- **Zitat aus dem Buch:** ein eigener Block, gesetzt wie eine Buchseite: großes goldenes Anführungszeichen am Rand, kursiv, die **Seite** klein in Gold darunter. Die zuletzt notierte Seite erscheint auf *Heute*.
- **Bibelstellen:** frei getippt, in Gold; am Ende der fertigen Erkenntnis gesammelt.
- **Leiste über der Tastatur**, immer in Reichweite des Daumens: Aa · fett · kursiv · Textmarker · Liste · Zitat · Bibelstelle · Tastatur ausblenden.
- **Aa** öffnet anstelle der Tastatur den **Textstil**: Titel, Überschrift, Text, Zitat; fett, kursiv, unterstrichen, Textmarker; Aufzählung, Nummern; einrücken; Bibelstelle, Seite. Was an der Schreibstelle gilt, ist gold umrandet.
- **Textmarker** in Gold, wie die Farbstifte in der gedruckten Bibel.
- Kein Feld ist Pflicht. Jede Erkenntnis gehört zu einem Buch. Es wird beim Schreiben laufend gesichert.
- **Fertig:** Die Erkenntnis steht ruhig wie eine Buchseite da; oben anheften, exportieren und mehr.

## 10. Gesten

- In jeder Liste von Erkenntnissen nach **rechts** wischen: anheften (oder lösen).
- Nach **links**: löschen, mit einer Rückfrage.
- Ein Archiv braucht es nicht. „Gelesen“ ist das Archiv der Bücher.

## 11. Gestaltung und Daten

- **1:1 Henoch:** Farben, Schriften (Literata, Source Sans 3), Karten, Umschalter, Symbole, Leiste, hell und dunkel. Die Werte stehen in Henoch in `src/styles/tokens.css`. Rot bleibt in Henoch der Liturgie vorbehalten und kommt hier nicht vor.
- **Zeichen:** die Hand mit der goldenen Feder (`symbol.svg`, `symbol-dunkel.svg`), als App-Symbol und in der Leiste auf *Heute*.
- **Nur auf dem Gerät**, kein Konto, kein Abgleich. Mitnehmen über die Sicherung.
- Keine Zahlen, keine Fortschrittsbalken, keine Lesestatistik, keine Ziele.

## 12. Bewusst weggelassen

Allgemeine Notizen, Erinnerungen an frühere Erkenntnisse, Zitat abfotografieren, Brücke zu Henoch (die Verbindung ist allein die Gestaltung), Gedanken ohne Buch, Notizen zu Bibel und Predigt (das macht Henoch), Ordner, Schlagworte, Archiv, Tabellen, Farben und Schriftgrößen im Text, Fortschritt eines Buches, Umschläge aus dem Netz, Statistik, Teilen, Konto.

## 13. Entschieden am 5. Dezember 2026

1. **Name:** Arbeitstitel „Henoch Lesen“ bleibt vorerst. Der endgültige Name ist noch zu finden.
2. **Möchte ich lesen** kommt als dritter Stand dazu. In der App heißt er kurz **Merkliste**.
3. **Zitat abfotografieren:** noch nicht.
4. **Erinnerung an frühere Erkenntnisse:** nicht.
5. **Brücke zu Henoch:** keine Datenverbindung. Die Brücke ist das Design: Symbole, Schriftfarben, Schriftarten und Aufbau der Seiten 1:1 wie Henoch.
6. **Zeichen:** die Hand mit der goldenen Feder, wie entwickelt.
7. **Schreibseite** statt Formular, mit Textstil und Textmarker (`erfassen.html`).
8. **Vier Plätze in der Leiste:** Heute (mit dem Zeichen der App), Bücher, Erkenntnisse, Mehr. Heute zeigt, was du liest, was angeheftet ist und deine Merkliste.

## 14. Offen

1. Der endgültige **Name**.
2. Ob die Umschläge so schlicht bleiben oder du die Farbe je Buch selbst wählen darfst.
