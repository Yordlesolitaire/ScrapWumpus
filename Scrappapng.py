import requests
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")

headers = {"Authorization": f"Bot {TOKEN}"}

response = requests.get(
    "https://discord.com/api/v10/sticker-packs",
    headers=headers
)

packs = response.json()
os.makedirs("stickers", exist_ok=True)

for pack in packs.get("sticker_packs", []):
    print(f"\nPack: {pack['name']}")
    for sticker in pack["stickers"]:
        sticker_id = sticker["id"]
        name = sticker["name"].replace(" ", "_")
        fmt = sticker.get("format_type")
        ext = {1: "png", 2: "apng", 3: "json", 4: "gif"}.get(fmt, "png")

        if fmt == 3:
            url = f"https://discord.com/stickers/{sticker_id}.json"
            dl_headers = headers
        else:
            # URL alternative pour APNG/PNG
            url = f"https://cdn.discordapp.com/stickers/{sticker_id}.png?passthrough=false"
            dl_headers = {}

        img = requests.get(url, headers=dl_headers)
        
        if img.status_code == 200 and len(img.content) > 0:
            with open(f"stickers/{name}.{ext}", "wb") as f:
                f.write(img.content)
            print(f"  ✅ {name}.{ext}")
        else:
            print(f"  ❌ {img.status_code} - {name}.{ext}")