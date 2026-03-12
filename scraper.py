import requests
from bs4 import BeautifulSoup


def scrape_jobs(keyword="python", location="remote"):

    url = f"https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search?keywords={keyword}&location={location}"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers)

    print("Status:", response.status_code)

    soup = BeautifulSoup(response.text, "html.parser")

    listings = soup.find_all("li")

    print("Listings found:", len(listings))

    jobs = []

    for job in listings:

        title = job.find("h3")
        company = job.find("h4")
        link = job.find("a")

        if title and company and link:
            jobs.append({
                "title": title.text.strip(),
                "company": company.text.strip(),
                "link": "https://www.linkedin.com" + link["href"]
            })

    return jobs


if __name__ == "__main__":

    jobs = scrape_jobs("python", "remote")

    print("Jobs found:", len(jobs))

    for job in jobs[:5]:
        print(job)