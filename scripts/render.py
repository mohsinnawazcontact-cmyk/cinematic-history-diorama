import sys
import subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright

def render_scene(html_file: str, duration: float, output_mp4: str = "output.mp4", fps: int = 24):
    total_frames = int(fps * duration)
    html_uri = Path(html_file).resolve().as_uri() + "?render=1"
    frames_dir = Path("frames_tmp")
    frames_dir.mkdir(exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1920, "height": 960}, device_scale_factor=1)
        page.goto(html_uri, wait_until="networkidle")

        for i in range(total_frames):
            t = i / fps
            page.evaluate(f"window.seekTo({t})")
            page.locator("#viewport").screenshot(path=str(frames_dir / f"frame_{i:04d}.png"))
            if i % fps == 0:
                print(f"[{i}/{total_frames}] {t:.1f}s")

        browser.close()

    subprocess.run([
        "ffmpeg", "-y",
        "-framerate", str(fps),
        "-i", str(frames_dir / "frame_%04d.png"),
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-crf", "16",
        "-preset", "medium",
        output_mp4
    ], check=True)
    print(f"Rendered -> {output_mp4}")

if __name__ == "__main__":
    html = sys.argv[1] if len(sys.argv) > 1 else "napoleon_doc_2to1.html"
    dur = float(sys.argv[2]) if len(sys.argv) > 2 else 30.0
    out = sys.argv[3] if len(sys.argv) > 3 else "output.mp4"
    render_scene(html, dur, out)