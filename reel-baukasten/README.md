# Reel-Baukasten

Sicherung der Skripte, mit denen Claude die Papierfiguren-Reels baut (Filz Tanne, Figuren, Zettel, Stempel, sichere Zone 72 %).

## Aufbau eines Reels

Ein Reel besteht aus drei Teilen, die zu einer Datei zusammengesetzt werden:

- `vorlage/head.py`: Grundlagen (Farben, Pfade, `figure()`, `sofa()`, `zet()`), Dauer `DUR` und Ausgabeordner `OUT` anpassen.
- `reels/<reel>_body.py`: Szenen, Untertitel, Zeitpunkte aus `timeline.json`, HTML und JS mit `setT(t)`.
- `vorlage/tail.py`: Rendert mit Playwright, Szene für Szene (`CUTS`) per ffmpeg, dann concat zu `video.mp4`.

```
cat head.py <reel>_body.py tail.py > reel.py
python3 reel.py frames 1.5 8.2 20     # Standbilder prüfen
python3 reel.py render                # ganzes Video
python3 <reel>_audio.py               # Ton (Beat, Effekte, Stimme, Ducking) -> ton_final.wav
ffmpeg -i video.mp4 -i ton_final.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest out.mp4
```

## Stimme

ElevenLabs, Stimme Christian Plasa (`nsFsExJHz4xV1sOX6Kdn`), Modell `eleven_v4`, ein Take pro Satz.
Tempo `atempo=1.08`, Wortzeiten durch denselben Faktor teilen. Aus den Wortzeiten und Pausen pro Satz entsteht `timeline.json` (`segs` mit offset/start/end, `words` mit text/t/seg).

## Ordner

- `vorlage/`: aktuelle Grundbausteine inklusive `sfx.py` (synthetische Soundeffekte).
- `reels/`: Szenen-Dateien der Reels 20 bis 23 als Vorlage für neue Reels.
- `aelter/`: frühere Skripte (Reel 4, 5, 13, 14, Figurentest).

Assets (Filz, Fonts, Grain) liegen in `assets/`, das App-Icon im Repo `duell` unter `assets/AppIcon-1024.png`.

## Challenge-Reels (Englisch, play.duell)

Layout B: dunkler Hintergrund #2a2622 mit Grain, fünf Fortschrittspunkte, Level-Stufen Easy bis Almost impossible, Countdown, Level 5 ohne Auflösung mit Kommentar-CTA.
Ablauf: Hook, Tease, L1, L2, App-Hinweis, L3, Warnung, L4, Follow, L5, Ende. Stimme Emmett (`ySr9tfpEeN2Sp5JTEEW1`), `atempo=1.05`.

- `challenge/challenge_en.py` + `audio.py` + `ep.json`: Flaggen-Challenge (Flag Rush).
- `challenge/higher-lower/`: **Grundrahmen für alle Higher-or-Lower-Folgen** (von Daniel abgenommen, 23.12.2026). Basiskarte oben, gerade (nicht schief). Darunter die wechselnde Karte, gerade, mit Buttons Higher/Lower. Hook: Basiskarte plus einmaliger verschwommener Schnelldurchlauf, dann großer Frame „Can you get all 5?“ bis Level 1, kein zweiter Durchlauf. Für eine neue Folge nur `ep.json` tauschen (base, items mit val/hi, title_html, kicker) und die themenabhängigen Stimmen neu erzeugen: hook, ans0 bis ans3. Zahlen immer vorher mit Quellen prüfen.
- `challenge/voices-en/`: fertige, wiederverwendbare Stimm-Takes (Texte in `voices.json`). Spart ElevenLabs-Credits. In `ep.json` per absolutem Pfad eintragen. Nur neu erzeugen, wenn sich der Text ändert.

Befehle: `python3 hl.py frames 1 3 12` zum Prüfen, `python3 audio.py && python3 hl.py render`, dann Ton muxen wie oben.
