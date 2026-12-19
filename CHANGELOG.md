# Changelog Homepage henoch.app

## 3.1.0 – 19. Dezember 2026

- Neuer Beitrag unter Neuigkeiten: „Ein Weg, vier Apps: das Henoch-Prinzip“ (`neuigkeiten/henoch-prinzip/`). Die vier Apps als Kacheln wie auf der Startseite, zwei nebeneinander, mit Knopf zur Seite der App. Eingetragen im Archiv, auf der Startseite und in der Sitemap.

## 3.0.6 – 19. Dezember 2026

- Das Prinzip: Schreiber zeigt jetzt wie die anderen drei die Seite „Heute“ (`bild/schreiber-heute.webp`, hell und dunkel) statt einer Predigt.

## 3.0.5 – 19. Dezember 2026

- Seiten der vier Apps: Am Rechner beginnt der Text jetzt bei allen auf derselben Höhe, oben neben den Bildern. Vorher stand er mittig zu den Bildern, darum fingen Henoch und Streiter mit ihren kürzeren Überschriften tiefer an.

## 3.0.4 – 19. Dezember 2026

- Neues Vorschaubild `og.png` für geteilte Links: „Das Henoch-Prinzip“, „Ein Mann, der mit Gott lebt.“, die vier Apps, Sonne mit Bögen auf dem Horizont. Mit Versionsnummer, damit Messenger das neue Bild holen.
- Symbol im Browser-Tab und auf dem Home-Bildschirm (`favicon.svg`, `apple-touch-icon.png`) jetzt wie in der App Henoch: dunkelblauer Grund, Bögen, Horizont und Weg. Mit Versionsnummer geladen, damit Browser das alte nicht weiter zeigen.

## 3.0.3 – 19. Dezember 2026

- Startseite: Der Knopf „Zu den vier Apps“ ist weg, die Apps folgen direkt darunter. Der Einstieg rückt näher an die Linie, am Rechner und auf dem Handy.

## 3.0.2 – 19. Dezember 2026

- Anleitung: Die Sonne über dem Fuß hat jetzt auch hier die drei feinen Bögen (die Anleitung hat den Rahmen in ihrem eigenen `<style>`).

## 3.0.1 – 19. Dezember 2026

- Alle Seiten laden ihre Stylesheets mit Versionsnummer (`?v=3.0.1`). So holt jeder Browser die neue Gestaltung und nimmt nicht die alte aus dem Zwischenspeicher. Bei der nächsten Änderung an einem Stylesheet die Nummer überall mit anheben.

## 3.0.0 – 19. Dezember 2026

Neue Startseite: das Henoch-Prinzip und die vier Apps.

- Startseite: „Ein Mann, der mit Gott lebt.“ mit 1. Mose 5,24. Darunter die vier Apps in der Reihenfolge Gott, Haus, Gemeinde, Training: Henoch (mein.henoch.app), Haushalter (haushalter.henoch.app), Schreiber (schreiber.henoch.app), Streiter (streiter.henoch.app). Auf dem Handy als Rondell zum Wischen.
- Neuigkeiten mit Knopf zum Archiv, „Was alle vier verbindet“ mit vier Grundsätzen, „So fängst du an“. Der Kurzfilm und die Installationsanleitung stehen nicht mehr auf der Startseite.
- Neue Seiten: `prinzip.html` (Das Henoch-Prinzip) und je eine Seite für Henoch, Haushalter, Schreiber und Streiter mit Bildschirmfotos im iPhone- und iPad-Rahmen, hell oder dunkel nach dem Farbmodus des Geräts (`bild/`). Unter dem Kopf auf jeder dieser Seiten die Leiste mit den vier Apps (`app/`).
- Neue Stylesheets `prinzip.css` und `seiten.css`. Im Menü aller Seiten steht jetzt „Das Prinzip“.
- Die Sonne über dem Fuß der Unterseiten hat die drei feinen Bögen wie in den App-Symbolen.

## 2.1.0 – 23. November 2026

Startseite: Kurzfilm statt Umschalter.

- Oben rechts steht jetzt der Kurzfilm „Henoch in 30 Sekunden“ (Dein Tag, Dein Gebetbuch, Dein Leseplan, Dein Sonntag), nur Musik, ohne Sprache. Auf dem Handy folgt er unter der Installation.
- Hell und dunkel je eine eigene Fassung, je nach Tageszeit: von 6 bis 18 Uhr (Ortszeit des Geräts) die helle, sonst die dunkle. Ohne JavaScript entscheidet der Farbmodus. Das Video startet erst auf Klick und wird erst dann geladen. Neuer Ordner `film/` (720 × 1280, je etwa 1,7 MB, mit Standbild).
- Der Umschalter „Am Morgen / Über den Tag / Am Abend“ mit Bildschirmfotos und Funktionsbeschreibungen ist entfernt, ebenso die zugehörigen Regeln in `startseite.css`. Die Fotos in `bilder/` bleiben vorerst liegen, werden aber nicht mehr verwendet.

