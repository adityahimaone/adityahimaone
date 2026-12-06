#!/usr/bin/env python3
"""
Generate Sunnyside × adityahimaone.space animated SVG plates (Dark & Light modes)
for github.com/adityahimaone.

Faithful to Sunnyside design.md, sunnyside-print, and sunnyside-thumbnail:
- Warm paper (#f3ecdf / #fffaf1) & dark studio paper (#16191b / #1e2227)
- Hard directional ink offset shadows, 2px outlines, dot screens, masking tape
- Authentic die-cut Sun mark & single-stroke marker wordmark from adityahimaone/sunnyside
- Generated Sleeves (flat ground, dot screen, arc ring, 3-char shout, single animated ornament)
- Zero external dependencies (Python 3 stdlib only), full prefers-reduced-motion support.
"""

from pathlib import Path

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
        "cobalt_ink": "#2c3cae",
        "cobalt_wash": "#e8ebff",
        "tangerine": "#ff6a2b",
        "butter": "#ffd23f",
        "pink": "#ffb6e1",
        "mint": "#b7e4c7",
        "sky": "#a9c8ff",
        "dot_color": "#191a2e",
        "dot_opacity": "0.10",
        "on_cobalt": "#fffaf1",
        "on_sticker": "#191a2e",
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
        "cobalt_ink": "#3146c4",
        "cobalt_wash": "#22294a",
        "tangerine": "#ff6a2b",
        "butter": "#ffd23f",
        "pink": "#ffb6e1",
        "mint": "#b7e4c7",
        "sky": "#a9c8ff",
        "dot_color": "#f3ecdf",
        "dot_opacity": "0.08",
        "on_cobalt": "#fffaf1",
        "on_sticker": "#191a2e",
    },
}

FONT_DISPLAY = "'Syne', 'Space Grotesk', 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, sans-serif"
FONT_SANS = "'Geist', 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, sans-serif"
FONT_MONO = "'Geist Mono', 'SF Mono', 'JetBrains Mono', ui-monospace, Menlo, monospace"

# Authentic Sunnyside single-stroke marker wordmark path from adityahimaone/sunnyside/public/brand/sunnyside-wordmark.svg
SUNNYSIDE_WORDMARK_PATH = (
    "M0 -1C1.95 -2 3.66 -7 5.37 -10.2C6.83 -8 9.03 -6 9.03 -3.6C9.03 -1.2 6.83 0 4.39 0"
    "C2.44 0 1.22 -0.6 0.73 -1.6C1.22 -0.6 2.44 0 4.39 0C6.83 0 8.3 -0.8 10.25 -1L11.25 -1"
    "C12.71 -1.6 13.2 -6 13.44 -9.6L13.44 -3.6C13.44 -1 14.91 0 16.86 0C18.81 0 20.28 -1.4 20.52 -4"
    "L20.52 -9.8L20.52 -3C20.52 -0.8 21.74 -1 23.45 -1L24.45 -1C25.91 -1.6 26.4 -6 26.64 -9.6"
    "L26.64 -1L26.64 -5.6C27.38 -8.6 28.6 -10 30.3 -10C32.26 -10 33.23 -9 33.23 -7L33.23 -3"
    "C33.23 -0.8 34.45 -1 36.16 -1L37.16 -1C38.62 -1.6 39.11 -6 39.36 -9.6L39.36 -1L39.36 -5.6"
    "C40.09 -8.6 41.31 -10 43.02 -10C44.97 -10 45.94 -9 45.94 -7L45.94 -3C45.94 -0.8 47.16 -1 48.87 -1"
    "L49.87 -1C51.34 -1.6 51.82 -6 52.07 -9.6L52.07 -3.6C52.07 -1 53.53 0 55.48 0C57.44 0 58.9 -1.4 59.14 -4"
    "L59.14 -9.8L59.14 4.4C59.14 9 56.7 9.6 55 9.6C52.31 9.6 51.58 7.6 53.29 6C55.48 4 58.9 1.6 61.58 -1"
    "L62.58 -1C64.54 -2 66.24 -7 67.95 -10.2C69.42 -8 71.61 -6 71.61 -3.6C71.61 -1.2 69.42 0 66.98 0"
    "C65.02 0 63.8 -0.6 63.32 -1.6C63.8 -0.6 65.02 0 66.98 0C69.42 0 70.88 -0.8 72.83 -1L73.83 -1"
    "C75.3 -1.4 76.27 -6 76.52 -10L76.52 -3C76.52 -0.8 77.98 -1 79.93 -1L80.93 -1"
    "C82.64 -1.4 82.64 -9.6 86.18 -10C83.98 -10 82.15 -7.8 82.15 -5C82.15 -2.2 83.98 0 86.18 0"
    "C88.37 0 90.2 -2.2 90.2 -5L90.45 -19L90.45 -3C90.45 -0.8 91.67 -1 93.38 -1L94.38 -1"
    "C98.52 -2.4 104.14 -4.4 104.14 -7.6C104.14 -9.4 102.43 -10.4 100.23 -10.4C97.06 -10.4 95.35 -7.8 95.35 -5"
    "C95.35 -1.8 97.55 0 100.48 0C102.67 0 104.14 -1 105.84 -1"
)


