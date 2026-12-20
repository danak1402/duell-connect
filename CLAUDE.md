# Duell Content-Pipeline

Dieses Repo baut die täglichen Carousels für Instagram und TikTok (@duell.app) und hostet die Bilder für Buffer.
Zielgruppe 18 bis 26. Gesichtslos, Filz und Papier, kein KI-Look.

## Status: Praktikumsmodus (seit 30.11.2026)

Die Agenten bauen und veröffentlichen gerade **nichts selbst**. Daniel und Claude erstellen den Content gemeinsam. Jeder Post, den Daniel freigibt, wird mit spec, Bildern und Daniels Kommentaren unter `data/beispiele/<datum>-<thema>/` abgelegt (`notiz.md`: was Daniel gut fand, was er geändert haben wollte, warum). Jede Kritik landet zusätzlich als Regel in `data/feedback.md`. Das ist der Lernstoff, bevor die Agenten wieder eingesetzt werden.

## Ablauf eines Content-Laufs (pausiert)

1. `python3 tools/next.py` zeigt die Posts für **morgen** (13:00 Parallel, 18:00 Advent). Nur Posts mit `"bauen": true` bauen. Posts mit Status `geplant` oder `live` nie anfassen.
2. **texter** schreibt `posts/<YYYY-MM-DD>-<HH>/spec.json`.
3. **designer** rendert mit `python3 tools/stage.py posts/<id> --no-push`, schaut sich jede Slide an und korrigiert die spec, bis alles sauber ist.
4. **pruefer** prüft gegen die Checkliste unten, pusht mit `python3 tools/stage.py posts/<id>`, legt in Buffer **Entwürfe** an (Instagram und TikTok), setzt in `plan.json` den Status auf `entwurf` und trägt verbrauchte Fragen in `state.json` ein.
5. Am Ende kommt eine Push-Nachricht an Daniel mit Vorschau-Links. Erst wenn Daniel im Lauf mit „ok“ antwortet, werden die Entwürfe auf die Uhrzeit eingeplant und der Status wird `geplant`. Ohne „ok“ bleibt alles Entwurf.

Montags 9:00 läuft zusätzlich **trend-scout** und schreibt `data/trends.md`.

## Dateien

| Pfad | Inhalt |
|---|---|
| `plan.json` | Redaktionsplan: 24 Türchen (18:00) und Parallel-Posts (13:00) mit Format und Status |
| `state.json` | Bereits benutzte Fragen, Ereignisse, Filme, vorgestellte Minigames |
| `data/pool.json` | Fragenpool aus der App: schaetzfrage, wissensfrage, zeitstrahl_sets, zeitstrahl_einzeln, hoeher_tiefer, emoji_kino, red_flags, minigames |
| `data/trends.md` | Wochen-Trends vom trend-scout |
| `data/feedback.md` | Daniels Feedback und Regeln daraus. **Jeder Agent liest das zuerst.** |
| `data/hooks.md` | Hook-Vorlagen auf Deutsch, nach Kategorie, mit Duell-Versionen. Nur für Reels |
| `data/reel-playbook.md` | Wie gute Reels gebaut werden (Hook, Schnitt, Ton), mit Quellen |
| `render/duell.py` | Renderer: spec.json zu 1080x1350 JPGs plus Layout-Prüfung |
| `tools/lint.py` | Text-Prüfung (verbotene Wörter, Zeichen) |
| `tools/stage.py` | lint, render, push, schreibt `buffer.json` |
| `posts/2026-12-02-18/spec.json` | Referenz Advent (Zeitstrahl) |
| `posts/2026-12-01-13/spec.json` | Referenz Liste |

## spec.json

```json
{"date":"2026-12-03","slot":"18","kind":"advent","day":3,"bg":"weiss","footer":"all",
 "header_right":"Türchen 03", "werbung":false,
 "slides":[{"type":"advent_cover", ...}, ...],
 "caption":"...", "alts":["eine pro Slide"], "tiktok_title":"optional, max 90 Zeichen"}
```

`footer`: `"all"` (Advent), Liste von Slide-Nummern (Parallel: nur die Duell-Slide, z. B. `[4]`), oder `"none"`.

### Bausteine (`type`)

