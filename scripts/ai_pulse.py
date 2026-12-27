import urllib.request, urllib.parse, json, re, os

user = "afiaafia"
gh_url = "https://api.github" + f".com/users/{user}/events/public?per_page=10"
req = urllib.request.Request(gh_url, headers={"User-Agent": "Mozilla/5.0"})
events = json.loads(urllib.request.urlopen(req).read().decode())

summary_items = [f"{e['type'].replace('Event', '')} on {e['repo']['name'].split('/')[-1]}" for e in events[:6]]
activity_str = ", ".join(summary_items) if summary_items else "Building full-stack web apps"

prompt = f"Write a sleek, inspiring 1-sentence status (max 15 words) for Afia Mubassira's developer profile based on: [{activity_str}]. No quotes, no emojis."
encoded_prompt = urllib.parse.quote(prompt)
ai_url = "https://text.pollinations" + f".ai/{encoded_prompt}"

try:
    ai_req = urllib.request.Request(ai_url, headers={"User-Agent": "Mozilla/5.0"})
    msg = urllib.request.urlopen(ai_req, timeout=20).read().decode().strip().replace('"', '').replace('&', 'and').replace('<', '').replace('>', '')
except Exception:
    msg = "Crafting full-stack web experiences with Next.js, TypeScript, and AI."

words = msg.split()
line1 = " ".join(words[:10])
line2 = " ".join(words[10:20])

ns = "http://www.w3" + ".org/2000/svg"
os.makedirs("assets", exist_ok=True)
svg = f'''<svg width="800" height="92" viewBox="0 0 800 92" fill="none" xmlns="{ns}">
  <defs>
    <linearGradient id="borderGrad" x1="0" y1="0" x2="800" y2="92" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#D4A373" stop-opacity="0.75"/>
      <stop offset="50%" stop-color="#58A6FF" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="#D4A373" stop-opacity="0.15"/>
    </linearGradient>
    <radialGradient id="orbGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#D4A373" stop-opacity="0.9"/>
      <stop offset="65%" stop-color="#58A6FF" stop-opacity="0.4"/>
      <stop offset="100%" stop-color="#0d1117" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <style>
    @keyframes spin {{
      0% {{ transform: rotate(0deg); }}
      100% {{ transform: rotate(360deg); }}
    }}
    @keyframes breathe {{
      0%, 100% {{ transform: scale(0.88); opacity: 0.75; }}
      50% {{ transform: scale(1.12); opacity: 1; }}
    }}
    @keyframes wave {{
      0%, 100% {{ transform: scaleY(0.35); }}
      50% {{ transform: scaleY(1); }}
    }}
    .ring {{ animation: spin 9s linear infinite; transform-origin: 48px 46px; }}
    .orb {{ animation: breathe 3.2s ease-in-out infinite; transform-origin: 48px 46px; }}
    .b1 {{ animation: wave 1.1s ease-in-out infinite; transform-origin: 742px 24px; }}
    .b2 {{ animation: wave 1.1s ease-in-out 0.2s infinite; transform-origin: 748px 24px; }}
    .b3 {{ animation: wave 1.1s ease-in-out 0.4s infinite; transform-origin: 754px 24px; }}
    .b4 {{ animation: wave 1.1s ease-in-out 0.15s infinite; transform-origin: 760px 24px; }}
  </style>

  <!-- Sleek Glass Card -->
  <rect x="1" y="1" width="798" height="90" rx="14" fill="#13171f" stroke="url(#borderGrad)" stroke-width="1.2"/>

  <!-- Neural Orb -->
  <circle class="orb" cx="48" cy="46" r="24" fill="url(#orbGlow)"/>
  <circle class="ring" cx="48" cy="46" r="18" stroke="#D4A373" stroke-width="1.5" stroke-dasharray="18 8 4 8" fill="none"/>
  <circle cx="48" cy="46" r="6" fill="#f5ebe0"/>

  <!-- Header & Live Pill -->
  <text x="90" y="30" fill="#D4A373" font-family="Segoe UI, Inter, Ubuntu, sans-serif" font-size="11.5" font-weight="600" letter-spacing="1.4">✦ AI NEURAL PULSE</text>
  <circle cx="232" cy="26" r="3" fill="#3fb950"/>
  <text x="240" y="30" fill="#8b949e" font-family="Segoe UI, Inter, Ubuntu, sans-serif" font-size="11">LIVE</text>

  <!-- Minimal Soundwave -->
  <rect class="b1" x="741" y="17" width="2.5" height="14" rx="1.2" fill="#D4A373" opacity="0.8"/>
  <rect class="b2" x="747" y="17" width="2.5" height="14" rx="1.2" fill="#58A6FF" opacity="0.8"/>
  <rect class="b3" x="753" y="17" width="2.5" height="14" rx="1.2" fill="#D4A373" opacity="0.8"/>
  <rect class="b4" x="759" y="17" width="2.5" height="14" rx="1.2" fill="#58A6FF" opacity="0.8"/>

  <!-- AI Generated Text -->
  <text x="90" y="54" fill="#e6edf3" font-family="Segoe UI, Inter, Ubuntu, sans-serif" font-size="14" font-weight="400">{line1}</text>
  <text x="90" y="74" fill="#9ea7b3" font-family="Segoe UI, Inter, Ubuntu, sans-serif" font-size="13.5" font-weight="400">{line2}</text>
</svg>'''

with open("assets/neural-pulse.svg", "w") as f:
    f.write(svg)
print("Sleek Minimal Neural Pulse UI generated!")

q_prompt = "Give 1 short, inspiring programming or AI engineering quote with author name (max 18 words). No quotes around it."
q_url = "https://text.pollinations" + f".ai/{urllib.parse.quote(q_prompt)}"
try:
    q_msg = urllib.request.urlopen(urllib.request.Request(q_url, headers={"User-Agent": "Mozilla/5.0"}), timeout=15).read().decode().strip().replace("<", "").replace(">", "")
except Exception:
    q_msg = "First, solve the problem. Then, write the code. — John Johnson"

with open("README.md", "r") as f:
    rd = f.read()

rd = re.sub(r"## 💡 Random Dev Quote.*?---", f"## 💡 Dev Quote of the Hour\n\n> *\"{q_msg}\"*\n\n---", rd, flags=re.DOTALL)
with open("README.md", "w") as f:
    f.write(rd)
