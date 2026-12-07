"""Record simulation/index.html to an MP4, frame by frame (deterministic).

Needs: the project folder served at http://127.0.0.1:8765 (python -m http.server 8765 from the project root),
       pip install playwright imageio-ffmpeg, and Google Chrome installed.
Usage:  python simulation/record.py                  -> simulation/MediVector_simulation.mp4
        python simulation/record.py --stills 10 40 80 -> PNG stills only (for review)
        python simulation/record.py --page clip.html --out MediVector_clip_5s.mp4  -> the 5 s demo clip
"""
import os
import subprocess
import sys

import imageio_ffmpeg
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = sys.argv[sys.argv.index("--page") + 1] if "--page" in sys.argv else "index.html"
OUTNAME = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else "MediVector_simulation.mp4"
URL = "http://127.0.0.1:8765/simulation/" + PAGE + "?rec=1"
W, H, FPS = 1600, 900, 24


def main():
    stills = [float(x) for x in sys.argv[sys.argv.index("--stills") + 1:] if x.replace(".", "").isdigit()] if "--stills" in sys.argv else None
    with sync_playwright() as pw:
        b = pw.chromium.launch(channel="chrome", headless=True,
                               args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        page = b.new_page(viewport={"width": W, "height": H})
        page.goto(URL)
        page.wait_for_function("window.__sim && window.__sim.ready", timeout=60000)
        page.evaluate("window.__sim.ready")
        total = page.evaluate("window.__sim.total")
        if stills:
            for t in stills:
                page.evaluate(f"window.__sim.setTime({t})")
                out = os.path.join(HERE, "stills", PAGE.split(".")[0] + f"_t{t:05.2f}.png")
                os.makedirs(os.path.dirname(out), exist_ok=True)
                page.screenshot(path=out)
                print("still", out)
            b.close()
            return
        out = os.path.join(HERE, OUTNAME)
        ff = subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS),
                               "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-preset", "medium", out],
                              stdin=subprocess.PIPE)
        n = int(total * FPS)
        for i in range(n + 1):
            page.evaluate(f"window.__sim.setTime({i / FPS})")
            ff.stdin.write(page.screenshot(type="jpeg", quality=88))
            if i % (FPS * 10) == 0:
                print(f"frame {i}/{n}", flush=True)
        ff.stdin.close(); ff.wait(); b.close()
        print("wrote", out, f"{total:.1f}s")


if __name__ == "__main__":
    main()