| type | Papier | Felder |
|---|---|---|
| `advent_cover` | Bon von oben | spiel, menge_label, menge |
| `rules` | Zettel | lines (3 Regeln), optional title |
| `card` | Tippschein (Zähne unten) | label, text, optional letter, sub, size, top |
| `four_cards` | Zettel + 4 Tippscheine | title, items [[Buchstabe, Text]] x4, optional size |
| `solution` | Bon von oben | rows [[klein, groß]], note, stamp |
| `tomorrow` | Zettel | spiel, teaser |
| `zettel` | Zettel | title (HTML, `<span class="red">` für Akzent), optional text, mute, top, left, w, size |
| `item` | Tippschein | n ("01"), name, text, chips, optional size |
| `bon` | Bon von oben | title, rows, text, stamp |

Alle Bausteine nehmen optional `rot` (Grad, nur aus der festen Liste -2.4, -1.8, -1.6, -1.2, 1.0, 1.4, 1.8, 3.2) und `top`.

## Formate

**Advent 18:00** (Filz grün, rot, weiß im Wechsel ab Türchen 01). Aufbau:
1. `advent_cover` 2. `rules` (Beitrag an Duellpartner schicken, er schickt seine Antwort bevor er die Lösung sieht, wer näher dran/mehr richtig hat holt das Türchen) 3. Frage(n) als `card` oder `four_cards` 4. `solution` 5. `tomorrow` mit dem Spiel von morgen.

Rotation: Schätzfrage 1, 6, 11, 16, 21. Zeitstrahl 2, 7, 12, 17, 22. Höher oder tiefer 3, 8, 13, 18, 23. Emoji-Kino 4, 9, 14, 19. Wissensfrage 5, 10, 15, 20. Großes Finale 24 (je eine Frage aus jedem Spiel).
Höher oder tiefer: ein Thema aus `hoeher_tiefer`, ein Startwert sichtbar, 4 Karten, die jeweils **nur mit der Startkarte** verglichen werden (z. B. „Älter als Klum?“), Auflösung mit allen Werten. Titelbild immer ohne eigene `headline`. Jahreszahlen nie mit Tausenderpunkt.

**Parallel 13:00** (immer schwarzer Filz, header_right passend z. B. „Spieleabend“, „Typen am Tisch“, „Spiel 03/18“, „Red Flags“):
- `liste`: Cover-zettel, 5 `item`s, End-zettel mit Kommentarfrage. Duell ist einer der Plätze (nicht immer Platz 1), Footer nur auf dieser Slide, `"werbung": true` und Caption-Zeile „Werbung: Duell (Platz X) ist unsere eigene App.“ Duell-Text: „Jede Runde: Zwei Namen. Ein Minigame. Alle tippen. Wer richtig liegt, räumt ab. So wird aus jedem Duell ein Showdown.“ Chips: „3 bis 10 Leute“, „Ein Handy“.
- `typen`: Cover-zettel, 5 bis 6 `item`s ohne Nummer oder mit, End-zettel „Wer bist du? Markier ihn.“ Kein App-Bezug, Footer `none`.
- `minigame`: Spiel NN/18 aus `pool.minigames` (nicht Kopfrechnen, nicht Buchstabensalat zuerst). Cover-zettel mit Name, `rules` mit der Regel in 3 Schritten (umformuliert!), `card` „Wer gewinnt bei euch?“, End-zettel. Footer nur auf letzter Slide.
- `red_flags`: Cover „Er ist eine 10/10, aber ...“ bzw. „Sie ist ...“, 5 bis 6 `card`s mit einem Satz aus `red_flags`, End-zettel „Ab welcher bist du raus?“. Footer `none`.
- `reel` (Sonderformat, 9:16 Video): siehe unten.
- `gericht`: `bon` mit einem Streitfall aus dem Alltag am Spieletisch, Urteil zum Abstimmen in den Kommentaren. Footer `none`.

**Reel** (9:16 Video): Das alte Slideshow-Reel ist verworfen (siehe data/feedback.md). Reels folgen data/reel-playbook.md. Ablauf: Recherche, dann Skript (`posts/<id>/script.md`), Daniel gibt "go", erst dann wird das Video gebaut.

## Ab 25.12.2026: neues Konzept (nach dem Adventskalender)

