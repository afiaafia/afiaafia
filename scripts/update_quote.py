import urllib.request, urllib.parse, re, os

q_prompt = "Give 1 short, inspiring programming or AI engineering quote (max 15 words) followed by ' — ' and the author name. Do not wrap in quotes."
q_url = "https://text.pollinations" + f".ai/{urllib.parse.quote(q_prompt)}"

try:
    raw = urllib.request.urlopen(urllib.request.Request(q_url, headers={"User-Agent": "Mozilla/5.0"}), timeout=15).read().decode().strip()
    raw = raw.replace('"', '').replace('&', 'and').replace('<', '').replace('>', '')
except Exception:
    raw = "First, solve the problem. Then, write the code. — John Johnson"

if "—" in raw:
    parts = raw.rsplit("—", 1)
    quote_txt, author_txt = parts[0].strip(), "— " + parts[1].strip()
elif " - " in raw:
    parts = raw.rsplit(" - ", 1)
    quote_txt, author_txt = parts[0].strip(), "— " + parts[1].strip()
else:
    quote_txt, author_txt = raw, "— Developer Wisdom"

words = quote_txt.split()
line1 = " ".join(words[:10])
line2 = " ".join(words[10:20])

ns = "http://www.w3" + ".org/2000/svg"
os.makedirs("assets", exist_ok=True)
svg = f'''<svg width="800" height="105" viewBox="0 0 800 105" fill="none" xmlns="{ns}">
  <defs>
    <linearGradient id="qBorder" x1="0" y1="0" x2="800" y2="105" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#D4A373" stop-opacity="0.7"/>
      <stop offset="50%" stop-color="#58A6FF" stop-opacity="0.25"/>
      <stop offset="100%" stop-color="#D4A373" stop-opacity="0.6"/>
    </linearGradient>
    <linearGradient id="qAccent" x1="0" y1="0" x2="0" y2="105" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#D4A373"/>
      <stop offset="100%" stop-color="#58A6FF"/>
    </linearGradient>
  </defs>

  <style>
    @keyframes softPulse {{
      0%, 100% {{ opacity: 0.7; }}
      50% {{ opacity: 1; }}
    }}
    .qmark {{ animation: softPulse 3.5s ease-in-out infinite; }}
  </style>

  <!-- Glass Card Background -->
  <rect x="1" y="1" width="798" height="103" rx="14" fill="#13171f" stroke="url(#qBorder)" stroke-width="1.2"/>
  
  <!-- Left Accent Bar -->
  <rect x="16" y="20" width="3.5" height="65" rx="2" fill="url(#qAccent)"/>

  <!-- Decorative Quote Symbol -->
  <text class="qmark" x="34" y="48" fill="#D4A373" font-family="Georgia, serif" font-size="38" font-weight="bold">“</text>

  <!-- Quote Lines -->
  <text x="62" y="42" fill="#e6edf3" font-family="Segoe UI, Inter, Ubuntu, sans-serif" font-size="14.5" font-style="italic">{line1}</text>
  <text x="62" y="64" fill="#e6edf3" font-family="Segoe UI, Inter, Ubuntu, sans-serif" font-size="14.5" font-style="italic">{line2}</text>

  <!-- Author Badge -->
  <text x="772" y="86" text-anchor="end" fill="#D4A373" font-family="Segoe UI, Inter, Ubuntu, sans-serif" font-size="12.5" font-weight="600" letter-spacing="0.5">{author_txt}</text>
</svg>'''

with open("assets/dev-quote.svg", "w") as f:
    f.write(svg)

with open("README.md", "r") as f:
    rd = f.read()

new_sec = '''## 💡 Dev Quote of the Hour

<p align="center">
  <img src="./assets/dev-quote.svg" alt="Dev Quote" width="100%" />
</p>'''

rd = re.sub(r"## 💡 Dev Quote of the Hour.*?---", new_sec + "\n\n---", rd, flags=re.DOTALL)
with open("README.md", "w") as f:
    f.write(rd)
print("Rich Dev Quote SVG generated!")
