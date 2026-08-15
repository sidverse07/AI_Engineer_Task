import feedparser
import pandas as pd
from datetime import datetime, timezone


def fetch_research_papers(limit=1000):
    url = (
        "https://export.arxiv.org/api/query"
        "?search_query=cat:cs.AI"
        "&start=0"
        f"&max_results={limit}"
        "&sortBy=submittedDate"
        "&sortOrder=descending"
    )

    feed = feedparser.parse(url)

    papers = []

    for entry in feed.entries:
        authors = [
            author.name
            for author in entry.get("authors", [])
        ]

        papers.append({
            "schemaVersion": "1.0",
            "recordType": "RESEARCH_PAPER",
            "title": entry.get("title", "").replace("\n", " ").strip(),
            "authors": ", ".join(authors),
            "paper_url": entry.get("link", ""),
            "github_url": "",
            "github_stars": 0,
            "published_date": entry.get("published", ""),
            "source_name": "arXiv",
            "collected_at": datetime.now(timezone.utc).isoformat()
        })

    return papers


if __name__ == "__main__":
    papers = fetch_research_papers(1000)

    df = pd.DataFrame(papers)

    df.to_csv(
        "data/research_papers.csv",
        index=False
    )

    print(f"Collected {len(df)} research papers.")
    print(df.head())