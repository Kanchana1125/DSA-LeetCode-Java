import requests
import json

URL = "https://leetcode.com/graphql/"

query = """
query getSubmissionList($username: String!, $offset: Int!, $limit: Int!) {
    submissionList(
        username: $username
        offset: $offset
        limit: $limit
    ) {
        hasNext
        submissions {
            id
            title
            titleSlug
            statusDisplay
            lang
            timestamp
        }
    }
}
"""

variables = {
    "username": "Kanchana25",
    "offset": 0,
    "limit": 20
}

response = requests.post(
    URL,
    json={
        "query": query,
        "variables": variables
    },
    headers={
        "Content-Type": "application/json"
    }
)

print("Status code:", response.status_code)

data = response.json()

print(json.dumps(data, indent=2))