def sun_mark_svg(clip_id: str, scale: float = 0.72) -> str:
    """Authentic die-cut Sunnyside sun sticker with slowly rotating rays & gentle blinking eyes."""
    return f'''<g transform="scale({scale})">
      <defs>
        <clipPath id="{clip_id}">
          <path d="M19 3H45A16 16 0 0 1 61 19V45A16 16 0 0 1 45 61H19A16 16 0 0 1 3 45V19A16 16 0 0 1 19 3Z"/>
        </clipPath>
      </defs>
      <path d="M19 3H45A16 16 0 0 1 61 19V45A16 16 0 0 1 45 61H19A16 16 0 0 1 3 45V19A16 16 0 0 1 19 3Z" transform="translate(3 3.5)" fill="#191a2e"/>
      <path d="M19 3H45A16 16 0 0 1 61 19V45A16 16 0 0 1 45 61H19A16 16 0 0 1 3 45V19A16 16 0 0 1 19 3Z" fill="#3d53d6" stroke="#191a2e" stroke-width="2.6"/>
      <g clip-path="url(#{clip_id})">
        <g class="sun-rays" stroke="#191a2e" stroke-width="2.6" stroke-linecap="round">
          <line x1="31.0" y1="10.1" x2="31.0" y2="-4.0"/>
          <line x1="40.7" y1="12.7" x2="48.0" y2="0.1"/>
          <line x1="47.8" y1="19.8" x2="60.4" y2="12.5"/>
          <line x1="50.4" y1="29.5" x2="65.0" y2="29.5"/>
          <line x1="47.8" y1="39.2" x2="60.4" y2="46.5"/>
          <line x1="40.7" y1="46.3" x2="48.0" y2="58.9"/>
          <line x1="31.0" y1="48.9" x2="31.0" y2="63.5"/>
          <line x1="21.3" y1="46.3" x2="14.0" y2="58.9"/>
          <line x1="14.2" y1="39.2" x2="1.6" y2="46.5"/>
          <line x1="11.6" y1="29.5" x2="-3.0" y2="29.5"/>
          <line x1="14.2" y1="19.8" x2="1.6" y2="12.5"/>
          <line x1="21.3" y1="12.7" x2="14.0" y2="0.1"/>
        </g>
      </g>
      <circle cx="31" cy="29.5" r="16.5" fill="#ffd23f" stroke="#191a2e" stroke-width="2.6"/>
      <g fill="#191a2e" class="sun-eyes">
        <rect x="24.2" y="24.5" width="2.6" height="6.4" rx="1.3"/>
        <rect x="35.2" y="24.5" width="2.6" height="6.4" rx="1.3"/>
      </g>
      <path d="M23.5 32.5Q31 39.3 38.5 32.5" fill="none" stroke="#191a2e" stroke-width="2.7" stroke-linecap="round"/>
      <ellipse cx="20.2" cy="31.7" rx="3.2" ry="2.1" fill="#ff6a2b" opacity=".55"/>
      <ellipse cx="41.8" cy="31.7" rx="3.2" ry="2.1" fill="#ff6a2b" opacity=".55"/>
    </g>'''


