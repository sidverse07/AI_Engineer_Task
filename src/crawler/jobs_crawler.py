import requests
import feedparser
import pandas as pd

from datetime import datetime, timezone, timedelta
from email.utils import parsedate_to_datetime


AI_KEYWORDS = [
    "artificial intelligence",
    "machine learning",
    "machine-learning",
    "ml engineer",
    "machine learning engineer",
    "ai engineer",
    "ai developer",
    "ai scientist",
    "ai researcher",
    "ai research",
    "ai/ ml",
    "ai/ml",
    "generative ai",
    "genai",
    "large language model",
    "large language models",
    "llm",
    "nlp",
    "natural language processing",
    "computer vision",
    "deep learning",
    "data scientist",
    "data science",
    "robotics",
    "reinforcement learning",
    "prompt engineer",
    "machine intelligence",
    "artificial intelligence engineer",
    "ai operations",
    "ai automation",
    "ai product",
    "ai platform"
]


def is_ai_job(title, description=""):

    title_text = title.lower()

    ai_title_keywords = [
        "artificial intelligence",
        "machine learning",
        "machine-learning",
        "ai engineer",
        "ai developer",
        "ai scientist",
        "ai researcher",
        "ai research",
        "ai/ml",
        "ai operations",
        "ai automation",
        "ai product",
        "generative ai",
        "genai",
        "llm",
        "large language model",
        "nlp",
        "natural language processing",
        "computer vision",
        "deep learning",
        "data scientist",
        "data science",
        "machine intelligence",
        "ml engineer",
        "machine learning engineer",
        "prompt engineer",
        "robotics",
        "reinforcement learning"
    ]

    return any(
        keyword in title_text
        for keyword in ai_title_keywords
    )


def is_within_24_hours(dt, now):

    return (
        dt >= now - timedelta(hours=24)
        and dt <= now
    )


def parse_date(value):

    if not value:
        return None

    try:

        if isinstance(value, (int, float)):

            return datetime.fromtimestamp(
                value,
                tz=timezone.utc
            )

        return parsedate_to_datetime(value).astimezone(
            timezone.utc
        )

    except Exception:

        return None


def classify_role(title):

    text = title.lower()

    if "data scientist" in text:
        return "Data Science"

    if "computer vision" in text:
        return "Computer Vision"

    if "nlp" in text:
        return "NLP"

    if "llm" in text:
        return "LLM"

    if "machine learning" in text:
        return "Machine Learning"

    if "ml engineer" in text:
        return "Machine Learning"

    if "ai engineer" in text:
        return "AI Engineering"

    if "artificial intelligence" in text:
        return "AI/ML"

    return "AI/ML"


def add_job(
    jobs,
    source_name,
    source_url,
    company,
    role,
    published,
    is_remote=True,
    description=""
):

    if not role:
        return

    if not published:
        return

    now = datetime.now(timezone.utc)

    if not is_within_24_hours(
        published,
        now
    ):
        return

    if not is_ai_job(role):
     return

    jobs.append({

        "schemaVersion": "1.0",

        "recordType": "JOB",

        "company": company or "",

        "role": role.strip(),

        "date": published.isoformat(),

        "is_remote": bool(is_remote),

        "role_family": classify_role(role),

        "source_name": source_name,

        "source_url": source_url,

        "collected_at": now.isoformat()
    })


# ============================================================
# 1. REMOTE OK
# ============================================================

def fetch_remote_ok(jobs):

    print("\nReading: Remote OK")

    url = "https://remoteok.com/api"

    try:

        response = requests.get(
            url,
            headers={
                "User-Agent": "Mozilla/5.0"
            },
            timeout=30
        )

        response.raise_for_status()

        data = response.json()

        for item in data:

            if not isinstance(item, dict):
                continue

            title = item.get(
                "position",
                ""
            )

            description = item.get(
                "description",
                ""
            )

            published = parse_date(
                item.get("date")
            )

            company = item.get(
                "company",
                ""
            )

            source_url = item.get(
                "url",
                ""
            )

            add_job(
                jobs,
                "Remote OK",
                source_url,
                company,
                title,
                published,
                True,
                description
            )

    except Exception as e:

        print(
            f"Remote OK ERROR: {e}"
        )


# ============================================================
# 2. HIMALAYAS
# ============================================================

