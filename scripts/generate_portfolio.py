#!/usr/bin/env python3
"""Generate adaptive SVG visuals, OpenGraph card, and GitHub Pages site from portfolio.yaml."""
from __future__ import annotations

from html import escape
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
DATA = yaml.safe_load((ROOT / "portfolio.yaml").read_text(encoding="utf-8"))

ASSETS = ROOT / "assets"
PROJECTS = ASSETS / "projects"
SITE = ROOT / "site"
GEN = ROOT / "generated"
for directory in (ASSETS, PROJECTS, SITE, GEN):
    directory.mkdir(parents=True, exist_ok=True)

SVG_CSS = """
:root{color-scheme:light dark;--bg:#0d1117;--panel:#161b22;--inner:#010409;--fg:#f0f6fc;--muted:#8b949e;--border:#30363d;--green:#3fb950;--blue:#58a6ff;--purple:#bc8cff}
@media(prefers-color-scheme:light){:root{--bg:#ffffff;--panel:#f6f8fa;--inner:#f6f8fa;--fg:#1f2328;--muted:#57606a;--border:#d0d7de;--green:#1a7f37;--blue:#0969da;--purple:#8250df}}
text{font-family:ui-monospace,SFMono-Regular,Menlo,Monaco,Consolas,"Liberation Mono",monospace}
.fg{fill:var(--fg)}.muted{fill:var(--muted)}.green{fill:var(--green)}.blue{fill:var(--blue)}.purple{fill:var(--purple)}
.box{fill:var(--panel);stroke:var(--border)}
"""


def build_hero_svg(identity: dict) -> str:
    name_upper = escape(identity["name"].upper())
    terminal_title = escape(identity["terminal_title"])
    role_line = escape(identity["role_line"])
    headline = escape(identity["headline"])
    subline = escape(identity["subline"])
    loop_text = escape(identity["loop"])
    # Approximate monospace cursor x-offset after loop text
    cursor_x = 58 + int(len(identity["loop"]) * 10.4) + 10
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="360" viewBox="0 0 1200 360" role="img" aria-labelledby="title desc">
<title id="title">{escape(identity["name"])} — {role_line}</title>
<desc id="desc">Editorial terminal hero for {escape(identity["name"])}'s GitHub profile.</desc>
<style>{SVG_CSS}
.inner{{fill:var(--inner);stroke:var(--border)}}
.tiny{{font-size:14px}}.small{{font-size:17px}}.body{{font-size:20px}}.h1{{font-size:44px;font-weight:700;letter-spacing:-1px}}
.cursor{{animation:blink 1.05s steps(1,end) infinite}}@keyframes blink{{50%{{opacity:0}}}}
</style>
<rect fill="var(--bg)" width="1200" height="360" rx="18"/>
<rect class="inner" x="28" y="28" width="1144" height="304" rx="14"/>
<circle cx="55" cy="54" r="6" fill="#ff5f56"/><circle cx="75" cy="54" r="6" fill="#ffbd2e"/><circle cx="95" cy="54" r="6" fill="#27c93f"/>
<text class="muted tiny" x="114" y="59">{terminal_title}</text>
<text class="green small" x="58" y="108">$ whoami</text>
<text class="fg h1" x="58" y="160">{name_upper}</text>
<text class="blue body" x="58" y="200">{role_line}</text>
<text class="muted small" x="58" y="244">{headline}</text>
<text class="fg small" x="58" y="276">{subline}</text>
<text class="purple small" x="58" y="308">{loop_text}</text>
<rect class="green cursor" x="{cursor_x}" y="292" width="10" height="18" rx="1"/>
</svg>'''


def build_project_svg(project: dict) -> str:
    steps = project["pipeline"]
    xs = [38, 250, 462, 674]
    accent_map = {"green": "var(--green)", "blue": "var(--blue)", "purple": "var(--purple)"}
    accent_css = project.get("accent", "green")
    stroke = accent_map.get(accent_css, "var(--green)")

    nodes = []
    edges = []
    for idx, step in enumerate(steps[:4]):
        nodes.append(
            f'<rect class="box" x="{xs[idx]}" y="102" width="176" height="68" rx="12"/>'
            f'<text class="fg" x="{xs[idx] + 88}" y="142" text-anchor="middle" font-size="14" font-weight="700">{escape(step)}</text>'
        )
        if idx < len(steps[:4]) - 1:
            edges.append(
                f'<path d="M{xs[idx] + 176} 136 H{xs[idx + 1] - 12}" stroke="{stroke}" stroke-width="2"/>'
                f'<path d="M{xs[idx + 1] - 18} 130 l8 6 -8 6" fill="none" stroke="{stroke}" stroke-width="2"/>'
            )

    category = escape(project.get("category", project["id"].upper()))
    tagline = escape(project["tagline"])
    evidence = escape(project["evidence"])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="888" height="224" viewBox="0 0 888 224" role="img" aria-label="{escape(project["name"])} pipeline diagram">
<style>{SVG_CSS}</style>
<rect width="888" height="224" rx="16" fill="var(--bg)" stroke="var(--border)"/>
<text class="{accent_css}" x="38" y="38" font-size="13" font-weight="700">{category}</text>
<text class="fg" x="38" y="70" font-size="21" font-weight="700">{tagline}</text>
{"".join(edges)}
{"".join(nodes)}
<text class="muted" x="38" y="202" font-size="12.5">{evidence}</text>
</svg>'''


