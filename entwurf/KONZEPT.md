# Henoch Lesen – Konzept

Arbeitstitel. Stand: 5. Dezember 2026. Ersetzt das Konzept der Notiz-App vom 4. Dezember. Entwurf zum Ansehen: `entwurf/lesen.html`, erzeugt mit `python3 entwurf/erzeugen-lesen.py entwurf/lesen.html` aus dem Repo-Stamm.

## 1. Die Entscheidung

**Eine eigene App, nur für Erkenntnisse aus Büchern.**

Henoch bleibt bei dem, wofür es da ist: Gebet, Bibellesen und wie du als Mann, Vater und Christ reifst. Bücher in Henoch einzubauen hat sich in der Vorschau nicht bewährt (1.46, wieder herausgenommen). Henoch wurde voller, und der Weg war zu lang: unten *Wort*, oben *Bücher*, dann das Buch, dann der Gedanke.

Allgemeine Notizen gibt es nicht. Was Gott dir beim Bibellesen und im Gebet zeigt, gehört weiter in Henoch (Stille Zeit, Gebetskammer). Die neue App kennt nur **Bücher** und **Erkenntnisse**.

## 2. Was die App können muss

1. **Festhalten in zwei Tipps:** App öffnen, „Erkenntnis festhalten“, schreiben, Haken.
2. **Wiederfinden:** je Buch, über alle Bücher, über die Suche.

Alles andere ist zweitrangig.

## 3. Aufbau

Drei Plätze in der Leiste, nicht fünf:

```
Bücher · [ Erkenntnisse ] · Mehr
```

In der Mitte steht das Zeichen der App, die Hand mit der goldenen Feder, so wie in Henoch das Logo in der Mitte steht. Die Lupe steht wie in Henoch oben rechts.

### Bücher (Start)

- Oben der Leitvers (1. Timotheus 4,13, vor der Umsetzung an der Lutherbibel 1912 zu prüfen).
- Darunter der Umschalter **Ich lese gerade · Möchte ich lesen · Gelesen**, darunter die Bücher als Karten: Symbol im goldenen Kreis, Titel, Autor, Pfeil.
- Unten der Hauptknopf **Erkenntnis festhalten**.
- „Neues Buch“ fragt nur nach Titel und Autor, und ob du es gerade liest oder lesen möchtest.

### Ein Buch

- Titel, Autor, Umschalter *Ich lese gerade · Möchte ich lesen · Gelesen*.
- Darunter die Erkenntnisse, die neueste oben. Das Zitat steht kursiv wie ein Leitvers, darunter dein Gedanke, darunter klein Seite und Datum.
- Unten fest der Knopf **Erkenntnis zu diesem Buch**.
- Oben die Symbole Export (Text oder PDF des Buches) und Löschen.

### Erkenntnisse

- Alle Erkenntnisse über alle Bücher, nach Monat, wie der Rückblick in Henoch.
- Oben die angehefteten, also das, was du dir merken willst.

### Mehr

Sicherung, Export, Sicherung einspielen, Alles löschen, Farbschema, App installieren. Unten die vier Solas.

## 4. Eine Erkenntnis festhalten

Eine ganze Schreibseite, kein Formular. Entwurf: `entwurf/erfassen.html` (erzeugt mit `python3 entwurf/erzeugen-erfassen.py entwurf/erfassen.html`).

- **Oben:** Schließen links, in der Mitte das Buch als Pille (vorgewählt; ein Tipp öffnet „Zu welchem Buch?“ mit Suche, *Ich lese gerade*, *Möchte ich lesen* und „Neues Buch“), rechts der goldene Haken.
- **Die Seite:** Papier, keine Kästen. Das Datum klein, darunter ein großer **Titel**, darunter der Text. Der Cursor steht sofort im Text.
- **Zitat aus dem Buch:** ein eigener Block, gesetzt wie eine Buchseite: großes goldenes Anführungszeichen am Rand, kursiv, die **Seite** klein in Gold darunter.
- **Bibelstellen:** frei getippt, in Gold; am Ende der fertigen Erkenntnis gesammelt.
- **Leiste über der Tastatur**, immer in Reichweite des Daumens: Aa · fett · kursiv · Textmarker · Liste · Zitat · Bibelstelle · Tastatur ausblenden.
- **Aa** öffnet anstelle der Tastatur den **Textstil**: Titel, Überschrift, Text, Zitat; fett, kursiv, unterstrichen, Textmarker; Aufzählung, Nummern; einrücken; Bibelstelle, Seite. Was an der Schreibstelle gilt, ist gold umrandet.
- **Textmarker** in Gold, wie die Farbstifte in der gedruckten Bibel.
- Kein Feld ist Pflicht. Jede Erkenntnis gehört zu einem Buch. Es wird beim Schreiben laufend gesichert.
- **Fertig:** Die Erkenntnis steht ruhig wie eine Buchseite da; oben anheften, exportieren und mehr.

## 5. Gesten

- In jeder Liste nach **rechts** wischen: anheften (oder lösen).
- Nach **links**: löschen, mit einer Rückfrage.
- Ein Archiv braucht es nicht. „Gelesen“ ist das Archiv der Bücher.

## 6. Gestaltung und Daten

- **1:1 Henoch:** Farben, Schriften, Karten, Umschalter, Symbole, Leiste, hell und dunkel. Die Werte stehen in Henoch in `src/styles/tokens.css` und sind im Entwurf `notizen.html` schon umgesetzt.
- **Zeichen:** die Hand mit der goldenen Feder (`symbol.svg`, `symbol-dunkel.svg`).
- **Nur auf dem Gerät**, kein Konto, kein Abgleich. Mitnehmen über die Sicherung.
- Keine Zahlen, keine Fortschrittsbalken, keine Lesestatistik, keine Ziele.

## 7. Bewusst weggelassen

Allgemeine Notizen, Erinnerungen an frühere Erkenntnisse, Zitat abfotografieren, Brücke zu Henoch (die Verbindung ist allein die Gestaltung), Gedanken ohne Buch, Notizen zu Bibel und Predigt (das macht Henoch), Ordner, Schlagworte, Archiv, Tabellen, Farben und Schriftgrößen im Text, Seitenzahl und Fortschritt eines Buches, Cover, Statistik, Teilen, Konto.

## 8. Entschieden am 5. Dezember 2026

1. **Name:** Arbeitstitel „Henoch Lesen“ bleibt vorerst. Der endgültige Name ist noch zu finden.
2. **Möchte ich lesen** kommt als dritter Stand dazu.
3. **Zitat abfotografieren:** noch nicht.
4. **Erinnerung an frühere Erkenntnisse:** nicht.
5. **Brücke zu Henoch:** keine Datenverbindung. Die Brücke ist das Design: Symbole, Schriftfarben, Schriftarten und Aufbau der Seiten 1:1 wie Henoch.
6. **Zeichen:** die Hand mit der goldenen Feder, wie entwickelt.

## 9. Offen

1. Der endgültige **Name**.
