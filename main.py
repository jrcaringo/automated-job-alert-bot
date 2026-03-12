from scraper import scrape_jobs
from filter_jobs import filter_jobs
from notifier import send_email
import json

KEYWORDS = ["python", "data", "machine learning"]

SENDER = "jayclemente.aringo@gmail.com"
PASSWORD = "bjny ijma nyaz kadu"
RECEIVER = "jayclemente.aringo@gmail.com"


def run():

    jobs = scrape_jobs("python")

    filtered = filter_jobs(jobs, KEYWORDS)

    with open("jobs_seen.json") as f:
        seen = json.load(f)

    new_jobs = []

    for job in filtered:
        identifier = job["title"] + job["company"]

        if identifier not in seen:
            new_jobs.append(job)
            seen.append(identifier)

    if new_jobs:
        send_email(new_jobs, SENDER, PASSWORD, RECEIVER)

    with open("jobs_seen.json", "w") as f:
        json.dump(seen, f)

    print("Scraped jobs:", jobs)
    print("Filtered jobs:", filtered)
    print("New jobs:", new_jobs)


if __name__ == "__main__":
    run()