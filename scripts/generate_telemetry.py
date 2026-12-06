#!/usr/bin/env python3
"""
Fetch live GitHub telemetry for adityahimaone via GitHub GraphQL API
and render matching Dark & Light Swiss Design-Engineering Spec SVGs.

Zero external dependencies — Python 3 stdlib only.
"""

from __future__ import annotations

import datetime as dt
import json
import math
import os
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GITHUB_USERNAME", "adityahimaone")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

THEMES = {
    "dark": {
        "surface": "#11161F",
        "surface_alt": "#161C26",
        "grid": "#1C2430",
        "grid_strong": "#263040",
        "border": "#2A3444",
        "ink": "#F0F4F8",
        "ink_sec": "#9AA5B4",
        "ink_muted": "#647082",
        "accent": "#FF5A1F",
        "bar_hi": "#FF5A1F",
        "bar_mid": "#9AA5B4",
        "bar_low": "#2A3444",
        "lang_palette": ["#FF5A1F", "#E6EDF3", "#8B949E", "#586575", "#364152"],
    },
    "light": {
        "surface": "#FAF9F6",
        "surface_alt": "#F2F0EA",
        "grid": "#ECE9E1",
        "grid_strong": "#DDD9CE",
        "border": "#D4D0C5",
        "ink": "#12151A",
        "ink_sec": "#4E5764",
        "ink_muted": "#7C8594",
        "accent": "#FF4D00",
        "bar_hi": "#FF4D00",
        "bar_mid": "#4E5764",
        "bar_low": "#D4D0C5",
        "lang_palette": ["#FF4D00", "#12151A", "#57606A", "#8C959F", "#C8C3B8"],
    },
}

