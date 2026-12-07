"""Inline SVG illustrations styled to match the bright blue/teal card UI."""


def hero_svg() -> str:
    return """
<svg viewBox="0 0 420 340" width="100%" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <radialGradient id="heroGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#93C5FD" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#E0F2FE" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="flaskGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="65%" stop-color="#DBEAFE"/>
      <stop offset="100%" stop-color="#93C5FD"/>
    </linearGradient>
    <linearGradient id="liquidGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#2DD4BF"/>
      <stop offset="100%" stop-color="#0284C7"/>
    </linearGradient>
    <linearGradient id="orbitGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#2563EB"/>
      <stop offset="100%" stop-color="#14B8A6"/>
    </linearGradient>
    <filter id="softShadow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="10" stdDeviation="10" flood-color="#1E3A8A" flood-opacity="0.14"/>
    </filter>
  </defs>

  <!-- Soft radial glow -->
  <circle cx="215" cy="175" r="145" fill="url(#heroGlow)"/>
  <ellipse cx="215" cy="300" rx="85" ry="12" fill="#BFDBFE" opacity="0.55"/>

  <!-- Floating droplets & bubbles -->
  <circle cx="95" cy="115" r="10" fill="#BAE6FD" opacity="0.85"/>
  <circle cx="338" cy="128" r="8" fill="#99F6E4" opacity="0.85"/>
  <circle cx="322" cy="250" r="12" fill="#BFDBFE" opacity="0.75"/>
  <circle cx="110" cy="245" r="7" fill="#A5F3FC" opacity="0.85"/>

  <!-- Floating top-left atom badge -->
  <g transform="translate(65,58)" filter="url(#softShadow)">
    <rect x="0" y="0" width="64" height="64" rx="18" fill="#FFFFFF" stroke="#DBEAFE" stroke-width="2"/>
    <ellipse cx="32" cy="32" rx="19" ry="8" fill="none" stroke="#2563EB" stroke-width="2.2" transform="rotate(30 32 32)"/>
    <ellipse cx="32" cy="32" rx="19" ry="8" fill="none" stroke="#14B8A6" stroke-width="2.2" transform="rotate(-30 32 32)"/>
    <circle cx="32" cy="32" r="4.5" fill="#1E3A8A"/>
  </g>

  <!-- Floating top-right formula badge -->
  <g transform="translate(295,52)" filter="url(#softShadow)">
    <rect x="0" y="0" width="76" height="54" rx="16" fill="#FFFFFF" stroke="#CCFBF1" stroke-width="2"/>
    <text x="38" y="25" text-anchor="middle" font-family="Segoe UI, sans-serif" font-weight="800" font-size="13" fill="#0F172A">F = m·a</text>
    <text x="38" y="42" text-anchor="middle" font-family="Segoe UI, sans-serif" font-weight="700" font-size="12" fill="#0D9488">V = I·R</text>
  </g>

  <!-- Floating bottom-left magnifying lens -->
  <g transform="translate(56,195)" filter="url(#softShadow)">
    <circle cx="28" cy="28" r="24" fill="#FFFFFF" stroke="#93C5FD" stroke-width="3"/>
    <circle cx="28" cy="28" r="15" fill="#E0F2FE"/>
    <line x1="45" y1="45" x2="62" y2="62" stroke="#1D4ED8" stroke-width="7" stroke-linecap="round"/>
  </g>

  <!-- Floating bottom-right ruler/volt badge -->
  <g transform="translate(298,185)" filter="url(#softShadow)">
    <rect x="0" y="0" width="68" height="64" rx="18" fill="#FFFFFF" stroke="#DBEAFE" stroke-width="2"/>
    <path d="M18 40 L28 20 L35 34 L43 18 L51 40" fill="none" stroke="#14B8A6" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>
    <circle cx="51" cy="40" r="3.5" fill="#2563EB"/>
  </g>

  <!-- Center friendly science flask mascot -->
  <g filter="url(#softShadow)">
    <!-- Flask neck & rim -->
    <rect x="182" y="76" width="66" height="18" rx="9" fill="#FFFFFF" stroke="#93C5FD" stroke-width="3"/>
    <path d="M192 94 L192 142 L134 242 C126 256 136 274 152 274 L278 274 C294 274 304 256 296 242 L238 142 L238 94 Z"
          fill="url(#flaskGrad)" stroke="#93C5FD" stroke-width="3.5" stroke-linejoin="round"/>
    <!-- Inner teal liquid -->
    <path d="M158 208 Q186 196 215 208 T272 208 L290 240 C295 251 287 264 275 264 L155 264 C143 264 135 251 140 240 Z"
          fill="url(#liquidGrad)" opacity="0.9"/>
    <!-- Highlight shine -->
    <path d="M188 152 L152 222" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" opacity="0.75"/>
    <!-- Cute happy face -->
    <path d="M186 168 Q194 159 202 168" fill="none" stroke="#1E3A8A" stroke-width="4" stroke-linecap="round"/>
    <path d="M228 168 Q236 159 244 168" fill="none" stroke="#1E3A8A" stroke-width="4" stroke-linecap="round"/>
    <path d="M201 182 Q215 196 229 182" fill="none" stroke="#1E3A8A" stroke-width="4" stroke-linecap="round"/>
    <!-- Orbit ring around flask -->
    <ellipse cx="215" cy="186" rx="108" ry="30" fill="none" stroke="url(#orbitGrad)" stroke-width="3" stroke-dasharray="8 7" opacity="0.65" transform="rotate(-14 215 186)"/>
    <!-- Bubbles in liquid -->
    <circle cx="185" cy="238" r="5" fill="#FFFFFF" opacity="0.65"/>
    <circle cx="235" cy="228" r="7" fill="#FFFFFF" opacity="0.55"/>
    <circle cx="212" cy="248" r="4" fill="#FFFFFF" opacity="0.7"/>
  </g>
</svg>
"""


