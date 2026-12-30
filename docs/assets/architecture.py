"""Render docs/assets/architecture-{light,dark}.svg for the blood-cdp README."""
import pathlib
import sys

FONT = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"
THEMES = {
    "light": {"fill": "#f6f8fa", "border": "#d1d9e0", "fg": "#1f2328", "muted": "#59636e", "accent": "#b0122d"},
    "dark": {"fill": "#151b23", "border": "#3d444d", "fg": "#e6edf3", "muted": "#9198a1", "accent": "#ff4d61"},
}


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(x, y, s, cls="t", anchor="start"):
    a = f' text-anchor="{anchor}"' if anchor != "start" else ""
    return f'  <text x="{x}" y="{y}" class="{cls}"{a}>{esc(s)}</text>'


def box(x, y, w, h):
    return f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" class="box"/>'


def render(t: dict) -> str:
    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="960" height="360" viewBox="0 0 960 360" role="img" aria-labelledby="title desc">',
        '  <title id="title">How blood-cdp drives Chrome</title>',
        '  <desc id="desc">A Blood program calls cdp.Browser methods. cdp.Client sends JSON-RPC commands over one '
        "WebSocket to Chrome, which runs in its own process group with one flat session per page. Launch spawns "
        "Chrome with a temporary profile and waits for DevToolsActivePort; close reaps or kills the process group "
        "and removes the profile.</desc>",
        "  <defs>",
        '    <marker id="head" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">',
        f'      <path d="M0,0 L10,5 L0,10 z" fill="{t["muted"]}"/>',
        "    </marker>",
        '    <marker id="head-accent" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">',
        f'      <path d="M0,0 L10,5 L0,10 z" fill="{t["accent"]}"/>',
        "    </marker>",
        "  </defs>",
        "  <style>",
        f"    text {{ font-family: {FONT}; font-size: 14px; font-variant-ligatures: none; }}",
        f"    .t {{ fill: {t['fg']}; }}",
        f"    .m {{ fill: {t['muted']}; font-size: 13px; }}",
        f"    .a {{ fill: {t['accent']}; font-size: 13px; font-weight: 600; }}",
        f"    .h {{ fill: {t['muted']}; font-size: 13px; }}",
        f"    .box {{ fill: {t['fill']}; stroke: {t['border']}; stroke-width: 1; }}",
        f"    .tab {{ fill: none; stroke: {t['border']}; stroke-width: 1; }}",
        "  </style>",
        # Your program
        box(24, 24, 240, 196),
        text(40, 52, "your Blood program", "h"),
    ]
    code = ["Browser.launch(opts)", "b.new_page()", "b.goto(page, url)", 'b.click(page, "#go")', "b.screenshot(page, ..)", "Browser.close(move b)"]
    for i, line in enumerate(code):
        out.append(text(40, 84 + i * 22, line))
    out += [
        f'  <line x1="268" y1="122" x2="306" y2="122" stroke="{t["muted"]}" stroke-width="1.5" marker-end="url(#head)"/>',
        # cdp.Client
        box(312, 24, 240, 196),
        text(328, 52, "cdp.Client", "a"),
        text(328, 84, "matches replies by id"),
        text(328, 106, "buffers events"),
        text(328, 126, "(4,096 cap, oldest dropped)", "m"),
        text(328, 152, "one session per page"),
        text(328, 174, "30 s default timeout"),
        text(328, 196, "per command", "m"),
        # WebSocket
        f'  <line x1="558" y1="122" x2="690" y2="122" stroke="{t["accent"]}" stroke-width="2.5" marker-start="url(#head-accent)" marker-end="url(#head-accent)"/>',
        text(624, 110, "one WebSocket", "a", "middle"),
        text(624, 142, "JSON-RPC", "m", "middle"),
        f'  <line x1="624" y1="152" x2="624" y2="228" stroke="{t["border"]}" stroke-width="1" stroke-dasharray="3 3"/>',
        text(624, 246, "ws://127.0.0.1:<port>/devtools/browser/<id>", "m", "middle"),
        # Chrome
        box(696, 24, 240, 196),
        text(712, 52, "Chrome, own process group", "h"),
        '  <rect x="712" y="68" width="208" height="34" rx="5" class="tab"/>',
        text(726, 90, "page   sessionId S1"),
        '  <rect x="712" y="110" width="208" height="34" rx="5" class="tab"/>',
        text(726, 132, "page   sessionId S2"),
        text(712, 178, "--remote-debugging-port=0", "m"),
        text(712, 198, "--headless=new", "m"),
        # Lifecycle
        f'  <line x1="24" y1="276" x2="936" y2="276" stroke="{t["border"]}" stroke-width="1"/>',
        text(24, 308, "launch", "a"),
        text(104, 308, "spawn with --user-data-dir=$TMPDIR/cdp-blood-<hex>  \u2192  wait for DevToolsActivePort  \u2192  connect"),
        text(24, 340, "close", "a"),
        text(104, 340, "Browser.close  \u2192  reap, or kill the group after 5 s  \u2192  remove the profile"),
        "</svg>",
    ]
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    dest = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "docs/assets")
    dest.mkdir(parents=True, exist_ok=True)
    for name, theme in THEMES.items():
        (dest / f"architecture-{name}.svg").write_text(render(theme), encoding="utf-8")
        print(dest / f"architecture-{name}.svg")
