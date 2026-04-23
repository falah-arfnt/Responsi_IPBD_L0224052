from fastapi import FastAPI
import json

app = FastAPI()

@app.get("/")
def home():
    return {"message": "API Responsi Scraping Berita Palah"}

@app.get("/Berita")
def get_articles():
    with open("berita_palah.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    return {
        "session_id": data.get("session_id"),
        "timestamp": data.get("timestamp"),
        "jumlah_berita": data.get("articles_count"),
        "Berita": data.get("articles")
    }