from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd


driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)

driver.get("https://www.timeanddate.com/weather/")


rows = driver.find_elements(By.CSS_SELECTOR, "table tbody tr")

results = []


for row in rows:
    cells = row.find_elements(By.TAG_NAME, "td")

    if len(cells) == 7:
        results.append({
            "City": cells[0].text,
            "Country": cells[1].text,
            "Temperature": cells[4].text,
            "Wind": cells[5].text,
            "Local_Time": cells[6].text
        })

driver.quit()


df = pd.DataFrame(results)
print(df)


df.to_csv("weather_raw.csv", index=False)