import os
import requests
import pandas as pd
from dotenv import load_dotenv
from datetime import datetime, timezone

load_dotenv()

API_KEY = os.getenv("STARTUPHUB_API_KEY")

if not API_KEY:
    raise ValueError("STARTUPHUB_API_KEY not found in .env")


def fetch_startups(total=1000):

    url = "https://www.startuphub.ai/api/v1/startups"

    headers = {
        "Authorization": f"Bearer {API_KEY}"
    }

    all_startups = []

    batch_size = 50

    for offset in range(0, total, batch_size):

        print(f"Fetching startups {offset + 1} to {offset + batch_size}...")

        params = {
            "sector": "Artificial Intelligence",
            "limit": batch_size,
            "offset": offset
        }

        response = requests.get(
            url,
            headers=headers,
            params=params,
            timeout=30
        )

        print("Status code:", response.status_code)

        response.raise_for_status()

        result = response.json()

        data = result.get("data", [])

        if not data:
            print("No more data available.")
            break

        all_startups.extend(data)

        print(f"Received: {len(data)}")
        print(f"Total collected: {len(all_startups)}")

        if len(data) < batch_size:
            print("Last page reached.")
            break

    return all_startups


if __name__ == "__main__":

    startups = fetch_startups(1000)

    rows = []

    collected_time = datetime.now(timezone.utc).isoformat()

    for startup in startups:

        rows.append({
            "schemaVersion": "1.0",
            "recordType": "STARTUP",
            "entityName": startup.get("name", ""),
            "employeeCount": startup.get("employee_count", ""),
            "source_name": "StartupHub",
            "source_url": (
                "https://www.startuphub.ai/startups/"
                + startup.get("slug", "")
            ),
            "collectedAt": collected_time
        })

    df = pd.DataFrame(rows)

    # Remove duplicate startups
    df.drop_duplicates(
        subset=["entityName"],
        inplace=True
    )

    df.to_csv(
        "data/startups.csv",
        index=False
    )

    print("\n================================")
    print(f"Collected {len(df)} startup records.")
    print("Saved: data/startups.csv")
    print("================================")