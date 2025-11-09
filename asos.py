from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
import pandas as pd
import random
import time

# Set Chrome options
options = Options()
options.add_argument("--headless=new")
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument(
    "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)

# Initialize driver
driver = webdriver.Chrome(options=options)

data = {"title": [], "description": [], "off": []}

try:
    url = "https://www.asos.com/asos-design/asos-design-harrington-jacket-with-cord-collar-in-washed-khaki-khaki/prd/207244710#colourWayId-207244711"
    print(f"Opening Asos {url}")
    driver.get(url)
    time.sleep(random.uniform(3, 7))

    soup = BeautifulSoup(driver.page_source, "html.parser")

    titles = soup.select("span.Z8aEX")
    descriptions = soup.select("h3.rc1H2")
    offs = soup.select("span.s1nWp.ylNGP")

    for i in range(max(len(titles), len(descriptions), len(offs))):
        title = titles[i].get_text(strip=True) if i < len(titles) else "N/A"
        description = descriptions[i].get_text(strip=True) if i < len(descriptions) else "N/A"
        off = offs[i].get_text(strip=True) if i < len(offs) else "N/A"

        data["title"].append(title)
        data["description"].append(description)
        data["off"].append(off)

        print(f"Title: {title}")
        print(f"Description: {description}")
        print(f"Off-Price: {off}")
        print("-" * 50)

    df = pd.DataFrame(data)
    df.to_csv("asos_data.csv", index=False)
    df.to_excel("asos_data.xlsx", index=False)

    print("✅ Scraping complete! Data saved successfully.")

except Exception as e:
    print(f"❌ An Exception Occurred: {e}")

finally:
    driver.quit()
