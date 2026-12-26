"""Capture a small, public fixture run. Run from the extracted project root."""
import html
import json
import subprocess
import sys
from pathlib import Path


def run(*args):
    return subprocess.run(args, check=True, text=True, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT).stdout.strip()


def screen(source, target):
    run("google-chrome", "--headless", "--disable-gpu", "--hide-scrollbars",
        "--window-size=1200,820", "--screenshot=" + target,
        Path(source).resolve().as_uri())


def card(index, title, output):
    page = f"""<!doctype html><meta charset=utf-8><style>
    body{{background:#112238;color:#e5f2ff;margin:72px;font:23px monospace}}
    small{{color:#6be2bb}} h1{{font:700 46px sans-serif}}
    pre{{border-left:4px solid #6be2bb;padding:24px;line-height:1.55;
    white-space:pre-wrap;background:#192f49;overflow-wrap:anywhere}}
    </style><small>Viral Lens  /  v1.0.1     ·     {index+1:02} / 03</small>
    <h1>{title}</h1><pre>{html.escape(output)}</pre>"""
    Path("capture.html").write_text(page, encoding="utf8")
    screen("capture.html", f"frame{index}.png")


card(0, "Compare seven sample posts", Path("demo.csv").read_text())
run(sys.executable, "-B", "lens.py", "demo.csv", "report")
screen("report/index.html", "frame1.png")
story = Path("report/story.json").read_text(encoding="utf8")
assert json.loads(story)["scenes"][0]["percent"] == 5
card(2, "Export the storyboard", story)
run("ffmpeg", "-v", "error", "-framerate", "1/4", "-i", "frame%d.png",
    "-vf", "fps=24,format=yuv420p", "-c:v", "libx264", "-movflags",
    "+faststart", "demo.mp4")
Path("frame1.png").rename("preview.png")
