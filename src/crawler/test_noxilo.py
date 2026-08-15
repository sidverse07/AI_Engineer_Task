from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time

url = "https://noxilo.com/task/ai-text-generators/"

options = Options()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(options=options)

try:
    print("Opening Noxilo...")
    driver.get(url)

    time.sleep(5)

    print("Page title:", driver.title)
    print("Current URL:", driver.current_url)

    links = driver.find_elements("tag name", "a")

    print("Total links found:", len(links))

    for link in links[:20]:
        text = link.text.strip()
        href = link.get_attribute("href")

        if text:
            print(text, "->", href)

finally:
    driver.quit()