def build_lineage_svg(pillars: list[dict]) -> str:
    left_blocks = []
    right_blocks = []
    edges = []
    y_start = 132
    y_step = 88

    for idx, pillar in enumerate(pillars[:4]):
        y = y_start + idx * y_step
        title = escape(pillar["title"])
        subtitle = escape(pillar["subtitle"])
        targets = escape(" · ".join(pillar["targets"]))
        is_upcoming = "upcoming" in targets.lower()
        dash = ' stroke-dasharray="6 5"' if is_upcoming else ""
        repo_cls = "purple" if is_upcoming else ("blue" if pillar["id"] == "curation" else "green")

        left_blocks.append(
            f'<g><rect class="box" x="54" y="{y}" width="450" height="68" rx="12"/>'
            f'<text class="fg label" x="76" y="{y + 29}">{title}</text>'
            f'<text class="muted small" x="76" y="{y + 52}">{subtitle}</text></g>'
        )
        right_blocks.append(
            f'<g><rect class="box" x="720" y="{y + 6}" width="426" height="56" rx="10"{dash}/>'
            f'<text class="{repo_cls} label" x="742" y="{y + 40}">{targets}</text></g>'
        )
        mid_y = y + 34
        edges.append(
            f'<path class="edge2" d="M504 {mid_y} C600 {mid_y} 625 {mid_y} 720 {mid_y}"/>'
        )

    # Cross-link Agentic AI pillar to upcoming ADK-Robotics bridge
    if len(pillars) >= 2:
        edges.append(
            f'<path class="edge" d="M504 {y_start + 34} C615 {y_start + 54} 625 {y_start + y_step + 34} 720 {y_start + y_step + 34}"/>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="520" viewBox="0 0 1200 520" role="img" aria-labelledby="ltitle ldesc">
<title id="ltitle">Focus pillars to repositories</title>
<desc id="ldesc">Architecture map connecting Sudeep Chakraborty's technical pillars to live and upcoming repositories.</desc>
<style>{SVG_CSS}
.edge{{stroke:var(--border);stroke-width:2;fill:none}}
.edge2{{stroke:var(--blue);stroke-width:2;fill:none;stroke-dasharray:6 6}}
.label{{font-size:17px;font-weight:600}}
.small{{font-size:13.5px}}
.h{{font-size:23px;font-weight:700}}
</style>
<rect fill="var(--bg)" width="1200" height="520" rx="18" stroke="var(--border)"/>
<text class="fg h" x="54" y="48">PILLAR → REPOSITORY SYSTEM</text>
<text class="muted small" x="54" y="74">focused public profile in README.md · earlier preserved repos indexed cleanly in PORTFOLIO.md</text>
<text class="blue label" x="54" y="114">FOCUS PILLARS</text>
<text class="green label" x="720" y="114">REPOSITORIES</text>
{"".join(edges)}
{"".join(left_blocks)}
{"".join(right_blocks)}
<text class="muted small" x="54" y="494">dashed blue = direct pillar ownership · solid = cross-pillar bridge · dashed box = next flagship slot</text>
</svg>'''


def build_og_card(identity: dict) -> str:
    labels = " · ".join(["GOOGLE ADK", "MULTI-AGENT AI", "ROBOTICS", "APPLIED ML", "CURATED GUIDES"])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630" role="img">
<style>{SVG_CSS}</style>
<rect width="1200" height="630" fill="var(--bg)"/>
<rect class="box" x="42" y="42" width="1116" height="546" rx="22"/>
<text class="green" x="82" y="108" font-size="18">{escape(identity["terminal_title"]).upper()}</text>
<text class="fg" x="82" y="190" font-size="54" font-weight="800">{escape(identity["name"])}</text>
<text class="blue" x="82" y="250" font-size="25">{escape(identity["role_line"])}</text>
<line x1="82" y1="300" x2="1118" y2="300" stroke="var(--border)"/>
<text class="fg" x="82" y="362" font-size="21">{labels}</text>
<text class="muted" x="82" y="422" font-size="19">{escape(identity["headline"])}</text>
<text class="green" x="82" y="526" font-size="20">github.com/{escape(identity["handle"])}</text>
<text class="muted" x="1118" y="526" text-anchor="end" font-size="16">{escape(identity["loop"])}</text>
</svg>'''


def build_site_html(data: dict) -> str:
    identity = data["identity"]
    now_items = "".join(
        f'<div class="pill"><span class="label">{escape(item["label"])}</span> '
        f'<strong>{escape(item["project"])}</strong> — {escape(item["text"])}</div>'
        for item in data["now"]
    )
    cards = "".join(
        f'<article class="card">'
        f'<a href="{escape(p["repo"])}" target="_blank" rel="noopener">'
        f'<img src="./assets/projects/{escape(p["id"])}.svg" alt="{escape(p["name"])} pipeline architecture"/>'
        f'</a>'
        f'<p>{escape(p["audience"])}</p>'
        f'<div class="tags">{"".join(f"<span>{escape(t)}</span>" for t in p["stack"])}</div>'
        f'</article>'
        for p in data["projects"]
    )
    principles = "".join(f'<li>{escape(pr)}</li>' for pr in data["principles"])
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8"/>
  <meta name="viewport" content="width=device-width,initial-scale=1"/>
  <title>{escape(identity["name"])} — Agentic AI, Google ADK &amp; Robotics</title>
  <meta name="description" content="{escape(identity["headline"])}"/>
  <meta property="og:title" content="{escape(identity["name"])} — {escape(identity["role_line"])}"/>
  <meta property="og:description" content="{escape(identity["headline"])}"/>
  <meta property="og:image" content="https://raw.githubusercontent.com/{escape(identity["handle"])}/{escape(identity["handle"])}/main/assets/og-card.svg"/>
  <meta property="og:type" content="website"/>
  <style>
    :root{{color-scheme:light dark;--bg:#0d1117;--panel:#161b22;--fg:#f0f6fc;--muted:#8b949e;--border:#30363d;--green:#3fb950;--blue:#58a6ff}}
    @media(prefers-color-scheme:light){{:root{{--bg:#ffffff;--panel:#f6f8fa;--fg:#1f2328;--muted:#57606a;--border:#d0d7de;--green:#1a7f37;--blue:#0969da}}}}
    *{{box-sizing:border-box}}
    body{{max-width:1080px;margin:0 auto;padding:40px 24px 72px;background:var(--bg);color:var(--fg);font:16px/1.6 system-ui,-apple-system,Segoe UI,Roboto,sans-serif}}
    a{{color:var(--blue);text-decoration:none}}a:hover{{text-decoration:underline}}
    .hero img,.lineage img{{width:100%;height:auto;display:block;border-radius:14px}}
    .links{{display:flex;gap:18px;flex-wrap:wrap;margin:18px 0 28px;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:14px}}
    h2{{margin:48px 0 16px;font-size:22px;letter-spacing:-0.3px}}
    .now{{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:14px}}
    .pill,.card{{background:var(--panel);border:1px solid var(--border);border-radius:14px;padding:16px}}
    .label{{font-family:ui-monospace,monospace;font-size:12px;font-weight:700;color:var(--green);margin-right:6px}}
    .grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(440px,1fr));gap:18px}}
    .card img{{width:100%;height:auto;display:block;border-radius:10px}}
    .card p{{margin:12px 0 10px;color:var(--muted);font-size:14.5px}}
    .tags{{display:flex;flex-wrap:wrap;gap:6px}}
    .tags span{{font-family:ui-monospace,monospace;font-size:12px;padding:2px 8px;border-radius:999px;border:1px solid var(--border);color:var(--muted)}}
    .principles{{display:flex;flex-wrap:wrap;gap:10px;list-style:none;padding:0;margin:0}}
    .principles li{{font-family:ui-monospace,monospace;font-size:13px;padding:6px 12px;border:1px solid var(--border);border-radius:8px;background:var(--panel)}}
    footer{{margin-top:56px;padding-top:20px;border-top:1px solid var(--border);color:var(--muted);font-size:14px}}
    @media(max-width:640px){{.grid{{grid-template-columns:1fr}}}}
  </style>
</head>
<body>
  <div class="hero"><img src="./assets/hero.svg" alt="{escape(identity["name"])} terminal banner"/></div>
  <nav class="links">
    <a href="{escape(identity["github"])}">GitHub</a>
    <a href="{escape(identity["linkedin"])}">LinkedIn</a>
    <a href="{escape(identity["github"])}?tab=repositories">All Repositories</a>
  </nav>

  <h2>Now</h2>
  <section class="now">{now_items}</section>

  <h2>Start Here</h2>
  <section class="grid">{cards}</section>

  <h2>Pillar → Repository Map</h2>
  <div class="lineage"><img src="./assets/lineage.svg" alt="Focus pillars to repositories diagram"/></div>

  <h2>How I Judge the Work</h2>
  <ul class="principles">{principles}</ul>

  <footer>
    Generated from <code>portfolio.yaml</code> · <a href="{escape(identity["github"])}">github.com/{escape(identity["handle"])}</a> · <a href="{escape(identity["linkedin"])}">LinkedIn</a>
  </footer>
</body>
</html>'''


def build_generated_md(data: dict) -> str:
    lines = ["# Generated portfolio summary", "", "Source: `portfolio.yaml`", "", "## Featured systems", ""]
    for p in data["projects"]:
        lines += [
            f"### [{p['name']}]({p['repo']})",
            p["audience"],
            "",
            f"- **Mechanism:** `{p['mechanism']}`",
            f"- **Proof:** {p['evidence']}",
            "",
        ]
    return "\n".join(lines)


def main() -> None:
    identity = DATA["identity"]
    (ASSETS / "hero.svg").write_text(build_hero_svg(identity), encoding="utf-8")
    (ASSETS / "lineage.svg").write_text(build_lineage_svg(DATA["pillars"]), encoding="utf-8")
    (ASSETS / "og-card.svg").write_text(build_og_card(identity), encoding="utf-8")
    for project in DATA["projects"]:
        (PROJECTS / f"{project['id']}.svg").write_text(build_project_svg(project), encoding="utf-8")
    (SITE / "index.html").write_text(build_site_html(DATA), encoding="utf-8")
    (GEN / "portfolio.md").write_text(build_generated_md(DATA), encoding="utf-8")
    print(f"Generated hero, lineage, og-card, {len(DATA['projects'])} project cards, site/index.html, and generated/portfolio.md")


if __name__ == "__main__":
    main()