def topic_card_svg(lesson_key: str) -> str:
    """Crisp circular/emblem SVG for topic cards and diagnostic side panels."""
    if lesson_key == "newton":
        return """
<svg viewBox="0 0 180 140" width="100%" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="nCart" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#3B82F6"/>
      <stop offset="100%" stop-color="#1D4ED8"/>
    </linearGradient>
  </defs>
  <ellipse cx="90" cy="118" rx="64" ry="10" fill="#DBEAFE"/>
  <!-- Force arrow -->
  <path d="M18 68 L56 68" stroke="#14B8A6" stroke-width="6" stroke-linecap="round"/>
  <polygon points="66,68 50,58 50,78" fill="#14B8A6"/>
  <!-- Mass block / cart -->
  <rect x="68" y="42" width="70" height="52" rx="12" fill="url(#nCart)" stroke="#FFFFFF" stroke-width="3"/>
  <text x="103" y="74" text-anchor="middle" font-family="Segoe UI, sans-serif" font-weight="800" font-size="18" fill="#FFFFFF">m</text>
  <!-- Wheels -->
  <circle cx="84" cy="102" r="10" fill="#1E293B" stroke="#FFFFFF" stroke-width="2.5"/>
  <circle cx="122" cy="102" r="10" fill="#1E293B" stroke="#FFFFFF" stroke-width="2.5"/>
  <!-- Acceleration lines -->
  <line x1="145" y1="54" x2="164" y2="54" stroke="#60A5FA" stroke-width="3.5" stroke-linecap="round"/>
  <line x1="145" y1="68" x2="170" y2="68" stroke="#2563EB" stroke-width="3.5" stroke-linecap="round"/>
  <line x1="145" y1="82" x2="160" y2="82" stroke="#93C5FD" stroke-width="3.5" stroke-linecap="round"/>
</svg>
"""
    if lesson_key == "ohm":
        return """
<svg viewBox="0 0 180 140" width="100%" xmlns="http://www.w3.org/2000/svg">
  <ellipse cx="90" cy="120" rx="60" ry="9" fill="#DBEAFE"/>
  <!-- Circuit loop -->
  <rect x="34" y="34" width="112" height="72" rx="16" fill="none" stroke="#1E3A8A" stroke-width="4.5"/>
  <!-- Battery on left -->
  <rect x="22" y="54" width="24" height="32" rx="6" fill="#FFFFFF"/>
  <line x1="20" y1="64" x2="48" y2="64" stroke="#2563EB" stroke-width="4.5" stroke-linecap="round"/>
  <line x1="26" y1="76" x2="42" y2="76" stroke="#14B8A6" stroke-width="4.5" stroke-linecap="round"/>
  <!-- Resistor zigzag on top -->
  <rect x="64" y="22" width="52" height="24" rx="8" fill="#EFF6FF"/>
  <polyline points="66,34 73,25 81,43 89,25 97,43 105,25 113,34" fill="none" stroke="#0284C7" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <!-- Center glowing badge -->
  <circle cx="90" cy="74" r="21" fill="#14B8A6" stroke="#FFFFFF" stroke-width="3"/>
  <text x="90" y="81" text-anchor="middle" font-family="Segoe UI, sans-serif" font-weight="800" font-size="16" fill="#FFFFFF">V=IR</text>
</svg>
"""
    if lesson_key == "chem_eq":
        return """
<svg viewBox="0 0 180 140" width="100%" xmlns="http://www.w3.org/2000/svg">
  <ellipse cx="90" cy="120" rx="60" ry="9" fill="#CCFBF1"/>
  <!-- Left reactant flask -->
  <path d="M40 36 L40 54 L24 94 C21 101 26 108 34 108 L62 108 C70 108 75 101 72 94 L56 54 L56 36 Z"
        fill="#EFF6FF" stroke="#2563EB" stroke-width="3"/>
  <path d="M31 82 L65 82 L71 95 C73 100 69 105 63 105 L33 105 C27 105 23 100 25 95 Z" fill="#3B82F6"/>
  <!-- Arrow -->
  <path d="M80 74 L100 74" stroke="#0F172A" stroke-width="4" stroke-linecap="round"/>
  <polygon points="107,74 96,67 96,81" fill="#0F172A"/>
  <!-- Right product flask -->
  <path d="M124 30 L124 52 L106 94 C103 101 108 108 116 108 L148 108 C156 108 161 101 158 94 L140 52 L140 30 Z"
        fill="#F0FDFA" stroke="#0D9488" stroke-width="3"/>
  <path d="M114 78 L150 78 L157 95 C159 100 155 105 149 105 L115 105 C109 105 105 100 107 95 Z" fill="#14B8A6"/>
  <circle cx="132" cy="92" r="4" fill="#FFFFFF" opacity="0.8"/>
  <circle cx="140" cy="64" r="3" fill="#2DD4BF"/>
</svg>
"""
    if lesson_key == "mole":
        return """
<svg viewBox="0 0 180 140" width="100%" xmlns="http://www.w3.org/2000/svg">
  <ellipse cx="90" cy="120" rx="60" ry="9" fill="#DBEAFE"/>
  <!-- Molecule cluster -->
  <line x1="65" y1="68" x2="95" y2="48" stroke="#64748B" stroke-width="4"/>
  <line x1="95" y1="48" x2="122" y2="74" stroke="#64748B" stroke-width="4"/>
  <line x1="65" y1="68" x2="100" y2="92" stroke="#64748B" stroke-width="4"/>
  <circle cx="95" cy="48" r="18" fill="#0284C7" stroke="#FFFFFF" stroke-width="3"/>
  <circle cx="62" cy="70" r="14" fill="#14B8A6" stroke="#FFFFFF" stroke-width="3"/>
  <circle cx="122" cy="74" r="15" fill="#2563EB" stroke="#FFFFFF" stroke-width="3"/>
  <circle cx="98" cy="94" r="12" fill="#38BDF8" stroke="#FFFFFF" stroke-width="3"/>
  <text x="95" y="53" text-anchor="middle" font-family="Segoe UI, sans-serif" font-weight="800" font-size="11" fill="#FFFFFF">mol</text>
</svg>
"""
    # Default: Study tips / recommendations
    return """
<svg viewBox="0 0 180 140" width="100%" xmlns="http://www.w3.org/2000/svg">
  <ellipse cx="90" cy="120" rx="58" ry="9" fill="#CCFBF1"/>
  <rect x="46" y="28" width="88" height="80" rx="14" fill="#FFFFFF" stroke="#0D9488" stroke-width="3.5"/>
  <rect x="62" y="20" width="56" height="16" rx="8" fill="#14B8A6"/>
  <path d="M64 56 L72 64 L86 48" fill="none" stroke="#14B8A6" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
  <line x1="94" y1="56" x2="120" y2="56" stroke="#1E3A8A" stroke-width="4" stroke-linecap="round"/>
  <path d="M64 82 L72 90 L86 74" fill="none" stroke="#2563EB" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
  <line x1="94" y1="82" x2="120" y2="82" stroke="#64748B" stroke-width="4" stroke-linecap="round"/>
</svg>
"""


