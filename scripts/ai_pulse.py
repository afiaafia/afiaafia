import urllib.request, urllib.parse, json, re, os

user = "afiaafia"
gh_url = "https://api.github" + f".com/users/{user}/events/public?per_page=10"
req = urllib.request.Request(gh_url, headers={"User-Agent": "Mozilla/5.0"})
events = json.loads(urllib.request.urlopen(req).read().decode())

summary_items = [f"{e['type'].replace('Event', '')} on {e['repo']['name'].split('/')[-1]}" for e in events[:6]]
activity_str = ", ".join(summary_items) if summary_items else "Building full-stack web apps"

prompt = f"Write a friendly, crisp 1-sentence status (max 18 words) as Afia's AI companion based on: [{activity_str}]. No quotes, no emojis."
encoded_prompt = urllib.parse.quote(prompt)
ai_url = "https://text.pollinations" + f".ai/{encoded_prompt}"

try:
    ai_req = urllib.request.Request(ai_url, headers={"User-Agent": "Mozilla/5.0"})
    msg = urllib.request.urlopen(ai_req, timeout=20).read().decode().strip().replace('"', '').replace('&', 'and').replace('<', '').replace('>', '')
except Exception:
    msg = "Afia is actively crafting full-stack apps with Next.js, TypeScript, and AI!"

words = msg.split()
line1 = " ".join(words[:9])
line2 = " ".join(words[9:19])

os.makedirs("assets", exist_ok=True)
svg = f'''<svg width="800" height="130" viewBox="0 0 800 130" fill="none" xmlns="http://www.w3.org/2000/svg">
  <style>
    @keyframes float {{
      0%, 100% {{ transform: translateY(0px); }}
      50% {{ transform: translateY(-7px); }}
    }}
    @keyframes blink {{
      0%, 92%, 100% {{ transform: scaleY(1); }}
      95% {{ transform: scaleY(0.1); }}
    }}
    @keyframes pulse {{
      0%, 100% {{ opacity: 0.4; }}
      50% {{ opacity: 1; }}
    }}
    .bot {{ animation: float 3s ease-in-out infinite; }}
    .eye {{ animation: blink 4s infinite; transform-origin: center 58px; }}
    .antenna-glow {{ animation: pulse 1.5s infinite; }}
  </style>

  <!-- Chat Bubble -->
  <rect x="125" y="18" width="655" height="94" rx="16" fill="#161b22" stroke="#D4A373" stroke-width="1.5"/>
  <polygon points="125,55 110,65 125,75" fill="#161b22" stroke="#D4A373" stroke-width="1.5"/>
  <line x1="125" y1="56" x2="125" y2="74" stroke="#161b22" stroke-width="2.5"/>

  <text x="148" y="44" fill="#D4A373" font-family="Segoe UI, Ubuntu, sans-serif" font-size="13" font-weight="bold">● AFIA'S AI COMPANION • LIVE STATUS</text>
  <text x="148" y="70" fill="#e6edf3" font-family="Segoe UI, Ubuntu, sans-serif" font-size="14">{line1}</text>
  <text x="148" y="92" fill="#e6edf3" font-family="Segoe UI, Ubuntu, sans-serif" font-size="14">{line2}</text>

  <!-- Floating AI Bot -->
  <g class="bot">
    <!-- Shadow -->
    <ellipse cx="62" cy="116" rx="22" ry="4" fill="#000000" opacity="0.35"/>
    <!-- Antenna -->
    <line x1="62" y1="22" x2="62" y2="34" stroke="#D4A373" stroke-width="3" stroke-linecap="round"/>
    <circle class="antenna-glow" cx="62" cy="18" r="5" fill="#58A6FF"/>
    <!-- Ears -->
    <rect x="24" y="50" width="6" height="18" rx="3" fill="#D4A373"/>
    <rect x="94" y="50" width="6" height="18" rx="3" fill="#D4A373"/>
    <!-- Head -->
    <rect x="30" y="34" width="64" height="50" rx="18" fill="#1f242c" stroke="#D4A373" stroke-width="2.5"/>
    <!-- Visor -->
    <rect x="38" y="44" width="48" height="28" rx="10" fill="#0d1117"/>
    <!-- Eyes -->
    <circle class="eye" cx="51" cy="58" r="5" fill="#58A6FF"/>
    <circle class="eye" cx="73" cy="58" r="5" fill="#58A6FF"/>
    <!-- Smile -->
    <path d="M 56 66 Q 62 71 68 66" stroke="#58A6FF" stroke-width="2" fill="none" stroke-linecap="round"/>
    <!-- Floating Body -->
    <path d="M 44 88 Q 62 84 80 88 L 75 104 Q 62 108 49 104 Z" fill="#1f242c" stroke="#D4A373" stroke-width="2"/>
  </g>
</svg>'''

with open("assets/ai-bot.svg", "w") as f:
    f.write(svg)

with open("README.md", "r") as f:
    readme = f.read()

new_block = '<!-- AI-PULSE-START -->\n<p align="center">\n  <img src="./assets/ai-bot.svg" alt="Afia AI Companion" width="100%" />\n</p>\n<!-- AI-PULSE-END -->'
readme = re.sub(r"<!-- AI-PULSE-START -->.*?<!-- AI-PULSE-END -->", new_block, readme, flags=re.DOTALL)

with open("README.md", "w") as f:
    f.write(readme)
print("Floating AI Bot generated!")
