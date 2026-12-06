#!/usr/bin/env python3
"""
Generate Precision Design-Engineering Spec SVG plates (Dark & Light modes)
for github.com/adityahimaone.

Zero external dependencies — Python 3 stdlib only.
All animations use pure CSS @keyframes + SMIL (GitHub <img> compatible)
and respect prefers-reduced-motion.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

THEMES = {
    "dark": {
        "bg": "#0D1117",
        "surface": "#11161F",
        "surface_alt": "#161C26",
        "grid": "#1C2430",
        "grid_strong": "#263040",
        "border": "#2A3444",
        "ink": "#F0F4F8",
        "ink_sec": "#9AA5B4",
        "ink_muted": "#647082",
        "accent": "#FF5A1F",
        "accent_soft": "rgba(255, 90, 31, 0.14)",
        "accent_glow": "rgba(255, 90, 31, 0.35)",
        "redline": "#FF5A1F",
        "glass_fill": "rgba(240, 244, 248, 0.06)",
        "glass_stroke": "rgba(240, 244, 248, 0.22)",
    },
    "light": {
        "bg": "#FFFFFF",
        "surface": "#FAF9F6",
        "surface_alt": "#F2F0EA",
        "grid": "#ECE9E1",
        "grid_strong": "#DDD9CE",
        "border": "#D4D0C5",
        "ink": "#12151A",
        "ink_sec": "#4E5764",
        "ink_muted": "#7C8594",
        "accent": "#FF4D00",
        "accent_soft": "rgba(255, 77, 0, 0.10)",
        "accent_glow": "rgba(255, 77, 0, 0.28)",
        "redline": "#FF4D00",
        "glass_fill": "rgba(18, 21, 26, 0.04)",
        "glass_stroke": "rgba(18, 21, 26, 0.18)",
    },
}

FONT_SANS = "'Inter', -apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Segoe UI', Helvetica, Arial, sans-serif"
FONT_MONO = "'SF Mono', 'JetBrains Mono', ui-monospace, Menlo, Monaco, Consolas, monospace"


def registration_marks(w: int, h: int, color: str, inset: int = 10, size: int = 6) -> str:
    pts = [
        (inset, inset),
        (w - inset, inset),
        (inset, h - inset),
        (w - inset, h - inset),
    ]
    lines = []
    for x, y in pts:
        lines.append(
            f'<line x1="{x - size}" y1="{y}" x2="{x + size}" y2="{y}" stroke="{color}" stroke-width="1"/>'
        )
        lines.append(
            f'<line x1="{x}" y1="{y - size}" x2="{x}" y2="{y + size}" stroke="{color}" stroke-width="1"/>'
        )
    return "\n    ".join(lines)


def build_hero(t: dict, mode: str) -> str:
    w, h = 880, 380
    # Bezier curve plot box: x=578..818 (240px), y=102..254 (152px)
    # Curve cubic-bezier(0.22, 1, 0.36, 1) mapped into box:
    # Start (578, 254), CP1 (578 + 0.22*240 = 630.8, 102), CP2 (578 + 0.36*240 = 664.4, 102), End (818, 102)
    curve_d = "M 578 254 C 630.8 102, 664.4 102, 818 102"
    # Second spring-like overshoot ghost curve for layered craft depth
    spring_d = "M 578 254 C 618 102, 650 86, 694 106 C 730 122, 760 98, 818 102"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Aditya Himawan — Frontend Engineer &amp; Design Engineer">
  <defs>
    <pattern id="grid-{mode}" width="20" height="20" patternUnits="userSpaceOnUse">
      <path d="M 20 0 L 0 0 0 20" fill="none" stroke="{t['grid']}" stroke-width="0.75"/>
    </pattern>
    <pattern id="grid-major-{mode}" width="100" height="100" patternUnits="userSpaceOnUse">
      <path d="M 100 0 L 0 0 0 100" fill="none" stroke="{t['grid_strong']}" stroke-width="0.85"/>
    </pattern>
    <linearGradient id="curve-fade-{mode}" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="{t['accent']}" stop-opacity="1"/>
    </linearGradient>
    <clipPath id="hero-clip-{mode}">
      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10"/>
    </clipPath>
  </defs>

  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; }}
    .draw-redline {{
      stroke-dasharray: 460;
      stroke-dashoffset: 0;
      animation: pulseRedline 4.4s ease-in-out infinite;
    }}
    .draw-curve {{
      stroke-dasharray: 340;
      stroke-dashoffset: 340;
      animation: drawCurve 4.4s cubic-bezier(0.22, 1, 0.36, 1) infinite;
    }}
    .pulse-dot {{
      animation: pulseBeacon 2.4s ease-in-out infinite;
      transform-origin: center;
    }}
    .pill-glide {{
      animation: glidePill 4.4s cubic-bezier(0.22, 1, 0.36, 1) infinite;
    }}
    .scan-tick {{
      animation: scanRuler 9s linear infinite;
    }}
    .handle-ring {{
      animation: ringBreathe 3.2s ease-in-out infinite;
    }}
    .fade-in-1 {{ opacity: 1; }}
    .fade-in-2 {{ opacity: 1; }}
    .fade-in-3 {{ opacity: 1; }}

    @keyframes pulseRedline {{
      0%, 100% {{ opacity: 0.9; }}
      50% {{ opacity: 0.45; }}
    }}
    @keyframes drawCurve {{
      0% {{ stroke-dashoffset: 340; opacity: 0.4; }}
      18% {{ stroke-dashoffset: 0; opacity: 1; }}
      82% {{ stroke-dashoffset: 0; opacity: 1; }}
      100% {{ stroke-dashoffset: -340; opacity: 0.25; }}
    }}
    @keyframes pulseBeacon {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.35; }}
    }}
    @keyframes glidePill {{
      0%, 8% {{ transform: translateX(0px); }}
      58%, 74% {{ transform: translateX(176px); }}
      100% {{ transform: translateX(0px); }}
    }}
    @keyframes scanRuler {{
      0% {{ transform: translateX(0px); opacity: 0; }}
      6% {{ opacity: 1; }}
      94% {{ opacity: 1; }}
      100% {{ transform: translateX(808px); opacity: 0; }}
    }}
    @keyframes ringBreathe {{
      0%, 100% {{ r: 6; opacity: 0.45; }}
      50% {{ r: 9; opacity: 0.12; }}
    }}
    @keyframes fadeUp {{
      from {{ opacity: 0; transform: translateY(6px); }}
      to {{ opacity: 1; transform: translateY(0); }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      * {{ animation: none !important; }}
      .draw-redline, .draw-curve {{ stroke-dashoffset: 0; opacity: 1; }}
      .fade-in-1, .fade-in-2, .fade-in-3 {{ opacity: 1; }}
    }}
  </style>

  <g clip-path="url(#hero-clip-{mode})">
    <!-- Base Plate & Swiss Architectural Grid -->
    <rect x="0" y="0" width="{w}" height="{h}" fill="{t['surface']}"/>
    <rect x="0" y="36" width="{w}" height="{h - 76}" fill="url(#grid-{mode})"/>
    <rect x="0" y="36" width="{w}" height="{h - 76}" fill="url(#grid-major-{mode})"/>

    <!-- Top Metadata Header Strip -->
    <rect x="0" y="0" width="{w}" height="36" fill="{t['surface_alt']}"/>
    <line x1="0" y1="36" x2="{w}" y2="36" stroke="{t['border']}" stroke-width="1"/>

    <circle cx="24" cy="18" r="3.5" fill="{t['accent']}" class="pulse-dot"/>
    <text x="36" y="21.5" class="mono" font-size="10.5" font-weight="600" letter-spacing="1.2" fill="{t['ink']}">DWG-01 // ADITYA HIMAWAN</text>
    <text x="440" y="21.5" text-anchor="middle" class="mono" font-size="10" letter-spacing="1.4" fill="{t['ink_muted']}">SCALE 1:1 · GRID 8PX · 60FPS</text>
    <text x="856" y="21.5" text-anchor="end" class="mono" font-size="10" letter-spacing="1.2" fill="{t['ink_muted']}">JAKARTA, ID · REV.26</text>

    <!-- Main Column Divider -->
    <line x1="540" y1="36" x2="540" y2="340" stroke="{t['border']}" stroke-width="1"/>

    <!-- LEFT COLUMN: Typography + Dimensional Redlines -->
    <!-- Top Horizontal Dimension Spec Callout -->
    <g opacity="0.88">
      <line x1="48" y1="74" x2="48" y2="86" stroke="{t['redline']}" stroke-width="1"/>
      <line x1="488" y1="74" x2="488" y2="86" stroke="{t['redline']}" stroke-width="1"/>
      <line x1="48" y1="80" x2="210" y2="80" stroke="{t['redline']}" stroke-width="1" class="draw-redline"/>
      <line x1="326" y1="80" x2="488" y2="80" stroke="{t['redline']}" stroke-width="1" class="draw-redline"/>
      <text x="268" y="83" text-anchor="middle" class="mono" font-size="9.5" font-weight="600" letter-spacing="1.2" fill="{t['redline']}">440PX · OPTICAL</text>
    </g>

    <!-- Vertical Cap-Height Redline (Left) -->
    <g opacity="0.85">
      <line x1="24" y1="102" x2="36" y2="102" stroke="{t['redline']}" stroke-width="1"/>
      <line x1="24" y1="196" x2="36" y2="196" stroke="{t['redline']}" stroke-width="1"/>
      <line x1="30" y1="102" x2="30" y2="196" stroke="{t['redline']}" stroke-width="1" stroke-dasharray="2 2"/>
      <text x="26" y="153" text-anchor="middle" class="mono" font-size="8.5" fill="{t['redline']}" transform="rotate(-90 26 153)">H:94</text>
    </g>

    <!-- Optical Baseline Guides -->
    <line x1="44" y1="144" x2="508" y2="144" stroke="{t['grid_strong']}" stroke-width="0.75" stroke-dasharray="3 3"/>
    <line x1="44" y1="196" x2="508" y2="196" stroke="{t['grid_strong']}" stroke-width="0.75" stroke-dasharray="3 3"/>

    <!-- Oversized Architectural Display Wordmark -->
    <g class="fade-in-1">
      <text x="46" y="144" class="sans" font-size="52" font-weight="800" letter-spacing="-1.8" fill="{t['ink']}">ADITYA</text>
      <text x="46" y="196" class="sans" font-size="52" font-weight="800" letter-spacing="-1.8" fill="{t['ink']}">HIMAWAN<tspan fill="{t['accent']}">.</tspan></text>
    </g>

    <!-- Role Line -->
    <g class="fade-in-2">
      <rect x="48" y="214" width="298" height="24" rx="4" fill="{t['accent_soft']}" stroke="{t['accent']}" stroke-opacity="0.4" stroke-width="1"/>
      <text x="60" y="230" class="mono" font-size="10.5" font-weight="600" letter-spacing="1.1" fill="{t['accent']}">FRONTEND &amp; DESIGN ENGINEER</text>
    </g>

    <!-- Editorial Positioning Statement -->
    <g class="fade-in-3">
      <text x="48" y="266" class="sans" font-size="14" font-weight="400" fill="{t['ink_sec']}">Crafting tactile interfaces, motion systems, and</text>
      <text x="48" y="286" class="sans" font-size="14" font-weight="400" fill="{t['ink_sec']}">developer tools where engineering meets precision.</text>
    </g>

    <!-- Bottom Left Micro-Spec Tags -->
    <g>
      <text x="48" y="320" class="mono" font-size="9.5" letter-spacing="1" fill="{t['ink_muted']}">S1: DESIGN SYSTEMS</text>
      <text x="192" y="320" class="mono" font-size="9.5" fill="{t['border']}">/</text>
      <text x="208" y="320" class="mono" font-size="9.5" letter-spacing="1" fill="{t['ink_muted']}">S2: MOTION</text>
      <text x="294" y="320" class="mono" font-size="9.5" fill="{t['border']}">/</text>
      <text x="310" y="320" class="mono" font-size="9.5" letter-spacing="1" fill="{t['ink_muted']}">S3: WEB &amp; NATIVE</text>
    </g>

    <!-- RIGHT COLUMN: Living Motion Curve & Spring Plotter -->
    <text x="566" y="64" class="mono" font-size="10" font-weight="600" letter-spacing="1.2" fill="{t['ink']}">FIG 1.1 · MOTION CURVE</text>
    <text x="850" y="64" text-anchor="end" class="mono" font-size="9.5" fill="{t['accent']}">0.22, 1, 0.36, 1</text>

    <!-- Plotter Frame -->
    <rect x="566" y="80" width="284" height="190" rx="6" fill="{t['surface_alt']}" stroke="{t['border']}" stroke-width="1"/>

    <!-- Plotter Inner Coordinate Grid (x=578..818, y=102..254) -->
    <g stroke="{t['grid_strong']}" stroke-width="0.75">
      <line x1="578" y1="102" x2="818" y2="102"/>
      <line x1="578" y1="140" x2="818" y2="140" stroke-dasharray="2 3"/>
      <line x1="578" y1="178" x2="818" y2="178" stroke-dasharray="2 3"/>
      <line x1="578" y1="216" x2="818" y2="216" stroke-dasharray="2 3"/>
      <line x1="578" y1="254" x2="818" y2="254"/>

      <line x1="578" y1="102" x2="578" y2="254"/>
      <line x1="638" y1="102" x2="638" y2="254" stroke-dasharray="2 3"/>
      <line x1="698" y1="102" x2="698" y2="254" stroke-dasharray="2 3"/>
      <line x1="758" y1="102" x2="758" y2="254" stroke-dasharray="2 3"/>
      <line x1="818" y1="102" x2="818" y2="254"/>
    </g>

    <!-- Linear Diagonal Reference -->
    <line x1="578" y1="254" x2="818" y2="102" stroke="{t['border']}" stroke-width="1" stroke-dasharray="4 4"/>

    <!-- Secondary Ghost Spring Curve -->
    <path d="{spring_d}" fill="none" stroke="{t['ink_muted']}" stroke-width="1" stroke-opacity="0.32" stroke-dasharray="3 3"/>

    <!-- Bezier Control Handles -->
    <line x1="578" y1="254" x2="630.8" y2="102" stroke="{t['accent']}" stroke-width="1" stroke-opacity="0.5"/>
    <line x1="818" y1="102" x2="664.4" y2="102" stroke="{t['accent']}" stroke-width="1" stroke-opacity="0.5"/>
    <circle cx="630.8" cy="102" r="3" fill="{t['surface_alt']}" stroke="{t['accent']}" stroke-width="1.5"/>
    <circle cx="664.4" cy="102" r="3" fill="{t['surface_alt']}" stroke="{t['accent']}" stroke-width="1.5"/>

    <!-- Primary Cubic-Bezier Curve (Ghost + Animated Draw) -->
    <path d="{curve_d}" fill="none" stroke="{t['accent']}" stroke-width="2" stroke-opacity="0.22"/>
    <path id="bezier-path-{mode}" d="{curve_d}" fill="none" stroke="url(#curve-fade-{mode})" stroke-width="2.4" stroke-linecap="round" class="draw-curve"/>

    <!-- Traveling Puck on Exact Bezier Curve (SMIL animateMotion) -->
    <circle r="7" fill="{t['accent_glow']}">
      <animateMotion dur="4.4s" repeatCount="indefinite" keyPoints="0;1;1;0" keyTimes="0;0.55;0.74;1" calcMode="spline" keySplines="0.22 1 0.36 1; 0 0 1 1; 0.4 0 0.2 1">
        <mpath href="#bezier-path-{mode}"/>
      </animateMotion>
    </circle>
    <circle r="3.6" fill="{t['accent']}" stroke="{t['surface']}" stroke-width="1.5">
      <animateMotion dur="4.4s" repeatCount="indefinite" keyPoints="0;1;1;0" keyTimes="0;0.55;0.74;1" calcMode="spline" keySplines="0.22 1 0.36 1; 0 0 1 1; 0.4 0 0.2 1">
        <mpath href="#bezier-path-{mode}"/>
      </animateMotion>
    </circle>

    <!-- Start / End Anchor Nodes -->
    <circle cx="578" cy="254" r="3" fill="{t['ink']}"/>
    <circle cx="818" cy="102" r="3" fill="{t['ink']}"/>
    <circle cx="818" cy="102" r="6" fill="none" stroke="{t['accent']}" stroke-width="1" class="handle-ring"/>

    <!-- Plotter Axis Micro-Labels -->
    <text x="580" y="96" class="mono" font-size="8.5" fill="{t['ink_muted']}">y=1.0</text>
    <text x="818" y="266" text-anchor="end" class="mono" font-size="8.5" fill="{t['ink_muted']}">t=1.0s</text>
    <text x="580" y="266" class="mono" font-size="8.5" fill="{t['ink_muted']}">0.0</text>
    <text x="826" y="105" class="mono" font-size="8.5" fill="{t['accent']}">P3</text>

    <!-- Synchronized Live Motion Preview Rail -->
    <rect x="566" y="282" width="284" height="40" rx="6" fill="{t['surface_alt']}" stroke="{t['border']}" stroke-width="1"/>
    <text x="578" y="297" class="mono" font-size="8.5" letter-spacing="0.9" fill="{t['ink_muted']}">LIVE PREVIEW · EASE-OUT-EXPO · 320MS</text>
    <line x1="578" y1="311" x2="838" y2="311" stroke="{t['border']}" stroke-width="2" stroke-linecap="round"/>
    <g class="pill-glide">
      <rect x="578" y="305" width="84" height="12" rx="6" fill="{t['accent']}"/>
      <circle cx="654" cy="311" r="2" fill="{t['surface']}"/>
    </g>

    <!-- Bottom Telemetry Strip -->
    <rect x="0" y="340" width="{w}" height="40" fill="{t['surface_alt']}"/>
    <line x1="0" y1="340" x2="{w}" y2="340" stroke="{t['border']}" stroke-width="1"/>
    <line x1="36" y1="340" x2="36" y2="346" stroke="{t['accent']}" stroke-width="2" class="scan-tick"/>

    <text x="24" y="364" class="mono" font-size="10" letter-spacing="1" fill="{t['ink_sec']}">FAST8 PEOPLE HUB</text>
    <text x="172" y="364" class="mono" font-size="10" fill="{t['border']}">·</text>
    <text x="188" y="364" class="mono" font-size="10" letter-spacing="1" fill="{t['ink_muted']}">ADITYAHIMAONE.SPACE</text>
    <text x="856" y="364" text-anchor="end" class="mono" font-size="10" letter-spacing="1" fill="{t['ink_muted']}">TRANSFORM-ONLY · WCAG AA · OKLCH</text>

    <!-- Outer Hairline Border & Corner Registration Marks -->
    <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10" fill="none" stroke="{t['border']}" stroke-width="1"/>
    {registration_marks(w, h, t['ink_muted'], inset=12, size=4)}
  </g>
</svg>
'''


def build_craft(t: dict, mode: str) -> str:
    w, h = 880, 224
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Design Engineering Principles — Motion Physics, Optical Precision, System Tokens">
  <defs>
    <clipPath id="craft-clip-{mode}">
      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10"/>
    </clipPath>
  </defs>
  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; }}
    .wave-draw {{
      stroke-dasharray: 240;
      stroke-dashoffset: 240;
      animation: waveSweep 3.8s cubic-bezier(0.22, 1, 0.36, 1) infinite;
    }}
    .radius-pulse {{
      animation: radiusGlow 3.2s ease-in-out infinite;
    }}
    .packet-1 {{
      animation: tokenFlow 2.8s cubic-bezier(0.22, 1, 0.36, 1) infinite;
    }}
    .packet-2 {{
      animation: tokenFlow 2.8s cubic-bezier(0.22, 1, 0.36, 1) 1.4s infinite;
    }}
    @keyframes waveSweep {{
      0% {{ stroke-dashoffset: 240; }}
      45%, 80% {{ stroke-dashoffset: 0; }}
      100% {{ stroke-dashoffset: -240; }}
    }}
    @keyframes radiusGlow {{
      0%, 100% {{ stroke-opacity: 0.3; }}
      50% {{ stroke-opacity: 1; }}
    }}
    @keyframes tokenFlow {{
      0% {{ transform: translateX(0px); opacity: 0; }}
      15% {{ opacity: 1; }}
      85% {{ opacity: 1; }}
      100% {{ transform: translateX(158px); opacity: 0; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      * {{ animation: none !important; }}
      .wave-draw {{ stroke-dashoffset: 0; }}
    }}
  </style>

  <g clip-path="url(#craft-clip-{mode})">
    <rect x="0" y="0" width="{w}" height="{h}" fill="{t['surface']}"/>

    <!-- Top Strip -->
    <rect x="0" y="0" width="{w}" height="34" fill="{t['surface_alt']}"/>
    <line x1="0" y1="34" x2="{w}" y2="34" stroke="{t['border']}" stroke-width="1"/>
    <text x="24" y="21" class="mono" font-size="10" font-weight="600" letter-spacing="1.2" fill="{t['ink']}">DWG-02 // CRAFT PRINCIPLES</text>
    <text x="856" y="21" text-anchor="end" class="mono" font-size="9.5" letter-spacing="1.1" fill="{t['ink_muted']}">THREE PILLARS OF INTERFACE ENGINEERING</text>

    <!-- 3 Column Dividers -->
    <line x1="293.3" y1="34" x2="293.3" y2="{h}" stroke="{t['border']}" stroke-width="1"/>
    <line x1="586.6" y1="34" x2="586.6" y2="{h}" stroke="{t['border']}" stroke-width="1"/>

    <!-- COL 1: MOTION PHYSICS -->
    <g transform="translate(24, 52)">
      <text x="0" y="10" class="mono" font-size="10" font-weight="600" letter-spacing="1.1" fill="{t['accent']}">01 / MOTION PHYSICS</text>
      <!-- Micro-Instrument Box -->
      <rect x="0" y="22" width="245" height="74" rx="6" fill="{t['surface_alt']}" stroke="{t['border']}" stroke-width="1"/>
      <line x1="12" y1="59" x2="233" y2="59" stroke="{t['grid_strong']}" stroke-width="1" stroke-dasharray="2 3"/>
      <!-- Damped Spring Waveform -->
      <path d="M 14 78 C 34 28, 52 28, 70 64 C 84 86, 98 44, 118 54 C 136 63, 154 57, 178 59 L 230 59" fill="none" stroke="{t['accent']}" stroke-width="1" stroke-opacity="0.22"/>
      <path d="M 14 78 C 34 28, 52 28, 70 64 C 84 86, 98 44, 118 54 C 136 63, 154 57, 178 59 L 230 59" fill="none" stroke="{t['accent']}" stroke-width="2" stroke-linecap="round" class="wave-draw"/>
      <circle cx="230" cy="59" r="3" fill="{t['accent']}"/>
      <text x="12" y="36" class="mono" font-size="8" fill="{t['ink_muted']}">k=260 · c=24 · m=1</text>

      <text x="0" y="120" class="sans" font-size="12.5" font-weight="600" fill="{t['ink']}">Interruptible spring feel</text>
      <text x="0" y="138" class="sans" font-size="11.5" fill="{t['ink_sec']}">Transform-only 60fps transitions</text>
      <text x="0" y="153" class="sans" font-size="11.5" fill="{t['ink_sec']}">that respect reduced motion.</text>
    </g>

    <!-- COL 2: OPTICAL PRECISION -->
    <g transform="translate(317, 52)">
      <text x="0" y="10" class="mono" font-size="10" font-weight="600" letter-spacing="1.1" fill="{t['accent']}">02 / OPTICAL PRECISION</text>
      <!-- Concentric Radius Caliper Instrument -->
      <rect x="0" y="22" width="245" height="74" rx="6" fill="{t['surface_alt']}" stroke="{t['border']}" stroke-width="1"/>
      <!-- Outer & Inner Concentric Frames -->
      <rect x="18" y="34" width="96" height="50" rx="14" fill="none" stroke="{t['ink_muted']}" stroke-width="1.2"/>
      <rect x="26" y="42" width="80" height="34" rx="6" fill="{t['accent_soft']}" stroke="{t['accent']}" stroke-width="1.4" class="radius-pulse"/>
      <!-- Radius Callout Lines -->
      <line x1="114" y1="42" x2="132" y2="42" stroke="{t['accent']}" stroke-width="1"/>
      <line x1="114" y1="34" x2="132" y2="34" stroke="{t['accent']}" stroke-width="1"/>
      <line x1="126" y1="34" x2="126" y2="42" stroke="{t['accent']}" stroke-width="1"/>
      <text x="138" y="44" class="mono" font-size="8.5" fill="{t['ink']}">PAD: 8PX</text>
      <text x="138" y="60" class="mono" font-size="8.5" fill="{t['accent']}">R_out = R_in + 8</text>
      <text x="138" y="76" class="mono" font-size="8" fill="{t['ink_muted']}">TABULAR-NUMS</text>

      <text x="0" y="120" class="sans" font-size="12.5" font-weight="600" fill="{t['ink']}">Concentric geometry</text>
      <text x="0" y="138" class="sans" font-size="11.5" fill="{t['ink_sec']}">Optical alignment, 8px baseline</text>
      <text x="0" y="153" class="sans" font-size="11.5" fill="{t['ink_sec']}">rhythm, crisp hairlines &amp; radii.</text>
    </g>

    <!-- COL 3: SYSTEM TOKENS -->
    <g transform="translate(610, 52)">
      <text x="0" y="10" class="mono" font-size="10" font-weight="600" letter-spacing="1.1" fill="{t['accent']}">03 / SYSTEM TOKENS</text>
      <!-- 3-Tier Token Flow Instrument -->
      <rect x="0" y="22" width="245" height="74" rx="6" fill="{t['surface_alt']}" stroke="{t['border']}" stroke-width="1"/>
      <line x1="42" y1="59" x2="203" y2="59" stroke="{t['border']}" stroke-width="1.5"/>
      <!-- Animated Signal Packets -->
      <circle cx="42" cy="59" r="3" fill="{t['accent']}" class="packet-1"/>
      <circle cx="42" cy="59" r="3" fill="{t['accent']}" class="packet-2"/>
      <!-- 3 Nodes -->
      <rect x="14" y="45" width="56" height="28" rx="4" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1"/>
      <text x="42" y="62.5" text-anchor="middle" class="mono" font-size="8.5" font-weight="600" fill="{t['ink_sec']}">RAW</text>

      <rect x="94" y="45" width="56" height="28" rx="4" fill="{t['surface']}" stroke="{t['accent']}" stroke-width="1.2"/>
      <text x="122" y="62.5" text-anchor="middle" class="mono" font-size="8.5" font-weight="600" fill="{t['accent']}">TOKEN</text>

      <rect x="174" y="45" width="56" height="28" rx="4" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1"/>
      <text x="202" y="62.5" text-anchor="middle" class="mono" font-size="8.5" font-weight="600" fill="{t['ink']}">UI</text>

      <text x="0" y="120" class="sans" font-size="12.5" font-weight="600" fill="{t['ink']}">Zero-drift architecture</text>
      <text x="0" y="138" class="sans" font-size="11.5" fill="{t['ink_sec']}">Primitive-to-semantic tokens with</text>
      <text x="0" y="153" class="sans" font-size="11.5" fill="{t['ink_sec']}">native dark &amp; light mode parity.</text>
    </g>

    <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10" fill="none" stroke="{t['border']}" stroke-width="1"/>
  </g>
</svg>
'''


def build_project_card(
    t: dict,
    mode: str,
    idx: str,
    title: str,
    tag: str,
    desc1: str,
    desc2: str,
    meta: str,
    icon_svg: str,
    extra_css: str,
) -> str:
    w, h = 432, 174
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{title} — {desc1} {desc2}">
  <defs>
    <clipPath id="card-{idx}-{mode}">
      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10"/>
    </clipPath>
  </defs>
  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; }}
    {extra_css}
    @media (prefers-reduced-motion: reduce) {{
      * {{ animation: none !important; }}
    }}
  </style>
  <g clip-path="url(#card-{idx}-{mode})">
    <rect x="0" y="0" width="{w}" height="{h}" fill="{t['surface']}"/>
    <!-- Header Bar -->
    <rect x="0" y="0" width="{w}" height="32" fill="{t['surface_alt']}"/>
    <line x1="0" y1="32" x2="{w}" y2="32" stroke="{t['border']}" stroke-width="1"/>
    <text x="18" y="20" class="mono" font-size="9.5" font-weight="600" letter-spacing="1.1" fill="{t['accent']}">PRJ-{idx}</text>
    <text x="68" y="20" class="mono" font-size="9.5" fill="{t['border']}">//</text>
    <text x="84" y="20" class="mono" font-size="9.5" letter-spacing="1" fill="{t['ink_muted']}">{tag}</text>
    <text x="{w - 18}" y="20" text-anchor="end" class="mono" font-size="10" fill="{t['ink_muted']}">↗</text>

    <!-- Title & Copy -->
    <text x="20" y="64" class="sans" font-size="18" font-weight="700" letter-spacing="-0.4" fill="{t['ink']}">{title}</text>
    <text x="20" y="90" class="sans" font-size="12.5" fill="{t['ink_sec']}">{desc1}</text>
    <text x="20" y="108" class="sans" font-size="12.5" fill="{t['ink_sec']}">{desc2}</text>

    <!-- Animated Micro-Illustration Box (Right) -->
    <g transform="translate(316, 48)">
      <rect x="0" y="0" width="96" height="76" rx="6" fill="{t['surface_alt']}" stroke="{t['border']}" stroke-width="1"/>
      {icon_svg}
    </g>

    <!-- Footer Meta Strip -->
    <line x1="20" y1="138" x2="{w - 20}" y2="138" stroke="{t['grid_strong']}" stroke-width="1"/>
    <text x="20" y="158" class="mono" font-size="9.5" letter-spacing="0.8" fill="{t['ink_muted']}">{meta}</text>
    <text x="{w - 20}" y="158" text-anchor="end" class="mono" font-size="9.5" font-weight="600" letter-spacing="0.8" fill="{t['accent']}">VIEW REPO →</text>

    <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10" fill="none" stroke="{t['border']}" stroke-width="1"/>
  </g>
</svg>
'''


def build_cards(t: dict, mode: str) -> dict[str, str]:
    cards = {}

    # Card 1: GlazeClip (Liquid Glass Clipboard)
    icon1 = f'''
      <rect x="16" y="24" width="44" height="34" rx="6" fill="{t['glass_fill']}" stroke="{t['ink_muted']}" stroke-width="1"/>
      <rect x="26" y="16" width="44" height="34" rx="6" fill="{t['glass_fill']}" stroke="{t['glass_stroke']}" stroke-width="1.2"/>
      <rect x="36" y="10" width="44" height="34" rx="6" fill="{t['accent_soft']}" stroke="{t['accent']}" stroke-width="1.4" class="glass-float"/>
      <line x1="44" y1="22" x2="70" y2="22" stroke="{t['accent']}" stroke-width="1.5" stroke-linecap="round" class="glass-float"/>
      <line x1="44" y1="30" x2="62" y2="30" stroke="{t['ink_muted']}" stroke-width="1.5" stroke-linecap="round" class="glass-float"/>
    '''
    css1 = '''
      .glass-float { animation: floatGlass 3.6s ease-in-out infinite; }
      @keyframes floatGlass {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-3px); }
      }
    '''
    cards["card-1"] = build_project_card(
        t, mode, "01", "GlazeClip", "RUST · NATIVE",
        "Native Liquid Glass clipboard manager",
        "built for macOS &amp; Windows speed.",
        "DESKTOP · LIQUID GLASS · NATIVE UI",
        icon1, css1,
    )

    # Card 2: Switchyard Studio (Agent Control Plane)
    icon2 = f'''
      <line x1="24" y1="38" x2="72" y2="20" stroke="{t['border']}" stroke-width="1.2"/>
      <line x1="24" y1="38" x2="72" y2="38" stroke="{t['accent']}" stroke-width="1.2" stroke-opacity="0.7"/>
      <line x1="24" y1="38" x2="72" y2="56" stroke="{t['border']}" stroke-width="1.2"/>
      <circle cx="24" cy="38" r="6" fill="{t['surface']}" stroke="{t['accent']}" stroke-width="1.6"/>
      <circle cx="72" cy="20" r="4.5" fill="{t['surface']}" stroke="{t['ink_muted']}" stroke-width="1.4"/>
      <circle cx="72" cy="38" r="4.5" fill="{t['accent_soft']}" stroke="{t['accent']}" stroke-width="1.4"/>
      <circle cx="72" cy="56" r="4.5" fill="{t['surface']}" stroke="{t['ink_muted']}" stroke-width="1.4"/>
      <circle cx="24" cy="38" r="2.5" fill="{t['accent']}" class="dispatch-dot"/>
    '''
    css2 = '''
      .dispatch-dot { animation: dispatchPulse 2.4s cubic-bezier(0.22, 1, 0.36, 1) infinite; }
      @keyframes dispatchPulse {
        0% { transform: translateX(0px); opacity: 0; }
        15% { opacity: 1; }
        80% { transform: translateX(48px); opacity: 1; }
        100% { transform: translateX(48px); opacity: 0; }
      }
    '''
    cards["card-2"] = build_project_card(
        t, mode, "02", "Switchyard Studio", "TYPESCRIPT · AGENTS",
        "Control plane &amp; studio UI for managing",
        "coding agents, tasks &amp; workspace runs.",
        "ORCHESTRATION · STUDIO UI · WORKTREES",
        icon2, css2,
    )

    # Card 3: Social Vault (Go + Vite + FTS5 + MCP)
    icon3 = f'''
      <rect x="16" y="14" width="64" height="12" rx="3" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1"/>
      <rect x="16" y="32" width="64" height="12" rx="3" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1"/>
      <rect x="16" y="50" width="64" height="12" rx="3" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1"/>
      <rect x="22" y="18" width="28" height="4" rx="2" fill="{t['ink_muted']}" opacity="0.5"/>
      <rect x="22" y="36" width="42" height="4" rx="2" fill="{t['accent']}" opacity="0.8"/>
      <rect x="22" y="54" width="34" height="4" rx="2" fill="{t['ink_muted']}" opacity="0.5"/>
      <line x1="12" y1="12" x2="84" y2="12" stroke="{t['accent']}" stroke-width="1.5" class="vault-scan"/>
    '''
    css3 = '''
      .vault-scan { animation: scanVault 3.4s ease-in-out infinite; }
      @keyframes scanVault {
        0%, 100% { transform: translateY(0px); opacity: 0.9; }
        50% { transform: translateY(52px); opacity: 0.9; }
      }
    '''
    cards["card-3"] = build_project_card(
        t, mode, "03", "Social Vault", "GO · VITE · MCP",
        "Single-binary bookmark vault with FTS5",
        "search, MCP server &amp; browser extension.",
        "GO BINARY · FTS5 · BROWSER EXTENSION",
        icon3, css3,
    )

    # Card 4: IDX Orderbook Analysis (Quant / Depth Bars)
    icon4 = f'''
      <line x1="14" y1="62" x2="82" y2="62" stroke="{t['border']}" stroke-width="1"/>
      <rect x="18" y="38" width="10" height="24" rx="1.5" fill="{t['ink_muted']}" opacity="0.45"/>
      <rect x="32" y="28" width="10" height="34" rx="1.5" fill="{t['ink_muted']}" opacity="0.65"/>
      <rect x="46" y="16" width="10" height="46" rx="1.5" fill="{t['accent']}" class="bar-wall"/>
      <rect x="60" y="34" width="10" height="28" rx="1.5" fill="{t['ink_muted']}" opacity="0.55"/>
      <rect x="74" y="44" width="10" height="18" rx="1.5" fill="{t['ink_muted']}" opacity="0.4"/>
      <line x1="14" y1="22" x2="82" y2="22" stroke="{t['accent']}" stroke-width="1" stroke-dasharray="2 2"/>
    '''
    css4 = '''
      .bar-wall { animation: wallPulse 2.6s ease-in-out infinite; transform-origin: 51px 62px; }
      @keyframes wallPulse {
        0%, 100% { transform: scaleY(1); opacity: 1; }
        50% { transform: scaleY(0.76); opacity: 0.72; }
      }
    '''
    cards["card-4"] = build_project_card(
        t, mode, "04", "IDX Orderbook Analyzer", "PYTHON · QUANT",
        "Multi-snapshot orderbook delta, wall",
        "detection &amp; screening for IHSG trading.",
        "ORDERBOOK DELTA · WALL DETECTION · IHSG",
        icon4, css4,
    )

    return cards


def build_stack(t: dict, mode: str) -> str:
    w, h = 880, 178
    cols = [
        ("01 · INTERFACE", ["React / Next.js", "TypeScript", "Tailwind CSS", "Semantic HTML &amp; CSS"]),
        ("02 · MOTION &amp; UI", ["GSAP / ScrollTrigger", "Motion &amp; Springs", "SVG &amp; Micro-Interactions", "Radix / shadcn"]),
        ("03 · SYSTEMS", ["Rust", "Go", "Vite / Node.js", "GraphQL / SQLite"]),
        ("04 · DESIGN CRAFT", ["Figma", "Design Systems", "Design Tokens", "WCAG 2.2 AA"]),
    ]
    col_w = w / 4
    col_blocks = []
    for i, (heading, items) in enumerate(cols):
        x0 = i * col_w
        divider = (
            f'<line x1="{x0:.1f}" y1="34" x2="{x0:.1f}" y2="{h}" stroke="{t["border"]}" stroke-width="1"/>'
            if i > 0
            else ""
        )
        rows = []
        for j, item in enumerate(items):
            y = 84 + j * 22
            dot_color = t["accent"] if j == 0 else t["ink_muted"]
            dot_cls = ' class="tick-pulse"' if j == 0 else ""
            rows.append(
                f'<circle cx="{x0 + 24:.1f}" cy="{y - 3.5}" r="2.2" fill="{dot_color}"{dot_cls}/>'
                f'<text x="{x0 + 36:.1f}" y="{y}" class="sans" font-size="12.5" font-weight="{600 if j == 0 else 400}" fill="{t["ink"] if j == 0 else t["ink_sec"]}">{item}</text>'
            )
        col_blocks.append(
            f"""{divider}
    <text x="{x0 + 22:.1f}" y="60" class="mono" font-size="9.5" font-weight="600" letter-spacing="1.1" fill="{t['accent']}">{heading}</text>
    {"".join(rows)}"""
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Toolchain &amp; Stack Matrix">
  <defs>
    <clipPath id="stack-clip-{mode}">
      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10"/>
    </clipPath>
  </defs>
  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; }}
    .tick-pulse {{ animation: pulseTick 2.8s ease-in-out infinite; }}
    @keyframes pulseTick {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.35; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      * {{ animation: none !important; }}
    }}
  </style>
  <g clip-path="url(#stack-clip-{mode})">
    <rect x="0" y="0" width="{w}" height="{h}" fill="{t['surface']}"/>
    <rect x="0" y="0" width="{w}" height="34" fill="{t['surface_alt']}"/>
    <line x1="0" y1="34" x2="{w}" y2="34" stroke="{t['border']}" stroke-width="1"/>
    <text x="24" y="21" class="mono" font-size="10" font-weight="600" letter-spacing="1.2" fill="{t['ink']}">DWG-05 // TOOLCHAIN MATRIX</text>
    <text x="856" y="21" text-anchor="end" class="mono" font-size="9.5" letter-spacing="1.1" fill="{t['ink_muted']}">DAILY INSTRUMENTS &amp; STACK</text>
    {"".join(col_blocks)}
    <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10" fill="none" stroke="{t['border']}" stroke-width="1"/>
  </g>
</svg>
'''


def build_footer(t: dict, mode: str) -> str:
    w, h = 880, 64
    ticks = []
    for x in range(16, w - 12, 8):
        major = (x - 16) % 40 == 0
        th = 10 if major else 5
        color = t["border"] if major else t["grid_strong"]
        ticks.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{th}" stroke="{color}" stroke-width="1"/>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Colophon — Designed and engineered by Aditya Himawan">
  <defs>
    <clipPath id="footer-clip-{mode}">
      <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10"/>
    </clipPath>
  </defs>
  <style>
    .mono {{ font-family: {FONT_MONO}; }}
    .ruler-cursor {{ animation: slideCursor 11s ease-in-out infinite; }}
    @keyframes slideCursor {{
      0%, 100% {{ transform: translateX(0px); }}
      50% {{ transform: translateX(820px); }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      * {{ animation: none !important; }}
    }}
  </style>
  <g clip-path="url(#footer-clip-{mode})">
    <rect x="0" y="0" width="{w}" height="{h}" fill="{t['surface_alt']}"/>
    {"".join(ticks)}
    <rect x="24" y="0" width="12" height="10" fill="{t['accent']}" class="ruler-cursor"/>
    <text x="24" y="42" class="mono" font-size="10" font-weight="600" letter-spacing="1.2" fill="{t['ink']}">ADITYA HIMAWAN // FRONTEND &amp; DESIGN ENGINEER</text>
    <text x="856" y="42" text-anchor="end" class="mono" font-size="9.5" letter-spacing="1.1" fill="{t['ink_muted']}">END OF SPEC · JAKARTA, ID</text>
    <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10" fill="none" stroke="{t['border']}" stroke-width="1"/>
  </g>
</svg>
'''


def main() -> None:
    for mode, theme in THEMES.items():
        (ASSETS / f"hero-{mode}.svg").write_text(build_hero(theme, mode), encoding="utf-8")
        (ASSETS / f"craft-{mode}.svg").write_text(build_craft(theme, mode), encoding="utf-8")
        for name, svg in build_cards(theme, mode).items():
            (ASSETS / f"{name}-{mode}.svg").write_text(svg, encoding="utf-8")
        (ASSETS / f"stack-{mode}.svg").write_text(build_stack(theme, mode), encoding="utf-8")
        (ASSETS / f"footer-{mode}.svg").write_text(build_footer(theme, mode), encoding="utf-8")
    print(f"Generated static animated SVG plates in {ASSETS}")


if __name__ == "__main__":
    main()