def build_hero(t: dict, mode: str) -> str:
    w, h = 880, 404
    # Spring curve inside right Cobalt card (x=594..826, y=144..266)
    spring_d = "M 598 258 C 632 146, 666 132, 706 168 C 736 194, 766 154, 796 162 L 826 160"
    ease_d = "M 598 258 C 646 156, 682 156, 826 156"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Sunnyside Studio — Aditya Himawan, Frontend &amp; Design Engineer">
  <defs>
    <pattern id="paper-dots-{mode}" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="12" cy="12" r="1.3" fill="{t['dot_color']}" fill-opacity="{t['dot_opacity']}"/>
    </pattern>
    <pattern id="cobalt-dots-{mode}" width="18" height="18" patternUnits="userSpaceOnUse">
      <circle cx="9" cy="9" r="1.2" fill="#fffaf1" fill-opacity="0.16"/>
    </pattern>
    <clipPath id="hero-frame-{mode}">
      <rect x="1" y="1" width="{w - 8}" height="{h - 8}" rx="16"/>
    </clipPath>
  </defs>

  <style>
    .disp {{ font-family: {FONT_DISPLAY}; }}
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; }}
    .sun-rays {{
      transform-origin: 31px 29.5px;
      animation: spinRays 28s linear infinite;
    }}
    .sun-eyes {{
      transform-origin: 31px 27.7px;
      animation: blinkEyes 5.2s ease-in-out infinite;
    }}
    .spring-draw {{
      stroke-dasharray: 320;
      stroke-dashoffset: 320;
      animation: drawSpring 4.6s cubic-bezier(0.22, 1, 0.36, 1) infinite;
    }}
    .pill-glide {{
      animation: glideButter 4.6s cubic-bezier(0.22, 1, 0.36, 1) infinite;
    }}
    .live-dot {{
      animation: pulseLive 2.4s ease-in-out infinite;
    }}
    @keyframes spinRays {{
      from {{ transform: rotate(0deg); }}
      to {{ transform: rotate(360deg); }}
    }}
    @keyframes blinkEyes {{
      0%, 44%, 50%, 100% {{ transform: scaleY(1); }}
      47% {{ transform: scaleY(0.12); }}
    }}
    @keyframes drawSpring {{
      0% {{ stroke-dashoffset: 320; opacity: 0.4; }}
      22% {{ stroke-dashoffset: 0; opacity: 1; }}
      82% {{ stroke-dashoffset: 0; opacity: 1; }}
      100% {{ stroke-dashoffset: -320; opacity: 0.3; }}
    }}
    @keyframes glideButter {{
      0%, 8% {{ transform: translateX(0px); }}
      58%, 76% {{ transform: translateX(148px); }}
      100% {{ transform: translateX(0px); }}
    }}
    @keyframes pulseLive {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.35; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      * {{ animation: none !important; }}
      .spring-draw {{ stroke-dashoffset: 0; opacity: 1; }}
    }}
  </style>

  <!-- Hard Directional Offset Shadow of Desk Frame -->
  <rect x="7" y="7" width="{w - 8}" height="{h - 8}" rx="16" fill="{t['shadow']}"/>

  <g clip-path="url(#hero-frame-{mode})">
    <!-- Warm Paper Desk Ground + Dot Screen -->
    <rect x="1" y="1" width="{w - 8}" height="{h - 8}" fill="{t['paper']}"/>
    <rect x="1" y="1" width="{w - 8}" height="{h - 8}" fill="url(#paper-dots-{mode})"/>

    <!-- Top Brand Header Strip -->
    <g transform="translate(26, 20)">
      {sun_mark_svg(f"hero-sun-{mode}", scale=0.68)}
      <!-- Authentic Marker Wordmark -->
      <g transform="translate(56, 30) scale(1.05) skewX(-9)" fill="none" stroke="{t['ink']}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round">
        <path d="{SUNNYSIDE_WORDMARK_PATH}"/>
        <path d="M76.76 -15.2L76.88 -15.3"/>
      </g>
      <text x="180" y="29" class="mono" font-size="9.5" font-weight="600" letter-spacing="1.4" fill="{t['muted']}">BY ADITYA HIMAWAN</text>
    </g>

    <!-- Top Right Studio Metadata Pill -->
    <g transform="translate(606, 28)">
      <rect x="3" y="3" width="236" height="28" rx="14" fill="{t['shadow']}"/>
      <rect x="0" y="0" width="236" height="28" rx="14" fill="{t['paper_hi']}" stroke="{t['outline']}" stroke-width="1.8"/>
      <circle cx="16" cy="14" r="4" fill="{t['tangerine']}" class="live-dot"/>
      <text x="28" y="17.5" class="mono" font-size="9.5" font-weight="600" letter-spacing="1" fill="{t['ink']}">SIDE A · JAKARTA, ID · REV.26</text>
    </g>

    <!-- LEFT RAISED PAPER-HI SHEET (with hard offset shadow & butter masking tape) -->
    <g transform="translate(28, 92)">
      <rect x="6" y="7" width="514" height="274" rx="14" fill="{t['shadow']}"/>
      <rect x="0" y="0" width="514" height="274" rx="14" fill="{t['paper_hi']}" stroke="{t['outline']}" stroke-width="2"/>

      <!-- Butter Masking Tape pinned at top-left -->
      <g transform="translate(28, -11) rotate(-3)">
        <rect x="0" y="0" width="76" height="20" rx="2" fill="{t['butter']}" stroke="#191a2e" stroke-width="1.6"/>
        <line x1="12" y1="6" x2="64" y2="6" stroke="#191a2e" stroke-width="0.8" stroke-opacity="0.22"/>
      </g>

      <text x="28" y="38" class="mono" font-size="10" font-weight="600" letter-spacing="1.6" fill="{t['muted']}">01 // PAPER IS THE ROOM</text>

      <!-- Display Name -->
      <text x="26" y="92" class="disp" font-size="44" font-weight="800" letter-spacing="-1.6" fill="{t['ink']}">Aditya Himawan<tspan fill="{t['cobalt']}">.</tspan></text>

      <!-- Loud Cobalt Role Pill (Paper-Hi on Cobalt = 5.93:1 AA+) -->
      <g transform="translate(28, 110)">
        <rect x="3" y="3.5" width="286" height="30" rx="8" fill="{t['shadow']}"/>
        <rect x="0" y="0" width="286" height="30" rx="8" fill="{t['cobalt']}" stroke="#191a2e" stroke-width="1.8"/>
        <text x="14" y="19" class="mono" font-size="10.5" font-weight="700" letter-spacing="1.2" fill="{t['on_cobalt']}">FRONTEND &amp; DESIGN ENGINEER</text>
      </g>

      <!-- Human Sunnyside Positioning Copy -->
      <text x="28" y="174" class="sans" font-size="14.5" font-weight="500" fill="{t['ink']}">Building product interfaces in React, Next.js &amp; TypeScript.</text>
      <text x="28" y="196" class="sans" font-size="14" fill="{t['muted']}">Crafting tactile systems, honest motion &amp; thoughtful details.</text>

      <!-- Bottom Sticker & Spec Row -->
      <line x1="28" y1="220" x2="486" y2="220" stroke="{t['outline']}" stroke-width="1" stroke-opacity="0.28" stroke-dasharray="3 3"/>
      <g transform="translate(28, 234)">
        <rect x="0" y="0" width="142" height="24" rx="12" fill="{t['mint']}" stroke="#191a2e" stroke-width="1.5"/>
        <text x="71" y="15.5" text-anchor="middle" class="mono" font-size="9" font-weight="700" letter-spacing="0.9" fill="#191a2e">FAST8 PEOPLE HUB</text>
        <text x="156" y="15.5" class="mono" font-size="9.5" letter-spacing="1" fill="{t['muted']}">A SYSTEM WITH A FACE · 60FPS</text>
      </g>
    </g>

    <!-- RIGHT PINNED SPRING-STUDY PRINT CARD (deliberate -1.2deg editorial tilt) -->
    <g transform="translate(568, 92) rotate(-1.2 140 136)">
      <rect x="6" y="7" width="276" height="272" rx="14" fill="{t['shadow']}"/>
      <rect x="0" y="0" width="276" height="272" rx="14" fill="{t['paper_hi']}" stroke="{t['outline']}" stroke-width="2"/>

      <!-- Pink Masking Tape pinned at top-center -->
      <g transform="translate(104, -10) rotate(2.5)">
        <rect x="0" y="0" width="68" height="19" rx="2" fill="{t['pink']}" stroke="#191a2e" stroke-width="1.6"/>
      </g>

      <text x="18" y="28" class="mono" font-size="9.2" font-weight="700" letter-spacing="1.2" fill="{t['ink']}">SPRING STUDY · 01</text>
      <text x="258" y="28" text-anchor="end" class="mono" font-size="9" font-weight="600" fill="{t['cobalt']}">k=260 · c=24</text>

      <!-- Loud Cobalt Plotter Field -->
      <rect x="16" y="40" width="244" height="162" rx="10" fill="{t['cobalt']}" stroke="#191a2e" stroke-width="1.8"/>
      <rect x="16" y="40" width="244" height="162" rx="10" fill="url(#cobalt-dots-{mode})"/>

      <!-- Subtle Guide Lines inside Cobalt Field -->
      <line x1="28" y1="72" x2="248" y2="72" stroke="#fffaf1" stroke-opacity="0.22" stroke-width="1" stroke-dasharray="3 3"/>
      <line x1="28" y1="186" x2="248" y2="186" stroke="#fffaf1" stroke-opacity="0.35" stroke-width="1"/>
      <line x1="28" y1="54" x2="28" y2="186" stroke="#fffaf1" stroke-opacity="0.35" stroke-width="1"/>

      <!-- Linear Ghost Reference -->
      <line x1="28" y1="186" x2="248" y2="72" stroke="#fffaf1" stroke-opacity="0.18" stroke-width="1" stroke-dasharray="4 4"/>

      <!-- Ease-out Ghost + Animated Spring Curve -->
      <path d="M 28 186 C 72 72, 108 72, 248 72" fill="none" stroke="#fffaf1" stroke-opacity="0.28" stroke-width="1.5" stroke-dasharray="3 3"/>
      <path d="M 28 186 C 62 60, 92 48, 128 84 C 156 110, 184 64, 214 74 L 248 72" fill="none" stroke="#fffaf1" stroke-opacity="0.25" stroke-width="2.2"/>
      <path id="ss-spring-{mode}" d="M 28 186 C 62 60, 92 48, 128 84 C 156 110, 184 64, 214 74 L 248 72" fill="none" stroke="#fffaf1" stroke-width="2.8" stroke-linecap="round" class="spring-draw"/>

      <!-- Tangerine Control Handle & Butter Traveling Puck -->
      <line x1="28" y1="186" x2="62" y2="60" stroke="#ff6a2b" stroke-width="1.5"/>
      <circle cx="62" cy="60" r="4" fill="#ff6a2b" stroke="#191a2e" stroke-width="1.5"/>

      <circle r="5.5" fill="#ffd23f" stroke="#191a2e" stroke-width="1.8">
        <animateMotion dur="4.6s" repeatCount="indefinite" keyPoints="0;1;1;0" keyTimes="0;0.58;0.78;1" calcMode="spline" keySplines="0.22 1 0.36 1; 0 0 1 1; 0.4 0 0.2 1">
          <mpath href="#ss-spring-{mode}"/>
        </animateMotion>
      </circle>

      <text x="28" y="196" class="mono" font-size="8" fill="#fffaf1" opacity="0.78">t=0.0</text>
      <text x="248" y="196" text-anchor="end" class="mono" font-size="8" fill="#fffaf1" opacity="0.78">SETTLE · 320MS</text>

      <!-- Synchronized Tactile Butter Motion Rail -->
      <rect x="16" y="214" width="244" height="42" rx="8" fill="{t['paper_lo']}" stroke="{t['outline']}" stroke-width="1.5"/>
      <text x="26" y="229" class="mono" font-size="8" font-weight="600" letter-spacing="0.8" fill="{t['muted']}">HONEST MOTION · TRANSFORM-ONLY</text>
      <line x1="26" y1="244" x2="248" y2="244" stroke="{t['outline']}" stroke-opacity="0.3" stroke-width="2.5" stroke-linecap="round"/>
      <g class="pill-glide">
        <rect x="26" y="237" width="74" height="14" rx="7" fill="{t['butter']}" stroke="#191a2e" stroke-width="1.6"/>
        <circle cx="91" cy="244" r="2.2" fill="#191a2e"/>
      </g>
    </g>

    <!-- Outer Ink Frame -->
    <rect x="1" y="1" width="{w - 8}" height="{h - 8}" rx="16" fill="none" stroke="{t['outline']}" stroke-width="2"/>
  </g>