Volles Konzept: Projekt-Doc `claude/social-media-konzept.md`. Kurzfassung:
- **13:00 Duell-Reel:** Gruppenmodus im Fokus (gezogen, alle tippen, Fankurven, Joker). Mix aus Nachbauten viraler Reels, die Daniel schickt, und eigenen Varianten der eigenen Top-Reels (Freundschaft/Verrat-Hooks laufen am besten). Skript zuerst, „go“ abwarten, dann bauen. Inhalt auf 72 % in die sichere Zone zentrieren.
- **18:00 Challenge-Reel:** fester Baukasten, nur Inhalt und Hook wechseln. Hook (herausfordernd) → Level 1 bis 5 mit steigender Schwierigkeit, Timer, Auflösung → Rehook vor Level 5 („Die letzte schafft fast niemand.“) → CTA Kommentar plus Folgen → App-Bezug („Das gibt's als Minigame in Duell“). Keine erfundenen Quoten wie „nur 0,1 % schaffen das“.
- Themen nur aus Duell-Minigames. „Wer ist das?“ nur mit Emoji- oder Text-Hinweisen, keine Promi-Fotos.
- Sonntags Auswertung aus Buffer, dann Wochenvorschlag (7 Reel-Hooks, 7 Challenge-Themen) an Daniel.

## Checkliste (Prüfer, alles muss stimmen)

Sprache
- Kein Wett-Vokabular: Wetten, Einsatz, Pot, Quote, setzen auf. Immer **Tipp / tippen**.
- Kein Alkohol, auch nicht angedeutet (kein Vortrinken, Shots, Kater, Prost).
- „Minigames“ statt „Duelle“ (Ausnahme: „24 Tage. 24 Duelle.“ auf dem Advent-Cover, „Duellpartner“).
- Keine Gedankenstriche, kein Mittelpunkt „·“, keine ✦ oder Glitzer-Emojis.
- Keine Ausfüllfelder, nichts zum Eintragen.
- Keine Seitenzahlen oder Tags wie „1/7“, kein „WISCH →“.
- Handy nie im Fokus. Fokus sind die zwei gezogenen Leute und der Showdown.
- Duzen, kurz, trocken-witzig. Fakten stimmen (im Zweifel nachschlagen).

Design
- Nur die drei Papiertypen: Bon (glatt oben, Abriss unten), Tippschein (Zähne unten), Zettel (Abriss oben und unten). Kanten sind fest im Renderer, nie selbst zeichnen.
- Farben nur aus dem Design System: Papier #F3F0E8, Tinte #2a2622, Grau #5E584D, Duell-Rot #B3341F.
- Filz immer aus `assets/felt/` in Originalhelligkeit, auch in Reels (Grün = `felt-gruen.png`, im Mittel etwa RGB 31/77/58). Kein Abdunkeln, keine Vignette, kein Spotlight, kein eigener Grünton.
- Platz über Umlauten: Großbuchstaben mit Umlaut dürfen nicht in die Zeile darüber ragen.
- Stempel liegt nie auf Text. Papier überdeckt nie den Footer. Nichts ragt seitlich aus dem Bild.
- Footer „Duell App / Jetzt im App Store“: Advent auf allen Slides, Parallel nur auf der Duell-Slide. Kein Stempel „Unsere eigene App“.
- Maximal 10 Slides.

## Buffer

Organisation „My organization“ (6b0dd895a6d47fe0833c5d54), Zeitzone Europe/Berlin.
- Instagram 6b0dd9008541f09ecbfbf9d3: `metadata {"instagram":{"type":"post","shouldShareToFeed":true}}`
- TikTok 6b0dd94b8541f09ecbfbfe0c: `metadata {"tiktok":{"title":"..."}}`
- Carousel: Bilder als `assets: [{"image":{"url":...,"metadata":{"altText":...}}}]` mit den raw-URLs aus `buffer.json`. Reel: `assets: [{"video":{"url":...}}]`.
- Pipeline legt nur Entwürfe an (`saveToDraft: true`, `schedulingType: "automatic"`). Einplanen (`customScheduled` mit `dueAt`) nur nach Daniels „ok“. Nie `shareNow`.
- Free-Plan: höchstens 10 geplante Posts pro Kanal. Vorher mit `list_posts` zählen.