def fetch_himalayas(jobs):

    print("\nReading: Himalayas")

    url = (
        "https://himalayas.app/jobs/api"
        "?limit=20&offset=0"
    )

    try:

        response = requests.get(
            url,
            headers={
                "User-Agent": "Mozilla/5.0"
            },
            timeout=30
        )

        response.raise_for_status()

        data = response.json()

        for item in data.get(
            "jobs",
            []
        ):

            title = item.get(
                "title",
                ""
            )

            description = item.get(
                "description",
                ""
            )

            company = item.get(
                "companyName",
                ""
            )

            source_url = item.get(
                "applicationLink",
                ""
            )

            timestamp = item.get(
                "pubDate"
            )

            published = None

            if timestamp:

                published = datetime.fromtimestamp(
                    timestamp / 1000,
                    tz=timezone.utc
                )

            add_job(
                jobs,
                "Himalayas",
                source_url,
                company,
                title,
                published,
                True,
                description
            )

    except Exception as e:

        print(
            f"Himalayas ERROR: {e}"
        )


# ============================================================
# 3. JOBICY
# ============================================================

def fetch_jobicy(jobs):

    print("\nReading: Jobicy")

    url = (
        "https://jobicy.com/api/v2/"
        "remote-jobs?count=100"
    )

    try:

        response = requests.get(
            url,
            headers={
                "User-Agent": "Mozilla/5.0"
            },
            timeout=30
        )

        response.raise_for_status()

        data = response.json()

        for item in data.get(
            "jobs",
            []
        ):

            title = item.get(
                "jobTitle",
                ""
            )

            description = item.get(
                "jobDescription",
                ""
            )

            company = item.get(
                "companyName",
                ""
            )

            source_url = item.get(
                "url",
                ""
            )

            published = parse_date(
                item.get("pubDate")
            )

            add_job(
                jobs,
                "Jobicy",
                source_url,
                company,
                title,
                published,
                True,
                description
            )

    except Exception as e:

        print(
            f"Jobicy ERROR: {e}"
        )


# ============================================================
# 4. WE WORK REMOTELY
# ============================================================

def fetch_wwr(jobs):

    print("\nReading: We Work Remotely")

    url = (
        "https://weworkremotely.com/"
        "remote-jobs.rss"
    )

    try:

        feed = feedparser.parse(url)

        for entry in feed.entries:

            title = entry.get(
                "title",
                ""
            )

            description = entry.get(
                "description",
                ""
            )

            source_url = entry.get(
                "link",
                ""
            )

            published = parse_date(
                entry.get(
                    "published"
                )
            )

            company = ""

            # WWR titles often contain:
            # "Company: Job Title"

            if ":" in title:

                parts = title.split(
                    ":",
                    1
                )

                company = parts[0].strip()

                title = parts[1].strip()

            add_job(
                jobs,
                "We Work Remotely",
                source_url,
                company,
                title,
                published,
                True,
                description
            )

    except Exception as e:

        print(
            f"WWR ERROR: {e}"
        )


# ============================================================
# 5. ARBEITNOW
# ============================================================

def fetch_arbeitnow(jobs):

    print("\nReading: Arbeitnow")

    url = (
        "https://www.arbeitnow.com/api/job-board-api"
    )

    try:

        response = requests.get(
            url,
            headers={
                "User-Agent": "Mozilla/5.0"
            },
            timeout=30
        )

        response.raise_for_status()

        data = response.json()

        for item in data.get(
            "data",
            []
        ):

            title = item.get(
                "title",
                ""
            )

            description = item.get(
                "description",
                ""
            )

            company = item.get(
                "company_name",
                ""
            )

            source_url = item.get(
                "url",
                ""
            )

            timestamp = item.get(
                "created_at"
            )

            published = None

            if timestamp:

                published = datetime.fromtimestamp(
                    timestamp,
                    tz=timezone.utc
                )

            remote = item.get(
                "remote",
                False
            )

            add_job(
                jobs,
                "Arbeitnow",
                source_url,
                company,
                title,
                published,
                remote,
                description
            )

    except Exception as e:

        print(
            f"Arbeitnow ERROR: {e}"
        )


# ============================================================
# MAIN
# ============================================================

def fetch_ai_jobs():

    jobs = []

    fetch_remote_ok(jobs)

    fetch_himalayas(jobs)

    fetch_jobicy(jobs)

    fetch_wwr(jobs)

    fetch_arbeitnow(jobs)

    return jobs


if __name__ == "__main__":

    jobs = fetch_ai_jobs()

    df = pd.DataFrame(jobs)

    if not df.empty:

        df.drop_duplicates(
            subset=["source_url"],
            inplace=True
        )

        df = df[
            df["company"].astype(str).str.strip() != ""
        ]

        df = df[
            df["role"].astype(str).str.strip() != ""
        ]

    df.to_csv(
        "data/jobs.csv",
        index=False
    )

    print("\n================================")
    print(
        f"Collected {len(df)} AI job records."
    )
    print("================================")

    if not df.empty:

        print(
            "\nJobs by source:"
        )

        print(
            df["source_name"]
            .value_counts()
        )

        print(
            "\nSample records:"
        )

        print(
            df.head(10).to_string(
                index=False
            )
        )