## 2.0.1 – 12. November 2026

- Startseite: Bei „Am Abend“ wird nur noch das Bildschirmfoto dunkel, der Kasten darum bleibt hell.

## 2.0.0 – 12. November 2026

Neue Gestaltung der Startseite: alles auf einen Blick.

- Oben links Titel „Mit Gott durch den Tag.“, der Knopf „Henoch öffnen“ und darunter die Installation für iPhone und Android. Der Knopf steht damit nur noch einmal auf der Seite.
- Oben rechts die App mit dem Umschalter „Am Morgen / Über den Tag / Am Abend“, ohne JavaScript. Jede Stellung zeigt ein Bildschirmfoto und die zugehörigen Funktionen.
- Bildschirmfotos passend zur Stellung und zum Farbmodus: Morgen „Heute“, Tag „Wort“, Abend „Arena“ in der dunklen Ansicht; Morgen und Tag wechseln im Dunkelmodus auf die dunklen Fotos.
- Alle 31 Bildschirmfotos neu aus der Vorschau der App (Version 1.39.1), je hell und dunkel, mit der schwebenden Glas-Leiste. Startseite, Anleitung und der Beitrag „Ankommen, bleiben, lesen, zuhören“ zeigen im Dunkelmodus die dunklen Fotos.
- Anleitung an die Fotos und den Stand der App angeglichen: Wege unter „Mehr“ (Tag und Woche, App und Daten statt Einstellungen, Zeiten, Darstellung), „Fokus heute“ und „Sonntag dieser Kirchenwoche“ unter Heute, vier Orte der Arena mit dem Treffen am Abendbrunnen, Wüstenzeit (Gewohnheiten unter Mehr → Gewohnheiten, Paket „Erbe“, Abhaken nur unter Heute), neue Lesepläne, Rückblick. Bildbeschreibungen angepasst.
- Farben mit fester Aufgabe: Gold für den Morgen, Weiß für den Tag, Nachtblau für den Abend, Rot für die Rubriken „iPhone“ und „Android“, Dunkelblau für den Knopf. Horizontlinie mit der Sonne als Trenner.
- Darunter „Was Henoch ist“, Grundsätze und Neuigkeiten nebeneinander.
- Unterseiten (Impressum, Datenschutz, Anleitung, Archiv, Beiträge, 404) an die Startseite angeglichen: derselbe Kopf mit „Henoch“ links und dem Menü rechts statt „← Henoch“, die Textspalte beginnt an derselben linken Kante, über dem Fuß die Horizontlinie mit der Sonne. Der Fuß steht überall linksbündig. Inhalte unverändert.
- Eigene Datei `startseite.css`; der gemeinsame Rahmen (Kopf, Kante, Fuß) steht in `style.css` und noch einmal eingebettet in `anleitung/index.html`. Texte unverändert.

## 1.5.2 – 23. Oktober 2026

- Beitrag „Ankommen, bleiben, lesen, zuhören“: Die Begrüßung nennt jetzt auch den Ehemann, der mit seiner Frau ins Gespräch kommen will, und den Abend zu zweit.

## 1.5.1 – 23. Oktober 2026

- Beitrag „Ankommen, bleiben, lesen, zuhören“: Überschrift um „zuhören“ ergänzt, passend zum Treffen am Abendbrunnen. Vorschaubild zum Teilen mit vier Bildschirmen, darunter das Treffen. Titel auf der Startseite und im Archiv angepasst.

## 1.5.0 – 23. Oktober 2026

- Beitrag „Ankommen, bleiben, lesen“: vierter Abschnitt zum Treffen am Abendbrunnen, mit dem Export der Einträge, drei Bildschirmfotos und dem Bibelwort Prediger 4,12. Untertitel „Vier Neuerungen in Henoch“, Vorschaubild, Meldung auf der Startseite und im Archiv angepasst.

## 1.4.1 – 22. Oktober 2026

- Advent-Beitrag: Das Grußwort beginnt mit „Bruder“ und spricht den Leser durchgehend mit „du“ an. Fürwörter für Gott und Christus im eigenen Text groß („Er“, „Seinem Wort“); Zitate bleiben wie in der Quelle.
- README: Regel für Beiträge (Anrede „Bruder“ und „du“, Fürwörter für Gott groß).

## 1.4.0 – 22. Oktober 2026

- Neuer Beitrag: „Ankommen, bleiben, lesen“ über drei Neuerungen in Henoch (Einrichtung, Wüstenwanderung, Lesepläne), mit Bildschirmfotos aus der Vorschau der App und eigenem Vorschaubild zum Teilen. Auf der Startseite und im Archiv eingetragen.

## 1.3.0 – 20. Oktober 2026

Feinschliff.

