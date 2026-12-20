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
