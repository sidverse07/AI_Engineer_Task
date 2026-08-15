import os
import re
import pandas as pd
from dotenv import load_dotenv
from github import Github

load_dotenv()

token = os.getenv("GITHUB_TOKEN")

if not token:
    raise ValueError("GITHUB_TOKEN not found")

github = Github(token)

input_file = "data/research_papers.csv"
output_file = "data/research_papers_enriched_v2.csv"

df = pd.read_csv(input_file)

# Test only first 10 papers
test_df = df.head(10).copy()

test_df["github_url"] = ""
test_df["github_stars"] = None


def clean_title(title):
    title = str(title)

    # Remove subtitle after colon
    title = title.split(":")[0]

    # Keep only words
    title = re.sub(r"[^a-zA-Z0-9\s]", " ", title)

    # Remove very common words
    stop_words = {
        "the", "a", "an", "towards", "for",
        "and", "of", "to", "on", "in", "with"
    }

    words = [
        word for word in title.split()
        if word.lower() not in stop_words
    ]

    return " ".join(words[:6])


for index, row in test_df.iterrows():

    title = str(row["title"])
    query = clean_title(title)

    print("\n--------------------------------")
    print("Paper:", title)
    print("GitHub query:", query)

    try:
        results = github.search_repositories(
            query=query,
            sort="stars",
            order="desc"
        )

        candidates = list(results[:5])

        best_repo = None

        for repo in candidates:

            repo_text = (
                repo.name.lower()
                + " "
                + (repo.description or "").lower()
            )

            query_words = query.lower().split()

            matches = sum(
                word in repo_text
                for word in query_words
                if len(word) > 3
            )

            if matches >= 2:
                best_repo = repo
                break

        if best_repo:

            test_df.at[index, "github_url"] = best_repo.html_url
            test_df.at[index, "github_stars"] = best_repo.stargazers_count

            print("Matched repository:", best_repo.html_url)
            print("Stars:", best_repo.stargazers_count)

        else:
            print("No reliable repository match.")

    except Exception as e:
        print("Error:", e)


test_df.to_csv(output_file, index=False)

print("\n================================")
print("Finished!")
print("Saved:", output_file)