#!/usr/bin/env python3
"""Monte la vidéo Archmy : minutage -> images (Playwright) -> musique -> mixage.

python3 build.py [--scale 1.0] [--fps 25] [--workers 4] [--only-frames t1,t2,...] [--no-voice]
Prérequis : timings.json (python3 tts.py edge), ffmpeg, playwright (python), numpy.
"""
import argparse, json, os, subprocess, sys, math, wave
import numpy as np
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument("--scale", type=float, default=1.0, help="multiplie les durées de voix (estimation)")
ap.add_argument("--fps", type=int, default=25)
ap.add_argument("--workers", type=int, default=4)
ap.add_argument("--only-frames", default="")
ap.add_argument("--no-voice", action="store_true", help="musique seule (aperçu sans narrateur)")
ap.add_argument("--out", default=os.path.join(HERE, "out", "archmy-presentation.mp4"))
args = ap.parse_args()

PAD_IN = {"intro": 1.0}
GAP, PAD_OUT, DEFAULT_IN = 0.45, 1.0, 0.75
tm = json.load(open(os.path.join(HERE, "timings.json")))


def build_timeline():
    t = 0.0
    scenes = []
    for sc in tm["scenes"]:
        lt = PAD_IN.get(sc["id"], DEFAULT_IN)
        chunks = []
        for c in sc["chunks"]:
            d = c["dur"] * args.scale
            chunks.append({"text": c["text"], "start": round(lt, 3), "dur": round(d, 3), "file": c["file"]})
            lt += d + GAP
        lt += PAD_OUT - GAP
        if sc["id"] == "outro":
            lt += 2.0
        scenes.append({"id": sc["id"], "start": round(t, 3), "dur": round(lt, 3), "chunks": chunks})
        t += lt
    return {"scenes": scenes, "total": round(t, 3)}


TL = build_timeline()
open(os.path.join(HERE, "timeline.js"), "w").write("window.TL=" + json.dumps(TL, ensure_ascii=False) + ";")
print(f"durée totale {TL['total']:.1f} s", file=sys.stderr)
os.makedirs(os.path.join(HERE, "out"), exist_ok=True)


def render_segment(job):
    idx, f0, f1 = job
    from playwright.sync_api import sync_playwright
    seg = os.path.join(HERE, "out", f"seg{idx}.mp4")
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(args.fps), "-c:v", "mjpeg",
                           "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", seg],
                          stdin=subprocess.PIPE)
    with sync_playwright() as pw:
        b = pw.chromium.launch(**LAUNCH)
        p = b.new_page(viewport={"width": 1920, "height": 1080})
        p.goto("file://" + os.path.join(HERE, "stage.html"))
        p.evaluate("document.fonts.ready")
        p.wait_for_timeout(800)
        for f in range(f0, f1):
            p.evaluate(f"render({f / args.fps})")
            ff.stdin.write(p.screenshot(type="jpeg", quality=93))
        b.close()
    ff.stdin.close(); ff.wait()
    return seg


def stills(times):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch(**LAUNCH)
        p = b.new_page(viewport={"width": 1920, "height": 1080})
        p.goto("file://" + os.path.join(HERE, "stage.html"))
        p.evaluate("document.fonts.ready"); p.wait_for_timeout(800)
        for t in times:
            p.evaluate(f"render({t})")
            p.screenshot(path=os.path.join(HERE, "out", f"still_{t:06.2f}.png"))
        b.close()


# ---------- musique : nappe douce + arpège, générée localement ----------
SR = 48000
LAUNCH = {"executable_path": os.environ["CHROME"]} if os.environ.get("CHROME") else {}


