import requests
import os
import glob
import json

input_folder = "stickers"

# Vérifie les fichiers JSON
for json_file in glob.glob(f"{input_folder}/*.json"):
    size = os.path.getsize(json_file)
    if size == 0:
        print(f"❌ Vide : {json_file}")
    else:
        with open(json_file, "r", encoding="utf-8") as f:
            try:
                data = json.load(f)
                print(f"✅ OK : {os.path.basename(json_file)} ({size} bytes)")
            except:
                print(f"⚠️ Corrompu : {os.path.basename(json_file)} ({size} bytes)")