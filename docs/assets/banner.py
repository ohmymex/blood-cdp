"""Render docs/assets/banner.png (2560x640) for the blood-cdp README.

Uses an HTML/Canvas page with a 4x4 Bayer ordered-dither Blood crimson field and
sharp vector geometry, captured at 2x scale with Chrome/Chromium headless.
"""
import pathlib
import shutil
import subprocess
import sys
import tempfile

HTML = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>blood-cdp banner</title>
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body { width: 1280px; height: 320px; overflow: hidden; background: #140609; }
  .stage {
    position: relative;
    width: 1280px;
    height: 320px;
    overflow: hidden;
    background: #8d0d24;
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, 'Liberation Mono', monospace;
  }
  canvas#bg {
    position: absolute;
    inset: 0;
    width: 1280px;
    height: 320px;
    image-rendering: pixelated;
  }
  .left {
    position: absolute;
    left: 68px;
    top: 0;
    bottom: 0;
    display: flex;
    flex-direction: column;
    justify-content: center;
    gap: 14px;
    z-index: 2;
  }
  .eyebrow {
    font-size: 16px;
    font-weight: 600;
    letter-spacing: 0.06em;
    color: #ffd7dc;
    text-transform: uppercase;
  }
  .title-row {
    display: flex;
    align-items: center;
    gap: 18px;
  }
  .title {
    font-size: 76px;
    font-weight: 800;
    letter-spacing: -0.045em;
    line-height: 0.96;
    color: #ffffff;
  }
  .ver {
    padding: 7px 14px;
    border-radius: 6px;
    background: #0d1117;
    border: 2px solid #2b0910;
    color: #ff6b7c;
    font-size: 17px;
    font-weight: 700;
    letter-spacing: -0.01em;
    margin-top: 8px;
  }
  .sub {
    font-size: 20px;
    font-weight: 500;
    color: #f8e8ea;
    letter-spacing: -0.01em;
  }
  .meta {
    display: flex;
    gap: 14px;
    margin-top: 4px;
    font-size: 14px;
    font-weight: 600;
    color: #ffd0d6;
  }
  .meta span {
    padding: 3px 9px;
    border: 1.5px solid rgba(255, 215, 220, 0.35);
    border-radius: 4px;
    background: rgba(13, 17, 23, 0.28);
  }
  svg#art {
    position: absolute;
    right: 54px;
    top: 34px;
    width: 500px;
    height: 252px;
    z-index: 2;
  }
</style>
</head>
<body>
<div class="stage">
  <canvas id="bg" width="320" height="80"></canvas>

  <div class="left">
    <div class="eyebrow">ohmymex / blood-cdp</div>
    <div class="title-row">
      <div class="title">blood-cdp</div>
      <div class="ver">v0.2.0</div>
    </div>
    <div class="sub">Drive Chrome from Blood over one WebSocket</div>
    <div class="meta">
      <span>pure Blood</span>
      <span>no FFI</span>
      <span>MIT</span>
    </div>
  </div>

  <svg id="art" viewBox="0 0 500 252" xmlns="http://www.w3.org/2000/svg">
    <!-- Hard pixel-style offset shadow for code card -->
    <rect x="14" y="42" width="186" height="170" rx="6" fill="#23060c"/>
    <!-- Code / Client card -->
    <rect x="6" y="34" width="186" height="170" rx="6" fill="#0d1117" stroke="#f5d5d9" stroke-width="2"/>
    <rect x="6" y="34" width="186" height="30" rx="4" fill="#161b22"/>
    <line x1="6" y1="64" x2="192" y2="64" stroke="#30363d" stroke-width="1.5"/>
    <text x="18" y="54" fill="#ff6b7c" font-size="12" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">app.blood</text>
    <circle cx="176" cy="49" r="3.5" fill="#ff4d61"/>

    <text x="18" y="92" fill="#9198a1" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">1</text>
    <text x="34" y="92" fill="#e6edf3" font-size="11.5" font-weight="600" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">launch(opts)</text>

    <rect x="8" y="106" width="182" height="28" fill="#211218"/>
    <rect x="8" y="106" width="3.5" height="28" fill="#ff4d61"/>
    <text x="18" y="124" fill="#ff6b7c" font-size="11.5" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">2</text>
    <text x="34" y="124" fill="#ffffff" font-size="11.5" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">goto(page, url)</text>

    <text x="18" y="154" fill="#9198a1" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">3</text>
    <text x="34" y="154" fill="#e6edf3" font-size="11.5" font-weight="600" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">wait_response()</text>

    <text x="18" y="182" fill="#9198a1" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">4</text>
    <text x="34" y="182" fill="#9198a1" font-size="11.5" font-weight="500" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">close(move b)</text>

    <!-- Single WebSocket wire + diamond packet -->
    <line x1="192" y1="119" x2="274" y2="119" stroke="#23060c" stroke-width="6"/>
    <line x1="192" y1="119" x2="274" y2="119" stroke="#ffffff" stroke-width="3"/>
    <polygon points="198,119 208,112 208,126" fill="#ffffff"/>
    <polygon points="268,119 258,112 258,126" fill="#ffffff"/>
    <rect x="210" y="88" width="46" height="22" rx="4" fill="#0d1117" stroke="#ffffff" stroke-width="1.5"/>
    <text x="233" y="103" text-anchor="middle" fill="#ffd7dc" font-size="11" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">ws://</text>
    <polygon points="233,131 241,139 233,147 225,139" fill="#0d1117" stroke="#ff6b7c" stroke-width="2"/>

    <!-- Hard pixel-style offset shadow for browser viewport -->
    <rect x="282" y="28" width="212" height="198" rx="7" fill="#23060c"/>
    <!-- Browser window -->
    <rect x="274" y="20" width="212" height="198" rx="7" fill="#f6f8fa" stroke="#0d1117" stroke-width="2.5"/>
    <rect x="274" y="20" width="212" height="32" rx="5" fill="#e6eaef"/>
    <line x1="274" y1="52" x2="486" y2="52" stroke="#c8d1dc" stroke-width="1.5"/>
    <circle cx="290" cy="36" r="4" fill="#b0122d"/>
    <circle cx="304" cy="36" r="4" fill="#adb7c2"/>
    <circle cx="318" cy="36" r="4" fill="#adb7c2"/>
    <rect x="330" y="28" width="144" height="16" rx="3" fill="#ffffff" stroke="#c8d1dc" stroke-width="1.2"/>
    <text x="338" y="40" fill="#57606a" font-size="9.5" font-weight="600" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">127.0.0.1:49218</text>

    <!-- Inside browser: crisp search input + button -->
    <rect x="290" y="68" width="124" height="26" rx="4" fill="#ffffff" stroke="#1f2328" stroke-width="1.8"/>
    <text x="300" y="85" fill="#1f2328" font-size="11.5" font-weight="600" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">Lamp</text>
    <rect x="333" y="74" width="2" height="14" fill="#b0122d"/>
    <rect x="422" y="68" width="48" height="26" rx="4" fill="#b0122d"/>
    <text x="446" y="85" text-anchor="middle" fill="#ffffff" font-size="11" font-weight="700" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">GO</text>

    <!-- Pointer clicking GO -->
    <path d="M454 90 L454 111 L460 106 L464 114 L468 112 L464 104 L471 104 Z" fill="#0d1117" stroke="#ffffff" stroke-width="1.6" stroke-linejoin="round"/>

    <!-- Captured JSON response card -->
    <rect x="290" y="108" width="180" height="92" rx="5" fill="#0d1117" stroke="#b0122d" stroke-width="2"/>
    <rect x="302" y="120" width="48" height="18" rx="3" fill="#ff4d61"/>
    <text x="326" y="133" text-anchor="middle" fill="#0d1117" font-size="10.5" font-weight="800" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">200 OK</text>
    <text x="458" y="133" text-anchor="end" fill="#9198a1" font-size="9.5" font-weight="600" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">json</text>
    <text x="302" y="156" fill="#e6edf3" font-size="10.5" font-weight="600" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">{ "item": "Lamp",</text>
    <text x="302" y="172" fill="#e6edf3" font-size="10.5" font-weight="600" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">  "price": <tspan fill="#ff6b7c">42.00</tspan>,</text>
    <text x="302" y="188" fill="#e6edf3" font-size="10.5" font-weight="600" font-family="ui-monospace, SFMono-Regular, Menlo, monospace">  "ok": true }</text>
  </svg>
