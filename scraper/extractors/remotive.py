import requests

URL = "https://remotive.com/api/remote-jobs"


def fetch_remotive_jobs():
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(URL, headers=headers, timeout=30)

    if response.status_code != 200:
        print(f"Error fetching Remotive: {response.status_code}")
        return []

    data = response.json()

    return data.get("jobs", [])
