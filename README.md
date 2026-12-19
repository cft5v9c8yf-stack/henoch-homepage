# Henoch – Homepage

Version 3.0.4 · live unter **https://henoch.app**

Die Homepage stellt das Henoch-Prinzip vor („Ein Mann, der mit Gott lebt“) und die vier Apps dazu, in der Reihenfolge Gott, Haus, Gemeinde, Training: Henoch (**https://mein.henoch.app**), Haushalter (**https://haushalter.henoch.app**), Schreiber (**https://schreiber.henoch.app**) und Streiter (**https://streiter.henoch.app**).

Reines HTML und CSS, ohne Build-Schritt und ohne Abhängigkeiten. Veröffentlicht über GitHub Pages aus `main` (Datei `CNAME`: `henoch.app`).

## Aufbau

| Datei | Inhalt |
|---|---|
| `index.html` | Startseite: das Henoch-Prinzip mit 1. Mose 5,24, die vier Apps als Karten (auf dem Handy als Rondell), Neuigkeiten, Grundsätze, „So fängst du an“. |
| `prinzip.html` | Das Henoch-Prinzip: Gott, Haus, Gemeinde, Training, mit je einem Bildschirmfoto der App |
| `henoch.html`, `haushalter.html`, `schreiber.html`, `streiter.html` | je eine Seite pro App: Einstieg, zwei Bildschirmfotos, sechs Funktionen, wo die App in der Reihenfolge steht |
| `prinzip.css`, `seiten.css` | Gestaltung der Startseite und der App-Seiten (zusätzlich zu `style.css` und `startseite.css`) |
| `bild/` | Bildschirmfotos der Apps im iPhone- bzw. iPad-Rahmen, als WebP, je hell und `-dunkel` |
| `app/` | die vier App-Symbole für die Leiste unter dem Kopf |
| `anleitung/` | Anleitung „Henoch Schritt für Schritt“ mit eigenen Bildschirmfotos in `anleitung/img/` |
| `impressum.html`, `datenschutz.html`, `404.html` | Unterseiten |
| `startseite.css` | Gestaltung der Startseite; nur von `index.html` geladen. Farben mit fester Aufgabe: Gold für die Sonne, Rot für Rubriken, Dunkelblau für den Knopf. |
| `style.css` | Farben, Schriften und Layout wie in der App, hell und dunkel; dazu der Rahmen aller Seiten (Kopf mit Menü, linke Kante, Fuß). Die Anleitung bettet denselben Rahmen in ihrem eigenen `<style>` ein; bei Änderungen beide Stellen anpassen. |
| `kontakt.js` | setzt die Kontaktadresse erst im Browser zusammen |
| `fonts/` | Literata und Source Sans 3 (SIL Open Font License) |
| `film/` | Seit 3.0.0 nicht mehr verwendet; früher der Kurzfilm „Henoch in 30 Sekunden“, hell (`henoch-30s.mp4`) und dunkel (`-dunkel`), je mit Standbild (`.jpg`); 720 × 1280, H.264, nur Musik. Welche Fassung sichtbar ist, entscheidet die Tageszeit: 6–18 Uhr hell, sonst dunkel (kleines Skript im Kopf von `index.html`; ohne JavaScript der Farbmodus). |
| `bilder/` | frühere Bildschirmfotos der Startseite; seit 2.1.0 nicht mehr verwendet |
| `og.png`, `favicon.svg`, `apple-touch-icon.png`, `logo.svg` | Vorschaubild, Symbole, Kopfgrafik |
| `robots.txt`, `sitemap.xml` | für Suchmaschinen |

## Bildschirmfotos

Alle Bildschirmfotos (Anleitung, Beitrag „Ankommen, bleiben, lesen, zuhören“) stammen aus der Demo-Fassung der App (`tagzeiten`, Zweig `vorschau`, Version 1.39.1, `npm run build:demo`), aufgenommen bei 390 Punkten Breite in doppelter Auflösung, mit ausgeblendetem Demo-Hinweis. Jedes Foto gibt es hell und als `-dunkel`; die Seiten zeigen je nach Farbmodus des Geräts das passende.

## Beiträge unter Neuigkeiten

- Jeder Beitrag beginnt mit „Bruder“ und spricht den Leser direkt mit „du“ an, nie mit „Brüder“, „ihr“ oder „Sie“.
- Fürwörter für Gott, Jesus Christus und den Heiligen Geist werden im eigenen Text groß geschrieben („Er“, „Seine Güte“). Zitate bleiben wie in der Quelle.
- Bibeltexte nach der Lutherbibel 1912, Wort für Wort geprüft.

Änderungen stehen in `CHANGELOG.md`.

## Kontakt

kontakt@henoch.app
