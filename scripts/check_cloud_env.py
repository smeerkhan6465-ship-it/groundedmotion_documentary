#!/usr/bin/env python3
"""Fast probe of THIS sandbox (Gemini / Claude code execution, Colab, a laptop): what is already installed,
which video writer the engine will use, and how long a render will take. Never downloads or installs anything.

  python3 scripts/check_cloud_env.py          table + verdict (about 5-10 s)
  python3 scripts/check_cloud_env.py --json   machine-readable
"""
import json
import os
import platform
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mm_env  # noqa: E402


def version(mod):
    try:
        m = __import__(mod)
        return getattr(m, "__version__", "yes")
    except Exception:
        return None


def main():
    as_json = "--json" in sys.argv
    t0 = time.time()
    r = {"python": platform.python_version(), "platform": platform.platform(), "cpus": os.cpu_count()}
    for mod, label in (("PIL", "Pillow"), ("numpy", "numpy"), ("cv2", "opencv"), ("scipy", "scipy"),
                       ("imageio", "imageio"), ("imageio_ffmpeg", "imageio-ffmpeg"), ("av", "PyAV")):
        r[label] = version(mod)
    ff = mm_env.find_ffmpeg()
    r["ffmpeg"] = ff
    r["libx264"] = bool(ff and mm_env.ffmpeg_has_encoder(ff, "libx264"))
    r["aac"] = bool(ff and mm_env.ffmpeg_has_encoder(ff, "aac"))
    r["encoder"] = mm_env.pick_encoder()
    fonts = ["Anton-Regular.ttf", "NotoSerif-Regular.ttf", "NotoSerif-Bold.ttf"]
    r["fonts_ok"] = all(os.path.exists(mm_env.font(f)) for f in fonts)
    r["library_ok"] = os.path.exists(os.path.join(mm_env.ASSETS, "library", "CATALOG.md"))
    ok = bool(r["Pillow"] and r["numpy"] and r["fonts_ok"])
    # speed: render 3 frames of the starter at full size
    spf = None
    if ok:
        try:
            import importlib.util
            os.environ.setdefault("MM_SKILL", mm_env.SKILL)
            sp = os.path.join(mm_env.SKILL, "templates", "starter", "reel.py")
            spec = importlib.util.spec_from_file_location("starter_probe", sp)
            m = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(m)
            import mm_engine
            ov = mm_engine.overlay_for(1.0)
            m.R.frame(4.3, 1.0, ov)
            t1 = time.time()
            for t in (1.5, 6.6, 8.4):
                m.R.frame(t, 1.0, ov)
            spf = (time.time() - t1) / 3
        except Exception as e:  # noqa: BLE001
            r["speed_error"] = repr(e)
    r["sec_per_frame"] = spf
    r["probe_seconds"] = round(time.time() - t0, 1)
    if as_json:
        print(json.dumps(r, indent=1))
        return 0 if ok else 1
    yn = lambda v: v if isinstance(v, str) else ("yes" if v else "no")  # noqa: E731
    print("mm-reels cloud check (nothing is installed or downloaded)")
    print(f"  Python {r['python']} on {r['platform']}, {r['cpus']} CPU(s)")
    for k in ("Pillow", "numpy", "opencv", "scipy", "imageio", "imageio-ffmpeg", "PyAV"):
        print(f"  {k:15} {yn(r[k]) if r[k] else 'no'}")
    print(f"  {'ffmpeg':15} {ff or 'no'}" + (f"  (libx264: {yn(r['libx264'])}, aac: {yn(r['aac'])})" if ff else ""))
    print(f"  {'fonts/library':15} {yn(r['fonts_ok'])} / {yn(r['library_ok'])}")
    notes = {
        "ffmpeg": "MP4 H.264 + AAC, phone-ready (best)",
        "pyav": "MP4 H.264 + AAC through PyAV (no ffmpeg binary needed)",
        "cv2": "MP4 (mp4v) WITHOUT sound + the mix as a separate WAV (no ffmpeg / PyAV to join them)",
        "avi": "Motion-JPEG .avi with sound (no video library here); plays in VLC / most Android players",
    }
    print(f"\n  video writer -> {r['encoder']}: {notes[r['encoder']]}")
    print("  voice-over   -> " + ("any format (mp3, m4a, wav ...)" if (ff or r["PyAV"]) else
                                 "WAV only (no decoder for mp3 / m4a here: ask the user to send a .wav)"))
    if spf:
        jobs = max(1, min(4, r["cpus"] or 1))
        for secs in (10, 40):
            est = secs * 30 * spf / jobs * 1.15
            print(f"  speed        -> {spf:.2f} s/frame: a {secs} s reel takes about {est / 60:.1f} min with {jobs} job(s)")
        print("  If this sandbox stops long commands (e.g. ~30 s per run), render with --budget 25 and run the SAME\n"
              "  command again until it says DONE: finished parts are kept.")
    if not ok:
        print("\nNOT READY: Pillow + numpy are required (they are in every standard Python sandbox).")
        return 1
    print("\nREADY")
    return 0


if __name__ == "__main__":
    sys.exit(main())
