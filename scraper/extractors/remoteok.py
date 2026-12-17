import requests

URL = "https://remoteok.com/api"

def fetch_remoteok_jobs():
    headers = {"User-Agent": "Mozilla/5.0"}

    response = requests.get(URL, headers=headers, timeout=30)

    if response.status_code != 200:
        raise Exception(f"Error fetching jobs: {response.status_code}")

    return response.json()[1:]