def tip_icon_svg(icon_name: str) -> str:
    icons = {
        "list": """
<svg viewBox="0 0 64 64" width="52" height="52" xmlns="http://www.w3.org/2000/svg">
  <rect x="12" y="8" width="40" height="48" rx="10" fill="#EFF6FF" stroke="#2563EB" stroke-width="3"/>
  <circle cx="23" cy="24" r="3" fill="#14B8A6"/><line x1="30" y1="24" x2="43" y2="24" stroke="#1E3A8A" stroke-width="3" stroke-linecap="round"/>
  <circle cx="23" cy="34" r="3" fill="#14B8A6"/><line x1="30" y1="34" x2="43" y2="34" stroke="#1E3A8A" stroke-width="3" stroke-linecap="round"/>
  <circle cx="23" cy="44" r="3" fill="#14B8A6"/><line x1="30" y1="44" x2="40" y2="44" stroke="#64748B" stroke-width="3" stroke-linecap="round"/>
</svg>""",
        "ruler": """
<svg viewBox="0 0 64 64" width="52" height="52" xmlns="http://www.w3.org/2000/svg">
  <rect x="10" y="20" width="44" height="24" rx="6" fill="#F0FDFA" stroke="#0D9488" stroke-width="3" transform="rotate(-18 32 32)"/>
  <line x1="20" y1="27" x2="22" y2="34" stroke="#0D9488" stroke-width="2.5" stroke-linecap="round"/>
  <line x1="30" y1="24" x2="32" y2="32" stroke="#0D9488" stroke-width="2.5" stroke-linecap="round"/>
  <line x1="40" y1="21" x2="42" y2="28" stroke="#0D9488" stroke-width="2.5" stroke-linecap="round"/>
</svg>""",
        "flask": """
<svg viewBox="0 0 64 64" width="52" height="52" xmlns="http://www.w3.org/2000/svg">
  <path d="M26 10 L26 24 L14 48 C12 52 15 56 20 56 L44 56 C49 56 52 52 50 48 L38 24 L38 10 Z" fill="#EFF6FF" stroke="#2563EB" stroke-width="3"/>
  <path d="M19 40 L45 40 L49 48 C50 51 48 53 44 53 L20 53 C16 53 14 51 15 48 Z" fill="#14B8A6"/>
</svg>""",
        "calc": """
<svg viewBox="0 0 64 64" width="52" height="52" xmlns="http://www.w3.org/2000/svg">
  <rect x="14" y="8" width="36" height="48" rx="9" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="3"/>
  <rect x="20" y="14" width="24" height="11" rx="3" fill="#BAE6FD"/>
  <circle cx="24" cy="34" r="3" fill="#2563EB"/><circle cx="32" cy="34" r="3" fill="#2563EB"/><circle cx="40" cy="34" r="3" fill="#14B8A6"/>
  <circle cx="24" cy="44" r="3" fill="#2563EB"/><circle cx="32" cy="44" r="3" fill="#2563EB"/><circle cx="40" cy="44" r="3" fill="#14B8A6"/>
</svg>""",
        "bulb": """
<svg viewBox="0 0 64 64" width="52" height="52" xmlns="http://www.w3.org/2000/svg">
  <path d="M32 10 C21 10 15 18 15 27 C15 34 19 38 23 42 L23 47 L41 47 L41 42 C45 38 49 34 49 27 C49 18 43 10 32 10 Z" fill="#FEF9C3" stroke="#0284C7" stroke-width="3"/>
  <rect x="25" y="48" width="14" height="6" rx="3" fill="#14B8A6"/>
</svg>""",
        "check": """
<svg viewBox="0 0 64 64" width="52" height="52" xmlns="http://www.w3.org/2000/svg">
  <circle cx="32" cy="32" r="22" fill="#CCFBF1" stroke="#0D9488" stroke-width="3"/>
  <path d="M22 33 L29 40 L43 24" fill="none" stroke="#0F172A" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
</svg>""",
    }
    return icons.get(icon_name, icons["check"])
