#!/usr/bin/env python3
"""Génère la voix off, un fichier par phrase, et timings.json.

Usage : python3 tts.py edge   (voix neuronale Microsoft, besoin de speech.platform.bing.com)
        python3 tts.py pico   (voix hors ligne, sert seulement à estimer le minutage)
Variables : VOICE (défaut fr-FR-HenriNeural), RATE (défaut -4%)
"""
import json, os, subprocess, sys, asyncio

HERE = os.path.dirname(os.path.abspath(__file__))
backend = sys.argv[1] if len(sys.argv) > 1 else "edge"
VOICE = os.environ.get("VOICE", "fr-FR-HenriNeural")
RATE = os.environ.get("RATE", "-4%")
out = os.path.join(HERE, "audio")
os.makedirs(out, exist_ok=True)
scenes = json.load(open(os.path.join(HERE, "narration.json")))


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", p]).decode().strip())


async def edge(text, mp3):
    import edge_tts
    proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
    c = edge_tts.Communicate(text, VOICE, rate=RATE, proxy=proxy)
    await c.save(mp3)


timings = []
for sc in scenes:
    items = []
    for i, text in enumerate(sc["chunks"]):
        wav = os.path.join(out, f"{sc['id']}_{i}.wav")
        if backend == "edge":
            mp3 = wav[:-4] + ".mp3"
            for attempt in range(4):
                try:
                    asyncio.run(edge(text, mp3)); break
                except Exception as e:
                    print("retry", e, file=sys.stderr)
            src = mp3
        else:
            src = wav[:-4] + ".raw.wav"
            subprocess.run(["pico2wave", "-l", "fr-FR", "-w", src, text.replace("«", "").replace("»", "")], check=True)
        # 48 kHz stéréo, silences de début/fin retirés
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af",
                        "silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse",
                        "-ar", "48000", "-ac", "2", wav], check=True)
        items.append({"text": text, "file": os.path.basename(wav), "dur": round(dur(wav), 3)})
        print(sc["id"], i, items[-1]["dur"], file=sys.stderr)
    timings.append({"id": sc["id"], "chunks": items})
json.dump({"backend": backend, "voice": VOICE if backend == "edge" else "pico", "scenes": timings},
          open(os.path.join(HERE, "timings.json"), "w"), ensure_ascii=False, indent=1)
