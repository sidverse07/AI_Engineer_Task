from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import pandas as pd
from datetime import datetime, timezone
from urllib.parse import urlparse
import time


BASE_URL = "https://noxilo.com"

CATEGORIES = [
    "ai-productivity-tools",
    "ai-text-generators",
    "ai-image-generators",
    "ai-audio-generators",
    "ai-code-generators",
    "ai-fun",
    "ai-art-generators",
    "image-to-video",
    "video-editing",
    "ai-voice-generator",
    "text-to-video",
    "text-to-speech"
]


def create_driver():

    options = Options()

    options.add_argument("--headless")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")

    return webdriver.Chrome(
        options=options
    )


def is_product_url(url):

    if not url:
        return False

    if not url.startswith(BASE_URL):
        return False

    parsed = urlparse(url)

    path = parsed.path.strip("/")

    if not path:
        return False

    # Product pages are like:
    # https://noxilo.com/aicontentfy/

    if "/" in path:
        return False

    ignored = {
        "categories",
        "search",
        "jobs",
        "news",
        "rankings",
        "deals",
        "watchlist",
        "lists",
        "analysis",
        "comparison",
        "pricing",
        "solutions",
        "advertise",
        "publish",
        "about",
        "contact",
        "privacy",
        "terms",
        "login",
        "signup"
    }

    if path.lower() in ignored:
        return False

    return True


def collect_from_page(driver, url):

    print(f"\nLoading: {url}")

    try:
        driver.get(url)

        time.sleep(3)

        links = driver.find_elements(
            "tag name",
            "a"
        )

        print(f"Total links: {len(links)}")

        products = []

        for link in links:

            href = link.get_attribute("href")

            if not is_product_url(href):
                continue

            # Get all visible text
            text = link.text.strip()

            if not text:
                continue

            lines = [
                line.strip()
                for line in text.split("\n")
                if line.strip()
            ]

            if not lines:
                continue

            # Remove common non-product text
            cleaned_lines = []

            for line in lines:

                if line.lower() in [
                    "review",
                    "reviews"
                ]:
                    continue

                if "★" in line:
                    continue

                if line.startswith("http"):
                    continue

                cleaned_lines.append(line)

            if not cleaned_lines:
                continue

            # Product name is normally the first meaningful line
            name = cleaned_lines[0]

            # Fix cases where only one character is captured
            if len(name) <= 2:

                # Try getting title / aria-label
                title = link.get_attribute("title")

                aria = link.get_attribute(
                    "aria-label"
                )

                if title and len(title.strip()) > len(name):
                    name = title.strip()

                elif aria and len(aria.strip()) > len(name):
                    name = aria.strip()

            # Final validation
            if len(name) <= 2:
                continue

            products.append({
                "source_url": href,
                "product_name": name
            })

        return products

    except Exception as e:

        print(f"ERROR: {e}")

        return []


def fetch_products(limit=1000):

    driver = create_driver()

    products = []
    seen_urls = set()

    try:

        for category in CATEGORIES:

            if len(products) >= limit:
                break

            print(
                f"\n========== CATEGORY: {category} =========="
            )

            # Try multiple pages
            for page in range(1, 20):

                if len(products) >= limit:
                    break

                if page == 1:
                    url = (
                        f"{BASE_URL}/task/"
                        f"{category}/"
                    )
                else:
                    url = (
                        f"{BASE_URL}/task/"
                        f"{category}/"
                        f"page/{page}/"
                    )

                found = collect_from_page(
                    driver,
                    url
                )

                print(
                    f"Page {page}: "
                    f"{len(found)} possible products"
                )

                if not found:
                    print(
                        "No products found. "
                        "Moving to next category."
                    )
                    break

                new_count = 0

                for product in found:

                    product_url = (
                        product["source_url"]
                    )

                    if product_url in seen_urls:
                        continue

                    seen_urls.add(
                        product_url
                    )

                    products.append({
                        "schemaVersion": "1.0",
                        "recordType": "PRODUCT",
                        "source_name": "Noxilo",
                        "source_url": product_url,
                        "product_name": product[
                            "product_name"
                        ],
                        "startupName": "",
                        "pricingModel": "",
                        "collectedAt": datetime.now(
                            timezone.utc
                        ).isoformat()
                    })

                    new_count += 1

                    if len(products) >= limit:
                        break

                print(
                    f"New products: {new_count}"
                )

                print(
                    f"Total unique products: "
                    f"{len(products)}"
                )

                # If this page only contained duplicates,
                # don't keep going forever.
                if new_count == 0:
                    print(
                        "No new products on this page."
                    )
                    break

    finally:

        driver.quit()

    return products


if __name__ == "__main__":

    products = fetch_products(
        limit=1000
    )

    df = pd.DataFrame(
        products
    )

    if not df.empty:

        df.drop_duplicates(
            subset=["source_url"],
            inplace=True
        )

    df.to_csv(
        "data/products.csv",
        index=False
    )

    print("\n================================")
    print(
        f"Collected {len(df)} product records."
    )
    print(
        "Saved: data/products.csv"
    )
    print("================================")