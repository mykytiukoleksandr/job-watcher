import requests
import json

url = "https://www.arbeitnow.com/api/job-board-api"
def fetch_jobs(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        payload = response.json()
    except requests.RequestException as error:
        print(f"Request error: {error}")
        return []
    
    return payload.get("data", [])

def filter_jobs(jobs, keywords):
    matched_jobs = []
    for job in jobs:
        title_lower = job.get("title", "").lower()
        is_match = False
        for word in keywords:
            if word in title_lower:
                is_match = True
                break

        if is_match:
            matched_jobs.append({
                "title": job.get("title") or "Unknown",
                "company": job.get("company_name") or "Unknown",
                "url": job.get("url") or "",
            })
    return matched_jobs

def save_jobs(matched_jobs, filename):
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(matched_jobs, file, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    filename = "jobs.json"
    jobs = fetch_jobs(url)
    keywords = ["python","n8n", "automation", "api"]

    matched_jobs = filter_jobs(jobs, keywords)

    save_jobs(matched_jobs, filename)