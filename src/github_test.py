import os
from dotenv import load_dotenv
from github import Github

load_dotenv()

token = os.getenv("GITHUB_TOKEN")

if not token:
    print("GITHUB_TOKEN not found")
    exit()

github = Github(token)

user = github.get_user()

print("GitHub API connected successfully!")
print("Username:", user.login)