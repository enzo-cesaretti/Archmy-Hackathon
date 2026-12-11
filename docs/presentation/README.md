# Vidéo de présentation Archmy

**Version actuelle** : [`archmy-presentation.mp4`](archmy-presentation.mp4), vidéo de 2 min 28 en 1080p avec narrateur (voix ElevenLabs « Adrian Laurent », modèle eleven_multilingual_v2, offre gratuite, crédit affiché en fin de vidéo), sous-titres et musique. Les sources sont dans [`source/`](source/) ; les phrases enregistrées sont dans `source/audio-elevenlabs/`.

Chaîne de rendu de la vidéo (1920×1080, 25 i/s, ~2 min 30) : 12 scènes animées en HTML, capturées image par image, sous-titres incrustés, musique générée localement et voix off française.

## Fichiers

- `source/narration.json` : le texte du narrateur, découpé en phrases par scène (une phrase = un sous-titre).
- `source/stage.html` : les scènes et leurs animations (charte de la maquette : Atkinson Hyperlegible, bleu-vert #0B5F78, orange #F2A53A).
- `source/img/` : captures de la maquette (clair et sombre), données fictives.
- `source/fonts/` : polices locales.
- `source/tts.py` : génère la voix, une piste par phrase, et `timings.json`.
- `source/build.py` : calcule le minutage depuis la voix, rend les images, compose la musique, mixe (musique atténuée sous la voix) et encode.

## Produire la version finale avec narrateur

Prérequis : accès réseau à `speech.platform.bing.com` (voix neuronale Microsoft, sans clé), ffmpeg, Chromium.

```bash
pip install edge-tts playwright numpy
cd source && SRC_DIR=audio-elevenlabs python3 tts.py files   # voix ElevenLabs déjà enregistrée ; sinon `tts.py eleven` (clé API) ou `tts.py edge` (voix Microsoft gratuite)
CHROME=/opt/pw-browsers/chromium python3 build.py --out out/archmy-presentation.mp4
```

Le minutage des animations et des sous-titres suit automatiquement la durée réelle de chaque phrase.

## Aperçu sans narrateur

`python3 tts.py pico` (voix hors ligne, sert seulement au minutage), puis `python3 build.py --scale 1.2 --no-voice --out out/apercu.mp4`.
