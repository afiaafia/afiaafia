import os, urllib.request, json, re

user = "afiaafia"
api_key = os.environ.get("GEMINI_API_KEY")

gh_url = "https://api.github" + f".com/users/{user}/events/public?per_page=10"
req = urllib.request.Request(gh_url, headers={"User-Agent": "Mozilla/5.0"})
events = json.loads(urllib.request.urlopen(req).read().decode())

summary_items = [f"{e['type'].replace('Event', '')} on {e['repo']['name'].split('/')[-1]}" for e in events[:6]]
activity_str = ", ".join(summary_items) if summary_items else "Building full-stack web apps with Next.js & TypeScript"

prompt = f"You are an AI updating Afia Mubassira's GitHub profile README. Based on her recent activity: [{activity_str}], write a crisp 2-sentence 'AI Dev Pulse' status (max 35 words) highlighting Full-Stack Web Development (Next.js, TypeScript, Node.js) and AI Engineering. Use 1-2 emojis, no markdown headers."

gemini_url = "https://generativelanguage.googleapis" + f".com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"
payload = json.dumps({"contents": [{"parts": [{"text": prompt}]}]}).encode("utf-8")
g_req = urllib.request.Request(gemini_url, data=payload, headers={"Content-Type": "application/json"})

try:
    res = json.loads(urllib.request.urlopen(g_req).read().decode())
    pulse_text = res["candidates"][0]["content"]["parts"][0]["text"].strip()
except Exception:
    pulse_text = "🚀 Actively building full-stack web experiences with Next.js, TypeScript & Node.js while exploring AI Engineering."

with open("README.md", "r") as f:
    readme = f.read()

new_block = f"<!-- AI-PULSE-START -->\n> 🤖 **AI Dev Pulse:** {pulse_text}\n<!-- AI-PULSE-END -->"
readme = re.sub(r"<!-- AI-PULSE-START -->.*?<!-- AI-PULSE-END -->", new_block, readme, flags=re.DOTALL)

with open("README.md", "w") as f:
    f.write(readme)
print("AI Pulse updated!")