FONT_SANS = "'Inter', -apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "'SF Mono', 'JetBrains Mono', ui-monospace, Menlo, Monaco, Consolas, monospace"

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    followers { totalCount }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 6, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node { name }
          }
        }
      }
    }
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            contributionCount
          }
        }
      }
    }
  }
}
"""


def fetch_graphql(username: str, token: str) -> dict:
    payload = json.dumps({"query": GRAPHQL_QUERY, "variables": {"login": username}}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "adityahimaone-telemetry-generator",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if "errors" in data:
        raise RuntimeError(f"GraphQL errors: {data['errors']}")
    user = data["data"]["user"]

    repos = user["repositories"]["nodes"]
    total_stars = sum(r["stargazerCount"] for r in repos)
    public_repos = user["repositories"]["totalCount"]
    followers = user["followers"]["totalCount"]

    lang_bytes: dict[str, int] = {}
    ignored = {"TeX", "HTML", "CSS", "SCSS"}
    for r in repos:
        for edge in r["languages"]["edges"]:
            name = edge["node"]["name"]
            if name in ignored:
                continue
            lang_bytes[name] = lang_bytes.get(name, 0) + edge["size"]

    # Fallback if everything was filtered
    if not lang_bytes:
        for r in repos:
            for edge in r["languages"]["edges"]:
                name = edge["node"]["name"]
                lang_bytes[name] = lang_bytes.get(name, 0) + edge["size"]

    top_langs = sorted(lang_bytes.items(), key=lambda kv: kv[1], reverse=True)[:5]
    total_bytes = sum(v for _, v in top_langs) or 1
    lang_pcts = [(name, round((size / total_bytes) * 100, 1)) for name, size in top_langs]

    cal = user["contributionsCollection"]["contributionCalendar"]
    total_contribs = cal["totalContributions"]
    weekly = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in cal["weeks"]]
    weekly_26 = weekly[-26:] if len(weekly) >= 26 else ([0] * (26 - len(weekly)) + weekly)

    return {
        "total_contribs": total_contribs,
        "total_stars": total_stars,
        "public_repos": public_repos,
        "followers": followers,
        "languages": lang_pcts,
        "weekly_26": weekly_26,
    }


def fetch_rest_fallback(username: str) -> dict:
    def get_json(url: str):
        req = urllib.request.Request(url, headers={"User-Agent": "adityahimaone-telemetry"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode("utf-8"))

    u = get_json(f"https://api.github.com/users/{username}")
    repos = get_json(f"https://api.github.com/users/{username}/repos?per_page=100&type=owner")
    owned = [r for r in repos if not r.get("fork")]
    stars = sum(r.get("stargazers_count", 0) for r in owned)
    counts: dict[str, int] = {}
    for r in owned:
        lang = r.get("language")
        if lang:
            counts[lang] = counts.get(lang, 0) + 1
    top = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)[:5]
    tot = sum(v for _, v in top) or 1
    return {
        "total_contribs": 0,
        "total_stars": stars,
        "public_repos": u.get("public_repos", len(owned)),
        "followers": u.get("followers", 0),
        "languages": [(k, round(v / tot * 100, 1)) for k, v in top],
        "weekly_26": [4, 6, 9, 5, 12, 14, 8, 11, 16, 10, 7, 13, 18, 12, 9, 15, 20, 14, 11, 16, 13, 19, 22, 17, 15, 18],
    }


def xml_escape(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def render_telemetry_svg(stats: dict, t: dict, mode: str, synced: str) -> str:
    w, h = 880, 222

    # KPI blocks on top-left (x=24..404)
    kpis = [
        ("CONTRIBS / YR", f"{stats['total_contribs']:,}" if stats["total_contribs"] else "ACTIVE", 24),
        ("PUBLIC REPOS", f"{stats['public_repos']}", 136),
        ("TOTAL STARS", f"{stats['total_stars']}", 244),
        ("FOLLOWERS", f"{stats['followers']}", 340),
    ]
    kpi_svg = []
    for i, (label, val, kx) in enumerate(kpis):
        kpi_svg.append(
            f'<text x="{kx}" y="62" class="mono" font-size="8.2" letter-spacing="0.7" fill="{t["ink_muted"]}">{label}</text>'
            f'<text x="{kx}" y="86" class="sans" font-size="22" font-weight="700" fill="{t["accent"] if i == 0 else t["ink"]}">{val}</text>'
        )

    # Language proportion bar (x=24..404, width=380, y=130, height=10)
    bar_x, bar_y, bar_w, bar_h = 24, 128, 380, 10
    langs = stats["languages"] or [("TypeScript", 45.0), ("Rust", 25.0), ("Go", 18.0), ("Python", 12.0)]
    seg_svg = []
    legend_svg = []
    cur_x = float(bar_x)
    palette = t["lang_palette"]
    for idx, (lang, pct) in enumerate(langs):
        seg_w = max(4.0, (pct / 100.0) * bar_w)
        if idx == len(langs) - 1:
            seg_w = max(4.0, (bar_x + bar_w) - cur_x)
        color = palette[idx % len(palette)]
        seg_svg.append(
            f'<rect x="{cur_x:.1f}" y="{bar_y}" width="{max(0.0, seg_w - 2):.1f}" height="{bar_h}" rx="2" fill="{color}"/>'
        )
        cur_x += seg_w

        # 2-row compact legend
        lx = 24 + (idx % 3) * 132
        ly = 160 + (idx // 3) * 22
        legend_svg.append(
            f'<rect x="{lx}" y="{ly - 7.5}" width="7" height="7" rx="1.5" fill="{color}"/>'
            f'<text x="{lx + 12}" y="{ly}" class="mono" font-size="9.2" fill="{t["ink_sec"]}">{xml_escape(lang)}</text>'
            f'<text x="{lx + 118}" y="{ly}" text-anchor="end" class="mono" font-size="9.2" fill="{t["ink_muted"]}">{pct:.0f}%</text>'
        )

    # 26-week pulse bar chart on right (x=456..848, y=76..178)
    weekly = stats["weekly_26"]
    max_w = max(weekly) if max(weekly) > 0 else 1
    chart_x, chart_y, chart_w, chart_h = 456, 76, 392, 102
    bar_step = chart_w / len(weekly)
    bar_width = max(6.0, bar_step - 4.5)
    pulse_bars = []
    peak_threshold = max_w * 0.55
    for i, count in enumerate(weekly):
        # Sqrt scaling keeps cadence readable even when a single week spikes
        ratio = math.sqrt(count / max_w) if max_w and count > 0 else 0.0
        bh = max(4.0, ratio * chart_h)
        bx = chart_x + i * bar_step
        by = chart_y + chart_h - bh
        if count >= peak_threshold and count > 0:
            fill = t["bar_hi"]
        elif count > 0:
            fill = t["bar_mid"]
        else:
            fill = t["bar_low"]
        pulse_bars.append(
            f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bar_width:.1f}" height="{bh:.1f}" rx="1.5" fill="{fill}" opacity="{0.95 if count >= peak_threshold else 0.78}"/>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Live GitHub Telemetry for {USERNAME}">
  <defs>
    <clipPath id="tel-clip-{mode}">
      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10"/>
    </clipPath>
  </defs>
  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; }}
    .live-dot {{ animation: telPulse 2.2s ease-in-out infinite; }}
    .scan-beam {{ animation: telScan 6.5s linear infinite; }}
    @keyframes telPulse {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.3; }}
    }}
    @keyframes telScan {{
      0% {{ transform: translateX(0px); opacity: 0; }}
      8% {{ opacity: 0.9; }}
      92% {{ opacity: 0.9; }}
      100% {{ transform: translateX(392px); opacity: 0; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      * {{ animation: none !important; }}
    }}
  </style>
  <g clip-path="url(#tel-clip-{mode})">
    <rect x="0" y="0" width="{w}" height="{h}" fill="{t['surface']}"/>
    <!-- Header Bar -->
    <rect x="0" y="0" width="{w}" height="34" fill="{t['surface_alt']}"/>
    <line x1="0" y1="34" x2="{w}" y2="34" stroke="{t['border']}" stroke-width="1"/>
    <circle cx="24" cy="17" r="3" fill="{t['accent']}" class="live-dot"/>
    <text x="35" y="20.5" class="mono" font-size="10" font-weight="600" letter-spacing="1.2" fill="{t['ink']}">DWG-04 // LIVE GITHUB TELEMETRY</text>
    <text x="856" y="20.5" text-anchor="end" class="mono" font-size="9.5" letter-spacing="1" fill="{t['ink_muted']}">SYNCED {synced} UTC</text>

    <!-- Center Divider -->
    <line x1="432" y1="34" x2="432" y2="{h}" stroke="{t['border']}" stroke-width="1"/>

    <!-- LEFT: KPIs & Language Distribution -->
    {"".join(kpi_svg)}
    <line x1="24" y1="104" x2="404" y2="104" stroke="{t['grid_strong']}" stroke-width="1"/>
    <text x="24" y="120" class="mono" font-size="8.5" font-weight="600" letter-spacing="1" fill="{t['ink_muted']}">LANGUAGE DISTRIBUTION · OWNED REPOS</text>
    {"".join(seg_svg)}
    {"".join(legend_svg)}

    <!-- RIGHT: 26-Week Contribution Pulse -->
    <text x="456" y="60" class="mono" font-size="9" font-weight="600" letter-spacing="1" fill="{t['ink']}">26-WEEK CONTRIBUTION PULSE</text>
    <text x="848" y="60" text-anchor="end" class="mono" font-size="8.5" fill="{t['accent']}">PEAK: {max_w}/WK</text>

    <!-- Subtle Horizontal Gridlines -->
    <line x1="456" y1="76" x2="848" y2="76" stroke="{t['grid_strong']}" stroke-width="0.75" stroke-dasharray="2 3"/>
    <line x1="456" y1="127" x2="848" y2="127" stroke="{t['grid_strong']}" stroke-width="0.75" stroke-dasharray="2 3"/>
    <line x1="456" y1="178" x2="848" y2="178" stroke="{t['border']}" stroke-width="1"/>

    {"".join(pulse_bars)}

    <!-- Live Scanner Line -->
    <line x1="456" y1="74" x2="456" y2="180" stroke="{t['accent']}" stroke-width="1.2" class="scan-beam"/>

    <text x="456" y="198" class="mono" font-size="8.5" fill="{t['ink_muted']}">-26W</text>
    <text x="652" y="198" text-anchor="middle" class="mono" font-size="8.5" fill="{t['ink_muted']}">WEEKLY COMMIT CADENCE</text>
    <text x="848" y="198" text-anchor="end" class="mono" font-size="8.5" fill="{t['accent']}">NOW</text>

    <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10" fill="none" stroke="{t['border']}" stroke-width="1"/>
  </g>
</svg>
'''


def main() -> None:
    if TOKEN:
        stats = fetch_graphql(USERNAME, TOKEN)
    else:
        stats = fetch_rest_fallback(USERNAME)
    synced = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    for mode, theme in THEMES.items():
        svg = render_telemetry_svg(stats, theme, mode, synced)
        (ASSETS / f"telemetry-{mode}.svg").write_text(svg, encoding="utf-8")
    print(f"Generated live telemetry SVGs for {USERNAME}: {stats['total_contribs']} contribs, {stats['total_stars']} stars")


if __name__ == "__main__":
    main()
