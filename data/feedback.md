# Daniels Feedback (alle Agenten lesen das vor jeder Aufgabe)

Neueste Einträge oben. Jeder Eintrag: Datum, worum es ging, was Daniel gesagt hat, Regel daraus.

## 2026-12-03, Hall of Fame (Story-Highlights)
- Drei Highlights: Takt halten (ms), 10 Sekunden blind (s, Abstand zu 10,00), Wort, nicht Farbe (richtige Wörter in Folge). Je die 3 besten Scores sichtbar, schlechtere Story fliegt raus. Gemeinsame Intro-Story, runde Cover mit „Hall of Fame“.
- Workflow: Daniel schreibt „neuer Hall of Fame in Spiel X, Score Y“. Story erzeugen mit `python3 tools/hof.py "takt=142 ms"` (Schlüssel takt, blind, wort). „Aufgestellt von“ bleibt immer leer, Daniel markiert die Person selbst.

## 2026-12-03, KI-Kennzeichnung
- Daniel: KI-Kennzeichnung immer aus.
- Regel: In Buffer bei Instagram und TikTok immer `isAiGenerated: false` setzen.

## 2026-12-03, Reel 02 „Welcher Freund glaubt nicht an dich“ (bisher bester Post)
- Ergebnis am Abend des Posting-Tags: über 7.000 Aufrufe, 130 Mal an Freunde geschickt, 130 Mal gespeichert, über 115 Likes, Account bei 24 Followern.
- Was drin war: Hook mit sozialem Konflikt (Freund glaubt nicht an dich), Papierfiguren auf Filz, Stimme Christian Plasa (ElevenLabs), Spielerklärung in einem Zug, Verrats-Pointe (bester Freund tippt gegen dich), Schluss „Schick das dem Freund, der garantiert gegen dich tippen würde“.
- Regel: Reels mit Freundschafts-Konflikt als Hook und Teil-Aufforderung am Ende sind der Maßstab. Neue Reels daran messen.

## 2026-12-02, Grün im Reel vs. Adventskalender
- Daniel: Das Grün im Reel vom 2.12. (13 Uhr) ist ein anderes als bei Türchen 01. Einheitlich nach CI bleiben.
- Befund: Reel-Filz im Mittel etwa RGB 17/40/29 mit dunkler Vignette, Türchen 01 und `felt-gruen.png` etwa RGB 31/77/58.
- Regel: Reels und Carousels nutzen denselben Filz aus `assets/felt/` in Originalhelligkeit. Kein Abdunkeln, keine Vignette, kein Spotlight. Vor dem Rendern eines Reels den Filzwert gegen `felt-gruen.png` prüfen.

## 2026-12-02, Türchen 03 (Höher oder tiefer) und Hooks
- Daniel: Hooks nur für Videos und Reels übernehmen. Titelslide des Adventskalenders von Aufbau und Text her gleich lassen.
- Regel: `advent_cover` immer ohne eigene `headline` („24 Tage. 24 Duelle.“). Caption startet mit „Türchen NN von 24.“ Hook-Vorlagen (data/hooks.md) nur in Reels.
- Daniel: Bei Höher oder tiefer sollen alle Karten mit der Startkarte verglichen werden, nicht jeweils mit der Karte davor.
- Regel: Höher oder tiefer im Adventskalender = Startkarte plus 4 Karten, jede Karte wird nur mit der Startkarte verglichen („Älter als Klum?“).

## 2026-11-30, Whamageddon-Carousel (Texter hat Thema selbst gewählt)
- Daniel: "krautig schlecht, hat überhaupt nichts mit App zu tun".
- Regel: Jeder Post hat einen klaren Bezug zu Duell: zum Spielprinzip (zwei werden gezogen, Minigame, alle tippen, Showdown), zu den Minigames oder zu Situationen am Spieletisch, die man mit Duell lösen würde. Reine Trend- oder Popkultur-Themen ohne App-Bezug sind raus, auch wenn sie Reichweite versprechen.
- Regel: Reichweite ist kein Selbstzweck. Ein Post, der nichts über Duell erzählt, ist für uns wertlos.

## 2026-11-30, Praktikumsmodus
- Daniel: Die Agenten sind "im Schülerpraktikum". Daniel und Claude bauen den Content gemeinsam, die Agenten lernen nur mit. Erst wenn eine Zeit lang Content entstanden ist, der Daniel gefällt, werden sie wieder selbst eingesetzt.
- Lernstoff: data/beispiele/ (freigegebene Posts mit Daniels Kommentaren) und diese Datei.

## 2026-11-30, Test-Reel "Höher oder tiefer" (Slideshow aus Carousel-Slides)
- Daniel: "sieht aus als hätte es ein 5-Jähriger geschnitten", "das Format ist arsch für ein Reel".
- Regel: Ein Reel ist nie ein animiertes Carousel. Keine 4:5-Zettel mit Zoom und Wisch im Hochformat.
- Regel: Reels werden für 9:16 gestaltet, mit echtem Schnitt (Rhythmus, Bewegung, Match-Cuts, Texte, die im Takt kommen), Hook in den ersten 1 bis 2 Sekunden, Papier füllt das Bild statt leeren Filz zu zeigen.
- Regel: Reels nicht stumm. Ton oder Stimme gehört zum Konzept.
- Regel: Erst Skript zeigen, Video erst nach Daniels "go".

## Ältere feste Regeln (aus früheren Runden)
- Keine Seitenzahlen, kein "WISCH", kein "·", keine Gedankenstriche, kein ✦, kein Wett- oder Alkohol-Vokabular.
- Nie alles neu bauen, nur das Betroffene ändern.
- Handy nie im Fokus, Fokus sind die zwei gezogenen Leute und der Showdown.
- Gefallen hat: Kassenbon auf Filz (Option A), Tippschein mit Zähnen, App-Reel v3 mit 24 bis 26 s und kräftigen Zooms statt zu schneller Schnitte.