</svg>
'''


def build_stickers(t: dict, mode: str) -> str:
    """Plate 02: Sunnyside 'Peel Here' Craft & Stack Sticker Sheet."""
    w, h = 880, 240
    stickers = [
        # (x, y, rot, bg, fg, badge, title, sub, delay)
        (26, 58, -1.8, t["cobalt"], "#fffaf1", "01", "Motion Physics", "GSAP · Springs · 60fps", "0s"),
        (306, 56, 1.4, t["butter"], "#191a2e", "02", "Optical Craft", "Concentric radii · 8px grid", "0.5s"),
        (586, 58, -1.2, t["mint"], "#191a2e", "03", "Design Systems", "Tokens · Figma · WCAG AA", "1.0s"),
        (26, 144, 1.3, t["pink"], "#191a2e", "04", "Interface", "React · Next.js · TypeScript", "1.5s"),
        (306, 146, -1.5, t["sky"], "#191a2e", "05", "Systems", "Rust · Go · Vite · SQLite", "2.0s"),
        (586, 144, 1.1, t["paper_hi"], t["ink"], "06", "Printed Edges", "Tactile UI · Zero AI slop", "2.5s"),
    ]
    cards_svg = []
    for x, y, rot, bg, fg, num, title, sub, delay in stickers:
        is_dark_paper_card = (num == "06" and mode == "dark")
        stroke_c = t["outline"] if is_dark_paper_card else "#191a2e"
        shadow_c = t["shadow"] if is_dark_paper_card else "#191a2e"
        sub_opacity = "0.86" if bg == t["cobalt"] else "0.78"
        cards_svg.append(f'''
    <g transform="translate({x}, {y}) rotate({rot} 128 32)">
      <g class="sticker-bob" style="animation-delay: {delay};">
        <rect x="4" y="5" width="256" height="64" rx="12" fill="{shadow_c}"/>
        <rect x="0" y="0" width="256" height="64" rx="12" fill="{bg}" stroke="{stroke_c}" stroke-width="2"/>
        <!-- Corner Die-Cut Peel Mark -->
        <circle cx="24" cy="24" r="10" fill="none" stroke="{fg}" stroke-opacity="0.35" stroke-width="1.4"/>
        <text x="24" y="27.5" text-anchor="middle" class="mono" font-size="9" font-weight="700" fill="{fg}">{num}</text>
        <text x="44" y="28" class="disp" font-size="16" font-weight="800" letter-spacing="-0.4" fill="{fg}">{title}</text>
        <text x="44" y="48" class="mono" font-size="9.5" font-weight="500" fill="{fg}" opacity="{sub_opacity}">{sub}</text>
      </g>
    </g>''')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Peel Here — Craft Principles &amp; Toolchain Sticker Sheet">
  <defs>
    <pattern id="sticker-dots-{mode}" width="22" height="22" patternUnits="userSpaceOnUse">
      <circle cx="11" cy="11" r="1.2" fill="{t['dot_color']}" fill-opacity="{t['dot_opacity']}"/>
    </pattern>
    <clipPath id="sticker-frame-{mode}">
      <rect x="1" y="1" width="{w - 8}" height="{h - 8}" rx="16"/>
    </clipPath>
  </defs>
  <style>
    .disp {{ font-family: {FONT_DISPLAY}; }}
    .mono {{ font-family: {FONT_MONO}; }}
    .sticker-bob {{
      animation: bobGentle 5s ease-in-out infinite;
    }}
    @keyframes bobGentle {{
      0%, 100% {{ transform: translateY(0px); }}
      50% {{ transform: translateY(-2.2px); }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      * {{ animation: none !important; }}
    }}
  </style>

  <rect x="7" y="7" width="{w - 8}" height="{h - 8}" rx="16" fill="{t['shadow']}"/>
  <g clip-path="url(#sticker-frame-{mode})">
    <rect x="1" y="1" width="{w - 8}" height="{h - 8}" fill="{t['paper_lo']}"/>
    <rect x="1" y="1" width="{w - 8}" height="{h - 8}" fill="url(#sticker-dots-{mode})"/>

    <!-- Top Strip -->
    <text x="26" y="30" class="mono" font-size="10" font-weight="700" letter-spacing="1.4" fill="{t['ink']}">02 // PEEL HERE — CRAFT &amp; TOOLCHAIN</text>
    <text x="{w - 30}" y="30" text-anchor="end" class="mono" font-size="9.5" letter-spacing="1.2" fill="{t['muted']}">DIE-CUT SPECIMEN SHEET</text>
    <line x1="26" y1="40" x2="{w - 30}" y2="40" stroke="{t['outline']}" stroke-opacity="0.25" stroke-width="1.2"/>

    {"".join(cards_svg)}

    <rect x="1" y="1" width="{w - 8}" height="{h - 8}" rx="16" fill="none" stroke="{t['outline']}" stroke-width="2"/>
  </g>
</svg>
'''


