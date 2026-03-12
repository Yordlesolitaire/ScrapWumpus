import requests
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
headers = {"Authorization": f"Bot {TOKEN}"}

# Récupère la liste des packs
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
        name = sticker["name"]
        fmt = sticker.get("format_type")
        ext = {1: "png", 2: "apng", 3: "json", 4: "gif"}.get(fmt, "png")

        # URL corrigée pour les Lottie (format 3)
        if fmt == 3:
            url = f"https://discord.com/stickers/{sticker_id}.json"
        else:
            url = f"https://media.discordapp.net/stickers/{sticker_id}.{ext}?size=320"

        img = requests.get(url, headers=headers)
        
        print(f"  Status {img.status_code} - {name}.{ext} ({len(img.content)} bytes)")
        
        if img.status_code == 200 and len(img.content) > 0:
            safe_name = name.replace(" ", "_")
            with open(f"stickers/{safe_name}.{ext}", "wb") as f:
                f.write(img.content)
            print(f"  ✅ {safe_name}.{ext}")
        else:
            print(f"  ❌ Échec")