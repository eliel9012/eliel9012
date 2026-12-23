#!/usr/bin/env python3
"""Draws the header and the project cards of the profile README.
Run from the repository root: python3 assets/build_cards.py"""
from html import escape
from pathlib import Path

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
LANG = {"Swift": "#f05138", "Python": "#3572a5", "C": "#555555", "C++": "#f34b7d", "Shell": "#89e051"}

# name, title, language, tag, two lines of text
CARDS = [
    ("jarvis", "Jarvis", "Swift", "Local AI",
     "Voice assistant for macOS that runs entirely on", "the machine: Whisper, Qwen, Kokoro, RAG and MCP."),
    ("opensky", "OpenSky Franca coverage", "Python", "Data",
     "36.5 million ADS-B positions from a volunteer", "receiver, with figures anyone can reproduce."),
    ("ptolemy-nt", "Windows NT 4.0 on Ptolemy", "C", "Emulation",
     "Windows NT 4.0 for PowerPC with new drivers", "for USB input, network, sound and video."),
    ("meulab-vision", "MeuLab Vision", "Swift", "visionOS",
     "Live 3D air traffic radar for Apple Vision Pro,", "fed by a real ADS-B receiver."),
    ("m5-retro-tv", "M5Retro-TV", "C++", "Firmware",
     "NTSC composite video on a real CRT from an", "M5Stack Core2: radar, video player, weather."),
    ("tab5-agc", "Apollo Guidance Computer", "C", "Firmware",
     "The Apollo 11 guidance computer with a touch", "DSKY on the M5Stack Tab5."),
]

STYLE = f"""
  .bg {{ fill: #ffffff; stroke: #d0d7de; }}
  .t {{ fill: #0969da; font: 600 17px {FONT}; }}
  .d {{ fill: #57606a; font: 13px {FONT}; }}
  .m {{ fill: #57606a; font: 12px {FONT}; }}
  .tagbg {{ fill: #ddf4ff; }}
  .tag {{ fill: #0969da; font: 600 11px {FONT}; }}
  @media (prefers-color-scheme: dark) {{
    .bg {{ fill: #0d1117; stroke: #30363d; }}
    .t {{ fill: #58a6ff; }}
    .d, .m {{ fill: #8b949e; }}
    .tagbg {{ fill: #121d2f; }}
    .tag {{ fill: #58a6ff; }}
  }}"""


def card(name, title, lang, tag, l1, l2):
    tw = 14 + 6.6 * len(tag)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="400" height="124" viewBox="0 0 400 124" role="img" aria-labelledby="t d">
  <title id="t">{escape(title)}</title>
  <desc id="d">{escape(l1 + ' ' + l2)}</desc>
  <style>{STYLE}
  </style>
  <rect class="bg" x="0.5" y="0.5" width="399" height="123" rx="10"/>
  <text class="t" x="20" y="33">{escape(title)}</text>
  <rect class="tagbg" x="{380 - tw:.0f}" y="17" width="{tw:.0f}" height="22" rx="11"/>
  <text class="tag" x="{380 - tw / 2:.0f}" y="32" text-anchor="middle">{escape(tag)}</text>
  <text class="d" x="20" y="60">{escape(l1)}</text>
  <text class="d" x="20" y="79">{escape(l2)}</text>
  <circle cx="25" cy="102" r="5" fill="{LANG[lang]}"/>
  <text class="m" x="36" y="106">{escape(lang)}</text>
</svg>
"""


def header():
    rings = "".join(f'<circle cx="730" cy="95" r="{r}" fill="none" stroke="#2f81f7" stroke-opacity="{o}"/>'
                    for r, o in ((34, .55), (68, .38), (102, .24), (136, .13)))
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="#7ee787"/>' for x, y in ((766, 62), (688, 128), (802, 118), (716, 44)))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="860" height="190" viewBox="0 0 860 190" role="img" aria-labelledby="t d">
  <title id="t">Eliel Felipe Junior</title>
  <desc id="d">Lawyer and developer: local AI, data pipelines, aviation data and retro computing.</desc>
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0d1117"/><stop offset="1" stop-color="#161f31"/>
    </linearGradient>
    <clipPath id="c"><rect width="860" height="190" rx="14"/></clipPath>
  </defs>
  <g clip-path="url(#c)">
    <rect width="860" height="190" fill="url(#g)"/>
    {rings}
    <line x1="730" y1="95" x2="826" y2="-1" stroke="#2f81f7" stroke-opacity=".7" stroke-width="1.5"/>
    <circle cx="730" cy="95" r="3" fill="#2f81f7"/>
    {dots}
  </g>
  <rect x="0.5" y="0.5" width="859" height="189" rx="14" fill="none" stroke="#30363d"/>
  <text x="44" y="60" fill="#7ee787" font-family="{MONO}" font-size="13">~/meulab $</text>
  <text x="44" y="104" fill="#f0f6fc" font-family="{FONT}" font-size="36" font-weight="700">Eliel Felipe Junior</text>
  <text x="44" y="136" fill="#9da7b3" font-family="{FONT}" font-size="16">Lawyer and developer. Local AI, data with provenance, aviation and retro computing.</text>
  <text x="44" y="162" fill="#6e7681" font-family="{MONO}" font-size="12">Franca, Brazil</text>
</svg>
"""


root = Path(__file__).resolve().parent
(root / "header.svg").write_text(header())
for c in CARDS:
    (root / "cards" / f"{c[0]}.svg").write_text(card(*c))
print(len(CARDS), "cards")