def build_sleeve_card(
    t: dict,
    mode: str,
    idx: str,
    code: str,
    word: str,
    note: str,
    title: str,
    desc: str,
    lang: str,
    ground: str,
    sleeve_ink: str,
    accent: str,
    ornament: str,
) -> str:
    """
    Sunnyside Generated Sleeve mounted inside a printed Paper Hi card.
    Follows sunnyside-thumbnail anatomy:
    1. Flat ground (no gradient)
    2. Dot screen in sleeve_ink at 13%
    3. Background thin arc ring
    4. One single animated geometric ornament
    5. Giant 3-char shout + two mono catalog rails
    """
    w, h = 432, 240
    sx, sy, sw, sh = 12, 12, 400, 152

    if ornament == "orbit":
        orn_svg = f'''
      <g transform="translate({sx + sw * 0.73:.1f}, {sy + sh * 0.44:.1f}) rotate(-18)">
        <line x1="-96" y1="0" x2="96" y2="0" stroke="{accent}" stroke-width="2.6" stroke-linecap="round"/>
        <circle cx="-96" cy="0" r="6.5" fill="{ground}" stroke="{accent}" stroke-width="2.6"/>
        <circle cx="96" cy="0" r="6.5" fill="{ground}" stroke="{accent}" stroke-width="2.6"/>
        <circle cx="-68" cy="0" r="4.8" fill="{accent}" class="orbit-travel"/>
      </g>'''
        orn_css = '''
      .orbit-travel { animation: travelOrbit 3.8s cubic-bezier(0.22, 1, 0.36, 1) infinite; }
      @keyframes travelOrbit {
        0%, 100% { transform: translateX(0px); }
        50% { transform: translateX(136px); }
      }'''
    elif ornament == "petri":
        orn_svg = f'''
      <g>
        <circle cx="{sx + sw * 0.72:.1f}" cy="{sy + sh * 0.52:.1f}" r="42" fill="{accent}" fill-opacity="0.22" stroke="{accent}" stroke-width="2.4" class="cell-breathe"/>
        <circle cx="{sx + sw * 0.72:.1f}" cy="{sy + sh * 0.52:.1f}" r="14" fill="{accent}" fill-opacity="0.45"/>
        <circle cx="{sx + sw * 0.56:.1f}" cy="{sy + sh * 0.34:.1f}" r="20" fill="{accent}" fill-opacity="0.18" stroke="{accent}" stroke-width="2.2" class="cell-breathe-2"/>
      </g>'''
        orn_css = '''
      .cell-breathe { transform-origin: 300px 91px; animation: breatheA 4.2s ease-in-out infinite; }
      .cell-breathe-2 { transform-origin: 236px 64px; animation: breatheB 4.2s ease-in-out 0.6s infinite; }
      @keyframes breatheA { 0%, 100% { transform: scale(1); } 50% { transform: scale(1.06); } }
      @keyframes breatheB { 0%, 100% { transform: scale(1); } 50% { transform: scale(0.92); } }'''
    else:  # bars (IDX orderbook wall pulse)
        orn_svg = f'''
      <g transform="translate({sx + 258}, {sy + 40})">
        <line x1="0" y1="84" x2="112" y2="84" stroke="{sleeve_ink}" stroke-opacity="0.4" stroke-width="1.6"/>
        <rect x="8" y="48" width="14" height="36" rx="2" fill="{sleeve_ink}" fill-opacity="0.32"/>
        <rect x="28" y="34" width="14" height="50" rx="2" fill="{sleeve_ink}" fill-opacity="0.48"/>
        <rect x="48" y="14" width="16" height="70" rx="2" fill="{accent}" stroke="#191a2e" stroke-width="1.6" class="wall-pulse"/>
        <rect x="70" y="40" width="14" height="44" rx="2" fill="{sleeve_ink}" fill-opacity="0.45"/>
        <rect x="90" y="56" width="14" height="28" rx="2" fill="{sleeve_ink}" fill-opacity="0.3"/>
        <line x1="0" y1="24" x2="112" y2="24" stroke="{accent}" stroke-width="1.8" stroke-dasharray="3 3"/>
      </g>'''
        orn_css = '''
      .wall-pulse { transform-origin: 56px 84px; animation: wallBeat 2.8s ease-in-out infinite; }
      @keyframes wallBeat { 0%, 100% { transform: scaleY(1); } 50% { transform: scaleY(0.78); } }'''

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{title} — {desc}">
  <defs>
    <pattern id="slv-dots-{idx}-{mode}" width="20" height="20" patternUnits="userSpaceOnUse">
      <circle cx="10" cy="10" r="1.4" fill="{sleeve_ink}" fill-opacity="0.14"/>
    </pattern>
    <clipPath id="slv-clip-{idx}-{mode}">
      <rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="10"/>
    </clipPath>
  </defs>
  <style>
    .disp {{ font-family: {FONT_DISPLAY}; }}
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; }}
    {orn_css}
    @media (prefers-reduced-motion: reduce) {{
      * {{ animation: none !important; }}
    }}
  </style>

  <!-- Hard Directional Offset Shadow -->
  <rect x="6" y="7" width="{w - 8}" height="{h - 9}" rx="14" fill="{t['shadow']}"/>
  <!-- Printed Paper Hi Card Frame -->
  <rect x="1" y="1" width="{w - 8}" height="{h - 9}" rx="14" fill="{t['paper_hi']}" stroke="{t['outline']}" stroke-width="2"/>

  <!-- Sunnyside Generated Sleeve (16:10 art panel) -->
  <g clip-path="url(#slv-clip-{idx}-{mode})">
    <rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" fill="{ground}"/>
    <rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" fill="url(#slv-dots-{idx}-{mode})"/>
    <!-- Thin Architectural Arc Ring behind the shout -->
    <circle cx="{sx + sw * 0.78:.1f}" cy="{sy + sh * 0.62:.1f}" r="94" fill="none" stroke="{sleeve_ink}" stroke-opacity="0.32" stroke-width="2.2"/>
    <!-- Giant 3-Char Shout (Syne 800, tight tracking, baseline ~66%) -->
    <text x="{sx + 20}" y="{sy + 110}" class="disp" font-size="80" font-weight="800" letter-spacing="-6" fill="{sleeve_ink}">{word}</text>
    <!-- Single Animated Geometric Ornament -->
    {orn_svg}
    <!-- Two Mono Catalog Rails (never overlapped) -->
    <text x="{sx + 20}" y="{sy + 24}" class="mono" font-size="9" font-weight="700" letter-spacing="1.5" fill="{sleeve_ink}" opacity="0.84">{code} / GENERATED SLEEVE</text>
    <text x="{sx + 20}" y="{sy + sh - 14}" class="mono" font-size="8.8" font-weight="600" letter-spacing="1.4" fill="{sleeve_ink}" opacity="0.82">{note}</text>
  </g>
  <rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="10" fill="none" stroke="#191a2e" stroke-width="1.8"/>

  <!-- Bottom Printed Caption Bar -->
  <text x="16" y="191" class="disp" font-size="16.5" font-weight="800" letter-spacing="-0.4" fill="{t['ink']}">{title}</text>
  <text x="{w - 22}" y="190" text-anchor="end" class="mono" font-size="9" font-weight="700" letter-spacing="1" fill="{t['cobalt']}">{lang} ↗</text>
  <text x="16" y="213" class="sans" font-size="12" fill="{t['muted']}">{desc}</text>
</svg>
'''


def build_cards(t: dict, mode: str) -> dict[str, str]:
    return {
        "card-1": build_sleeve_card(
            t, mode, "01", "AH—001", "GLZ", "LIQUID GLASS / NATIVE",
            "GlazeClip", "Native Liquid Glass clipboard manager for Mac &amp; Windows.", "RUST",
            ground=t["cobalt"], sleeve_ink="#fffaf1", accent=t["butter"], ornament="orbit",
        ),
        "card-2": build_sleeve_card(
            t, mode, "02", "AH—002", "SWY", "AGENT CONTROL PLANE",
            "Switchyard Studio", "Control plane &amp; studio UI for orchestrating coding agents.", "TYPESCRIPT",
            ground=t["mint"], sleeve_ink="#191a2e", accent=t["cobalt"], ornament="petri",
        ),
        "card-3": build_sleeve_card(
            t, mode, "03", "AH—003", "VLT", "GO BINARY / FTS5 / MCP",
            "Social Vault", "Single-binary bookmark vault, FTS5 search &amp; MCP server.", "GO · VITE",
            ground="#191a2e", sleeve_ink="#fffaf1", accent=t["tangerine"], ornament="orbit",
        ),
        "card-4": build_sleeve_card(
            t, mode, "04", "AH—004", "IDX", "ORDERBOOK / WALL SCAN",
            "IDX Orderbook Analyzer", "Multi-snapshot orderbook delta &amp; wall detection for IHSG.", "PYTHON",
            ground=t["butter"], sleeve_ink="#191a2e", accent=t["tangerine"], ornament="bars",
        ),
    }


def build_footer(t: dict, mode: str) -> str:
    w, h = 880, 80
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Sunnyside Colophon — Aditya Himawan">
  <style>
    .mono {{ font-family: {FONT_MONO}; }}
    .sun-rays {{ transform-origin: 31px 29.5px; animation: spinFooter 30s linear infinite; }}
    .sun-eyes {{ transform-origin: 31px 27.7px; animation: blinkFooter 5.8s ease-in-out infinite; }}
    @keyframes spinFooter {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
    @keyframes blinkFooter {{ 0%, 44%, 50%, 100% {{ transform: scaleY(1); }} 47% {{ transform: scaleY(0.12); }} }}
    @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
  </style>
  <rect x="6" y="7" width="{w - 8}" height="{h - 9}" rx="14" fill="{t['shadow']}"/>
  <rect x="1" y="1" width="{w - 8}" height="{h - 9}" rx="14" fill="{t['paper_hi']}" stroke="{t['outline']}" stroke-width="2"/>
  <g transform="translate(18, 16)">
    {sun_mark_svg(f"footer-sun-{mode}", scale=0.60)}
  </g>
  <text x="68" y="34" class="mono" font-size="10.5" font-weight="700" letter-spacing="1.2" fill="{t['ink']}">A SYSTEM WITH A FACE // ADITYA HIMAWAN</text>
  <text x="68" y="52" class="mono" font-size="9.2" letter-spacing="1" fill="{t['muted']}">PRINTED IN CODE · SUNNYSIDE STUDIO · JAKARTA, ID</text>
  <g transform="translate(692, 23)">
    <rect x="0" y="0" width="160" height="26" rx="13" fill="{t['cobalt']}" stroke="#191a2e" stroke-width="1.6"/>
    <text x="80" y="16.5" text-anchor="middle" class="mono" font-size="9" font-weight="700" letter-spacing="1" fill="#fffaf1">ADITYAHIMAONE.SPACE</text>
  </g>
</svg>
'''


def main() -> None:
    for mode, theme in THEMES.items():
        (ASSETS / f"hero-{mode}.svg").write_text(build_hero(theme, mode), encoding="utf-8")
        (ASSETS / f"stickers-{mode}.svg").write_text(build_stickers(theme, mode), encoding="utf-8")
        for name, svg in build_cards(theme, mode).items():
            (ASSETS / f"{name}-{mode}.svg").write_text(svg, encoding="utf-8")
        (ASSETS / f"footer-{mode}.svg").write_text(build_footer(theme, mode), encoding="utf-8")
    print(f"Generated Sunnyside animated SVG plates in {ASSETS}")


if __name__ == "__main__":
    main()
