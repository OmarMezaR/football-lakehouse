import requests
import os 
import json
from datetime import datetime




api_url = "https://api.football-data.org/v4/competitions/PL/matches"

headers = {"X-Auth-Token": os.getenv("FOOTBALL_TOKEN")}

response = requests.get(api_url, headers=headers)

if response.status_code == 200:    
    marca = datetime.now().strftime("%Y%m%d_%H%M%S")
    ruta = f"data/bronze/matches_pl_{marca}.json"
    data = response.json()
    os.makedirs("data/bronze", exist_ok = True)
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(data,f)
    print(f"Guardados {len(data['matches'])} partidos en {ruta}")    

else:
    print(response.status_code)
