import os
from dotenv import load_dotenv
from github import Github

# Load the .env file
load_dotenv()

# Get GitHub token
token = os.getenv("GITHUB_TOKEN")

if not token:
    print("❌ GitHub token not found.")
    exit()

# Connect to GitHub
github = Github(token)

# Get GitHub account
user = github.get_user()

print("✅ GitHub username:", user.login)

# Get our DSA repository
repo = user.get_repo("DSA-LeetCode-Java")

print("✅ Repository:", repo.full_name)