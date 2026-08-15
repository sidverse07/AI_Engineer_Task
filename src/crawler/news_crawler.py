import feedparser
import pandas as pd
from datetime import datetime, timezone, timedelta


def fetch_ai_news():
    sources = {
        "Google News AI": (
            "https://news.google.com/rss/search?"
            "q=artificial+intelligence+when:1d&hl=en-US&gl=US&ceid=US:en"
        ),
        "Google News Machine Learning": (
            "https://news.google.com/rss/search?"
            "q=machine+learning+when:1d&hl=en-US&gl=US&ceid=US:en"
        )
    }

    news = []

    now = datetime.now(timezone.utc)
    last_24_hours = now - timedelta(hours=24)

    for source_name, url in sources.items():

        print(f"\nReading: {source_name}")

        feed = feedparser.parse(url)

        for entry in feed.entries:

            published = entry.get("published_parsed")

            if not published:
                continue

            published_time = datetime(
                published.tm_year,
                published.tm_mon,
                published.tm_mday,
                published.tm_hour,
                published.tm_min,
                published.tm_sec,
                tzinfo=timezone.utc
            )

            # Only last 24 hours
            if published_time < last_24_hours:
                continue

            news.append({
                "schemaVersion": "1.0",
                "recordType": "NEWS",
                "title": entry.get("title", ""),
                "source_name": source_name,
                "source_url": entry.get("link", ""),
                "published_date": published_time.isoformat(),
                "collected_at": now.isoformat()
            })

    return news


if __name__ == "__main__":

    news = fetch_ai_news()

    df = pd.DataFrame(news)

    df.drop_duplicates(
        subset=["source_url"],
        inplace=True
    )

    df.to_csv(
        "data/news.csv",
        index=False
    )

    print("\n==============================")
    print(f"Collected {len(df)} AI news articles.")
    print("==============================")

    print(df.head())