</div>

<script>
const canvas = document.getElementById('bg');
const ctx = canvas.getContext('2d');
const W = canvas.width, H = canvas.height;
const img = ctx.createImageData(W, H);
const bayer = [
  [0,  8,  2, 10],
  [12, 4, 14,  6],
  [3, 11,  1,  9],
  [15, 7, 13,  5],
];
const palette = [
  [26,  6, 11],
  [78,  8, 22],
  [136, 14, 36],
  [176, 18, 45],
  [208, 30, 56],
];
for (let y = 0; y < H; y++) {
  for (let x = 0; x < W; x++) {
    const nx = x / W;
    const ny = y / H;
    // Directional crimson band peaking behind the right illustration, stepping cleanly into dark edges.
    const ridge = Math.sin(nx * 5.2 + 0.4) * 0.14 + Math.cos(nx * 11.5) * 0.06;
    const distEdge = Math.min(ny * 2.2, (1 - ny) * 2.2);
    let tone = 0.58 + nx * 0.28 + ridge - (1 - Math.min(1, distEdge)) * 0.34;
    // Subtle dark vignette at far left edge so text contrast stays ultra-crisp.
    tone -= Math.max(0, 0.24 - nx) * 0.55;
    tone = Math.max(0, Math.min(1, tone));
    const scaled = tone * (palette.length - 1);
    const base = Math.floor(scaled);
    const frac = scaled - base;
    const thr = (bayer[y & 3][x & 3] + 0.5) / 16;
    const idx = Math.min(palette.length - 1, base + (frac > thr ? 1 : 0));
    const [r, g, b] = palette[idx];
    const p = (y * W + x) * 4;
    img.data[p] = r;
    img.data[p + 1] = g;
    img.data[p + 2] = b;
    img.data[p + 3] = 255;
  }
}
ctx.putImageData(img, 0, 0);
</script>
</body>
</html>
"""


def find_chrome() -> str:
    for name in ("google-chrome", "chromium", "chromium-browser"):
        found = shutil.which(name)
        if found:
            return found
    mac = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    if pathlib.Path(mac).exists():
        return mac
    raise SystemExit("no Chrome/Chromium binary found")


def main() -> None:
    dest = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "docs/assets/banner.png").resolve()
    dest.parent.mkdir(parents=True, exist_ok=True)
    chrome = find_chrome()
    with tempfile.TemporaryDirectory(prefix="cdp-banner-") as tmp:
        html_path = pathlib.Path(tmp) / "banner.html"
        html_path.write_text(HTML, encoding="utf-8")
        subprocess.run(
            [
                chrome,
                "--headless=new",
                "--disable-gpu",
                "--hide-scrollbars",
                "--force-device-scale-factor=2",
                "--window-size=1280,320",
                f"--screenshot={dest}",
                html_path.as_uri(),
            ],
            check=True,
        )
    print(dest)


if __name__ == "__main__":
    main()
