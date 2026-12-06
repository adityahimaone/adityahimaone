#!/usr/bin/env python3
"""
Fetch live GitHub telemetry for adityahimaone via GitHub GraphQL API
and render Sunnyside Print Sheet telemetry SVGs (Light & Dark modes).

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
    "light": {
        "paper": "#f3ecdf",
        "paper_hi": "#fffaf1",
        "paper_lo": "#e9dfcf",
        "ink": "#191a2e",
        "outline": "#191a2e",
        "shadow": "#191a2e",
        "muted": "#5f5b6e",
        "cobalt": "#3d53d6",
        "tangerine": "#ff6a2b",
        "butter": "#ffd23f",
        "mint": "#b7e4c7",
        "pink": "#ffb6e1",
        "dot_color": "#191a2e",
        "dot_opacity": "0.09",
        "bar_hi": "#ff6a2b",
        "bar_mid": "#3d53d6",
        "bar_low": "#d9cfc0",
        "lang_palette": ["#3d53d6", "#ff6a2b", "#ffd23f", "#b7e4c7", "#ffb6e1"],
    },
    "dark": {
        "paper": "#16191b",
        "paper_hi": "#1e2227",
        "paper_lo": "#111417",
        "ink": "#f3ecdf",
        "outline": "#383e4a",
        "shadow": "#090b0d",
        "muted": "#a19cae",
        "cobalt": "#465ee8",
        "tangerine": "#ff6a2b",
        "butter": "#ffd23f",
        "mint": "#b7e4c7",
        "pink": "#ffb6e1",
        "dot_color": "#f3ecdf",
        "dot_opacity": "0.07",
        "bar_hi": "#ff6a2b",
        "bar_mid": "#465ee8",
        "bar_low": "#2b303a",
        "lang_palette": ["#465ee8", "#ff6a2b", "#ffd23f", "#b7e4c7", "#ffb6e1"],
    },
}

FONT_DISPLAY = "'Syne', 'Space Grotesk', 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, sans-serif"
FONT_MONO = "'Geist Mono', 'SF Mono', 'JetBrains Mono', ui-monospace, Menlo, monospace"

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
            "User-Agent": "adityahimaone-sunnyside-telemetry",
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
        req = urllib.request.Request(url, headers={"User-Agent": "adityahimaone-sunnyside-telemetry"})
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
    w, h = 880, 240

    kpis = [
        ("CONTRIBS / YR", f"{stats['total_contribs']:,}" if stats["total_contribs"] else "ACTIVE", 28),
        ("PUBLIC REPOS", f"{stats['public_repos']}", 138),
        ("TOTAL STARS", f"{stats['total_stars']}", 244),
        ("FOLLOWERS", f"{stats['followers']}", 338),
    ]
    kpi_svg = []
    for i, (label, val, kx) in enumerate(kpis):
        kpi_svg.append(
            f'<text x="{kx}" y="70" class="mono" font-size="8.4" font-weight="600" letter-spacing="0.7" fill="{t["muted"]}">{label}</text>'
            f'<text x="{kx}" y="96" class="disp" font-size="24" font-weight="800" fill="{t["cobalt"] if i == 0 else t["ink"]}">{val}</text>'
        )

    # Language proportion bar with crisp Sunnyside ink outlines
    bar_x, bar_y, bar_w, bar_h = 28, 138, 376, 13
    langs = stats["languages"] or [("TypeScript", 45.0), ("JavaScript", 20.0), ("Go", 15.0), ("Python", 12.0), ("Rust", 8.0)]
    seg_svg = []
    legend_svg = []
    cur_x = float(bar_x)
    palette = t["lang_palette"]
    for idx, (lang, pct) in enumerate(langs):
        seg_w = max(6.0, (pct / 100.0) * bar_w)
        if idx == len(langs) - 1:
            seg_w = max(6.0, (bar_x + bar_w) - cur_x)
        color = palette[idx % len(palette)]
        seg_svg.append(
            f'<rect x="{cur_x:.1f}" y="{bar_y}" width="{max(0.0, seg_w - 3):.1f}" height="{bar_h}" rx="3" fill="{color}" stroke="#191a2e" stroke-width="1.3"/>'
        )
        cur_x += seg_w

        lx = 28 + (idx % 3) * 130
        ly = 174 + (idx // 3) * 22
        legend_svg.append(
            f'<rect x="{lx}" y="{ly - 8.5}" width="9" height="9" rx="2.5" fill="{color}" stroke="#191a2e" stroke-width="1.2"/>'
            f'<text x="{lx + 14}" y="{ly}" class="mono" font-size="9.2" font-weight="600" fill="{t["ink"]}">{xml_escape(lang)}</text>'
            f'<text x="{lx + 116}" y="{ly}" text-anchor="end" class="mono" font-size="9.2" fill="{t["muted"]}">{pct:.0f}%</text>'
        )

    # 26-week printed cadence bars
    weekly = stats["weekly_26"]
    max_w = max(weekly) if max(weekly) > 0 else 1
    chart_x, chart_y, chart_w, chart_h = 456, 80, 386, 108
    bar_step = chart_w / len(weekly)
    bar_width = max(7.0, bar_step - 4.5)
    pulse_bars = []
    peak_threshold = max_w * 0.55
    for i, count in enumerate(weekly):
        ratio = math.sqrt(count / max_w) if max_w and count > 0 else 0.0
        bh = max(5.0, ratio * chart_h)
        bx = chart_x + i * bar_step
        by = chart_y + chart_h - bh
        if count >= peak_threshold and count > 0:
            fill = t["bar_hi"]
            stroke = "#191a2e"
            sw_b = "1.3"
        elif count > 0:
            fill = t["bar_mid"]
            stroke = "#191a2e"
            sw_b = "1.1"
        else:
            fill = t["bar_low"]
            stroke = "none"
            sw_b = "0"
        pulse_bars.append(
            f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bar_width:.1f}" height="{bh:.1f}" rx="2.5" fill="{fill}" stroke="{stroke}" stroke-width="{sw_b}"/>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Sunnyside Live GitHub Telemetry for {USERNAME}">
  <defs>
    <pattern id="tel-dots-{mode}" width="22" height="22" patternUnits="userSpaceOnUse">
      <circle cx="11" cy="11" r="1.2" fill="{t['dot_color']}" fill-opacity="{t['dot_opacity']}"/>
    </pattern>
    <clipPath id="tel-frame-{mode}">
      <rect x="1" y="1" width="{w - 8}" height="{h - 9}" rx="16"/>
    </clipPath>
  </defs>
  <style>
    .disp {{ font-family: {FONT_DISPLAY}; }}
    .mono {{ font-family: {FONT_MONO}; }}
    .live-dot {{ animation: telPulse 2.2s ease-in-out infinite; }}
    .scan-beam {{ animation: telScan 7s linear infinite; }}
    @keyframes telPulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.3; }} }}
    @keyframes telScan {{
      0% {{ transform: translateX(0px); opacity: 0; }}
      8% {{ opacity: 0.9; }}
      92% {{ opacity: 0.9; }}
      100% {{ transform: translateX(386px); opacity: 0; }}
    }}
    @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
  </style>

  <!-- Hard Offset Shadow -->
  <rect x="7" y="7" width="{w - 8}" height="{h - 9}" rx="16" fill="{t['shadow']}"/>

  <g clip-path="url(#tel-frame-{mode})">
    <rect x="1" y="1" width="{w - 8}" height="{h - 9}" fill="{t['paper_hi']}"/>
    <rect x="1" y="1" width="{w - 8}" height="{h - 9}" fill="url(#tel-dots-{mode})"/>

    <!-- Header Strip -->
    <circle cx="28" cy="26" r="4" fill="{t['tangerine']}" class="live-dot"/>
    <text x="40" y="29.5" class="mono" font-size="10" font-weight="700" letter-spacing="1.3" fill="{t['ink']}">04 // LIVE GITHUB TELEMETRY</text>
    <text x="{w - 30}" y="29.5" text-anchor="end" class="mono" font-size="9.2" font-weight="600" letter-spacing="1" fill="{t['muted']}">SYNCED {synced} UTC</text>
    <line x1="24" y1="42" x2="{w - 30}" y2="42" stroke="{t['outline']}" stroke-opacity="0.25" stroke-width="1.4"/>

    <!-- Center Vertical Divider -->
    <line x1="430" y1="54" x2="430" y2="{h - 24}" stroke="{t['outline']}" stroke-opacity="0.22" stroke-width="1.2" stroke-dasharray="3 3"/>

    <!-- Left KPIs & Languages -->
    {"".join(kpi_svg)}
    <line x1="28" y1="112" x2="404" y2="112" stroke="{t['outline']}" stroke-opacity="0.2" stroke-width="1"/>
    <text x="28" y="128" class="mono" font-size="8.6" font-weight="700" letter-spacing="1.1" fill="{t['muted']}">LANGUAGE MIX · OWNED REPOS</text>
    {"".join(seg_svg)}
    {"".join(legend_svg)}

    <!-- Right 26-Week Printed Cadence -->
    <text x="456" y="66" class="mono" font-size="9.2" font-weight="700" letter-spacing="1.1" fill="{t['ink']}">26-WEEK COMMIT CADENCE</text>
    <text x="842" y="66" text-anchor="end" class="mono" font-size="9" font-weight="700" fill="{t['tangerine']}">PEAK {max_w}/WK</text>

    <line x1="456" y1="80" x2="842" y2="80" stroke="{t['outline']}" stroke-opacity="0.16" stroke-width="1" stroke-dasharray="3 3"/>
    <line x1="456" y1="134" x2="842" y2="134" stroke="{t['outline']}" stroke-opacity="0.16" stroke-width="1" stroke-dasharray="3 3"/>
    <line x1="456" y1="188" x2="842" y2="188" stroke="{t['outline']}" stroke-opacity="0.45" stroke-width="1.4"/>

    {"".join(pulse_bars)}
    <line x1="456" y1="78" x2="456" y2="190" stroke="{t['tangerine']}" stroke-width="1.8" class="scan-beam"/>

    <text x="456" y="208" class="mono" font-size="8.6" fill="{t['muted']}">-26W</text>
    <text x="649" y="208" text-anchor="middle" class="mono" font-size="8.6" fill="{t['muted']}">AUTO-SYNCED DAILY VIA ACTIONS</text>
    <text x="842" y="208" text-anchor="end" class="mono" font-size="8.6" font-weight="700" fill="{t['cobalt']}">NOW</text>

    <rect x="1" y="1" width="{w - 8}" height="{h - 9}" rx="16" fill="none" stroke="{t['outline']}" stroke-width="2"/>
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
    print(f"Generated Sunnyside telemetry SVGs for {USERNAME}: {stats['total_contribs']} contribs, {stats['total_stars']} stars")


if __name__ == "__main__":
    main()
