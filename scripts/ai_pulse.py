import urllib.request, urllib.parse, json, re

user = "afiaafia"
gh_url = "https://api.github" + f".com/users/{user}/events/public?per_page=10"
req = urllib.request.Request(gh_url, headers={"User-Agent": "Mozilla/5.0"})
events = json.loads(urllib.request.urlopen(req).read().decode())

summary_items = [f"{e['type'].replace('Event', '')} on {e['repo']['name'].split('/')[-1]}" for e in events[:6]]
activity_str = ", ".join(summary_items) if summary_items else "Building full-stack web apps with Next.js & TypeScript"

prompt = f"Write a crisp, engaging 2-sentence 'AI Dev Pulse' status update (max 35 words) for Afia Mubassira's GitHub profile based on her recent activity: [{activity_str}]. Highlight Full-Stack Web Development (React, Next.js, TypeScript) and AI Engineering. Use 1-2 emojis, no markdown headers."
encoded_prompt = urllib.parse.quote(prompt)
ai_url = "https://text.pollinations" + f".ai/{encoded_prompt}"

try:
    ai_req = urllib.request.Request(ai_url, headers={"User-Agent": "Mozilla/5.0"})
    pulse_text = urllib.request.urlopen(ai_req, timeout=20).read().decode().strip()
except Exception:
    pulse_text = "🚀 Actively building full-stack web experiences with Next.js, TypeScript & Node.js while exploring AI Engineering."

with open("README.md", "r") as f:
    readme = f.read()

new_block = f"<!-- AI-PULSE-START -->\n> 🤖 **AI Dev Pulse:** {pulse_text}\n<!-- AI-PULSE-END -->"
readme = re.sub(r"<!-- AI-PULSE-START -->.*?<!-- AI-PULSE-END -->", new_block, readme, flags=re.DOTALL)

with open("README.md", "w") as f:
    f.write(readme)
print("AI Pulse updated without any API key!")
