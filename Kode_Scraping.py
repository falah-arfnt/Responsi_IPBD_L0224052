from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
import time
import json
from datetime import datetime

options = Options()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

driver.get("https://www.wired.com/")
time.sleep(5)

# Scroll
for i in range(10):
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(3)

articles_data = []

links = driver.find_elements(By.TAG_NAME, "a")

for link in links:
    url = link.get_attribute("href")

    if url and "/story/" in url:
        title = link.text.strip()

        if title == "":
            continue

        data = {
            "title": title,
            "url": url,
            "description": "",
            "author": "",
            "scraped_at": datetime.now().isoformat(),
            "source": "Wired.com"
        }

        articles_data.append(data)

unique_articles = list({item['url']: item for item in articles_data}.values())

print("Jumlah artikel unik:", len(unique_articles))

detailed_articles = []

for i, article in enumerate(unique_articles[:50]):  # ambil max 50
    driver.get(article['url'])
    time.sleep(3)

    try:
        description = driver.find_element(By.XPATH, "//meta[@name='description']").get_attribute("content")
    except:
        description = ""

    try:
        author = driver.find_element(By.XPATH, "//a[contains(@href,'/author/')]").text
    except:
        author = ""

    article['description'] = description
    article['author'] = f"By {author}" if author != "" else ""

    detailed_articles.append(article)

    print(f"Scraping detail ke-{i+1}")

driver.quit()

output = {
    "session_id": f"wired_session_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
    "timestamp": datetime.now().isoformat(),
    "articles_count": len(detailed_articles),
    "articles": detailed_articles
}

with open("berita_palah.json", "w", encoding="utf-8") as f:
    json.dump(output, f, indent=2, ensure_ascii=False)

print("Scraping selesai! Total artikel:", len(detailed_articles))