1. Knopf und Kacheln geben beim Antippen nach (leicht kleiner, Kacheln mit goldenem Rand); Hover nur bei Geräten mit Maus; ohne Bewegung, wenn das Gerät „Bewegung reduzieren“ verlangt.
2. Zweiter Knopf „Henoch öffnen“ unter „So installierst du Henoch“. Die Adresse der App steht damit an zwei Stellen in index.html.
3. Kopf kompakter: Am Handy (390 × 844) sitzt „Henoch öffnen“ jetzt bei 395 statt 488 px.
4. Tap-Ziele: Links im Fuß und „← Henoch“ mindestens 44 px hoch, Einträge im Inhaltsverzeichnis der Anleitung mit mehr Abstand.
5. Schriftgröße in rem statt px, damit sie der Einstellung des Browsers folgt.
6. Echte Kursive der Literata auch auf der Startseite und den Neuigkeiten.
7. Überschriften etwas enger gesetzt.
8. Zeilenhöhen der Überschriften nach Größe gestuft.
9. Abstände auf ein 4er-Raster (Variablen --s1 bis --s7); der Seitenrand bleibt wie in der App bei 18 px.
10. Bildschirmfotos auf Startseite und in der Anleitung einheitlich mit 24 px Radius und Schatten.
11. Bei „Kontrast erhöhen“ kräftigere Linien und Grautöne, Kacheln mit 2 px Rahmen.
12. Ungenutzte Regeln entfernt.
13. Schrift und Farben wie in der App: Fließtext der Anleitung in Literata, Grau und Linkfarbe der Anleitung wie in der App, Symbolgold der Startseite wie in der App.

## 1.2.7 – 16. Oktober 2026

- Kopf und Fuß auf allen Unterseiten gleich: oben „← Henoch“, unten Anleitung, Neuigkeiten, Impressum, Datenschutz und Kontakt. Die Anleitung hat dafür denselben Fuß wie die übrigen Seiten bekommen, die Neuigkeiten zeigen oben nur noch „← Henoch“.

## 1.2.6 – 16. Oktober 2026

- Anleitung: Kopfzeile „Anleitung · Henoch“ ohne Versionsnummer.

## 1.2.5 – 16. Oktober 2026

- Impressum, Datenschutz und 404-Seite: Zurück-Pfeil „← Henoch“ oben links.

## 1.2.4 – 16. Oktober 2026

- Neuigkeiten und Advent-Beitrag: Zurück-Pfeil „← Henoch“ oben links, wie in der Anleitung.

## 1.2.3 – 10. Oktober 2026

- Advent-Beitrag: Satz über die lutherischen Väter vereinfacht.

## 1.2.2 – 10. Oktober 2026

- Advent-Beitrag: Ausdruck und Satzbau überarbeitet. Bibelworte, Zitate und das Grußwort bleiben unverändert.

## 1.2.1 – 10. Oktober 2026

- Advent-Beitrag: Knopf „Wüstenzeit in Henoch einrichten“ entfernt. Er öffnete die App immer auf „Heute“, nicht bei der Wüstenzeit.

## 1.2.0 – 10. Oktober 2026

- Neu: Abschnitt „Neuigkeiten“ auf der Startseite, mit höchstens fünf Beiträgen und dem Archiv nach Jahr und Monat unter henoch.app/neuigkeiten/.
- Erster Beitrag: „Wüstenwanderung im Advent“.
- Unter „So installierst du Henoch“ steht kein eigener Link zur Anleitung mehr; sie ist über die Neuigkeiten und den Fuß jeder Seite erreichbar.
- Im Fuß jeder Seite: Link „Neuigkeiten“.

## 1.1.1 – 9. Oktober 2026

- Kachel „Gebetskammer“ statt „Tagebuch“, wie in Henoch 1.0. Die Kachel „Arena“ nennt Eisenschmiede und Wüstenzeit.

## 1.1.0 – 9. Oktober 2026

- Neu: die Anleitung „Henoch Schritt für Schritt“ unter henoch.app/anleitung/, mit Bildschirmfotos aus der App. Verlinkt unter „So installierst du Henoch“ und im Fuß jeder Seite.

## 1.0.0 – 8. Oktober 2026

Erste offizielle Fassung der Homepage.

- Startseite mit Kopf („Henoch – Mit Gott durch den Tag.“), Einleitung, den sieben Bereichen als Kacheln, Grundsätzen, Bildschirmfotos (hell und dunkel) und Installationsanleitung für iPhone und Android.
- Link zur App unter https://mein.henoch.app.
- Impressum, Datenschutzerklärung und eigene 404-Seite.
- Hell und dunkel nach Einstellung des Geräts, vom schmalen Handy bis zum Rechner.
- Keine Cookies, kein Tracking, keine fremden Server; Schriften lokal eingebunden.
- Vorschaubild für geteilte Links (Open Graph), Favicon, Apple-Touch-Icon, robots.txt und sitemap.xml.