def music(total):
    n = int(total * SR)
    t = np.arange(n) / SR
    out = np.zeros((n, 2))
    bpm = 84; beat = 60 / bpm; bar = beat * 4
    # Do maj9 - La m7 - Fa maj7 - Sol sus4 (fréquences MIDI)
    prog = [[48, 55, 59, 62, 64], [45, 52, 55, 60, 64], [41, 48, 52, 57, 60], [43, 50, 55, 60, 62]]
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    nb = int(math.ceil(total / bar)) + 1
    for i in range(nb):
        ch = prog[i % 4]; s0 = int(i * bar * SR); L = int(bar * 1.6 * SR)
        if s0 >= n: break
        L = min(L, n - s0); tt = np.arange(L) / SR
        env = np.minimum(1, tt / 1.2) * np.exp(-np.maximum(0, tt - bar) * 2.5)
        pad = sum(np.sin(2 * np.pi * hz(m) * tt * (1 + d)) for m in ch[1:] for d in (-0.0015, 0.0015)) / 8
        bass = 0.6 * np.sin(2 * np.pi * hz(ch[0] - 12) * tt) * np.exp(-tt * 0.6)
        sig = (0.11 * pad + 0.10 * bass) * env
        out[s0:s0 + L, 0] += sig; out[s0:s0 + L, 1] += sig
        # arpège (croches), panoramique alterné
        arp = [ch[1] + 12, ch[2] + 12, ch[3] + 12, ch[4] + 12, ch[3] + 12, ch[2] + 12, ch[4] + 12, ch[3] + 24]
        for j, m in enumerate(arp):
            a0 = s0 + int(j * beat / 2 * SR); AL = int(1.4 * SR)
            if a0 >= n: break
            AL = min(AL, n - a0); ta = np.arange(AL) / SR
            note = (np.sin(2 * np.pi * hz(m) * ta) + 0.25 * np.sin(4 * np.pi * hz(m) * ta)) * np.exp(-ta * 3.2) * np.minimum(1, ta / 0.004)
            pan = 0.35 + 0.3 * (j % 2)
            out[a0:a0 + AL, 0] += 0.045 * note * (1 - pan); out[a0:a0 + AL, 1] += 0.045 * note * pan
    # fondu d'entrée et de sortie
    fade = np.minimum(1, t / 2.0) * np.minimum(1, (total - t) / 3.0)
    out *= fade[:, None]
    out /= max(1e-9, np.abs(out).max()) / 0.5
    path = os.path.join(HERE, "out", "music_raw.wav")
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((out * 32767).astype(np.int16).tobytes())
    # réverbération douce
    wet = os.path.join(HERE, "out", "music.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-af",
                    "aecho=0.8:0.7:60|140|260:0.35|0.25|0.18,lowpass=f=7000,highpass=f=60", wet], check=True)
    return wet


def voice_track(total):
    n = int(total * SR)
    out = np.zeros((n, 2), dtype=np.float32)
    for sc in TL["scenes"]:
        for c in sc["chunks"]:
            p = os.path.join(HERE, "audio", c["file"])
            with wave.open(p) as w:
                a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).reshape(-1, 2).astype(np.float32) / 32767
            s0 = int((sc["start"] + c["start"]) * SR)
            a = a[: max(0, n - s0)]
            out[s0:s0 + len(a)] += a
    path = os.path.join(HERE, "out", "voice.wav")
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())
    return path


if __name__ == "__main__":
    if args.only_frames:
        stills([float(x) for x in args.only_frames.split(",")]); sys.exit()
    total = TL["total"]
    nf = int(total * args.fps)
    step = math.ceil(nf / args.workers)
    jobs = [(i, i * step, min(nf, (i + 1) * step)) for i in range(args.workers)]
    with ProcessPoolExecutor(args.workers) as ex:
        segs = list(ex.map(render_segment, jobs))
    lst = os.path.join(HERE, "out", "segs.txt")
    open(lst, "w").write("".join(f"file '{s}'\n" for s in segs))
    video = os.path.join(HERE, "out", "video_only.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", video], check=True)
    mus = music(total)
    if args.no_voice:
        af = ["-i", mus, "-filter_complex", "[1:a]volume=1.0,loudnorm=I=-18:TP=-1.5[a]"]
    else:
        vo = voice_track(total)
        af = ["-i", vo, "-i", mus, "-filter_complex",
              "[1:a]highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,volume=1.0,asplit=2[v][sc];"
              "[2:a]volume=0.55[m];[m][sc]sidechaincompress=threshold=0.03:ratio=8:attack=40:release=500[md];"
              "[v][md]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11[a]"]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, *af, "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", args.out], check=True)
    print("ok", args.out)
