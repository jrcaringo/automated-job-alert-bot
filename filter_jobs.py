def filter_jobs(jobs, keywords):
    filtered = []

    for job in jobs:
        title = job["title"].lower()

        for keyword in keywords:
            if keyword.lower() in title:
                filtered.append(job)
                break

    return filtered

from filter_jobs import filter_jobs

if __name__ == "__main__":
    jobs = [
        {"title": "Python Developer", "company": "CompanyA"},
        {"title": "Java Engineer", "company": "CompanyB"},
        {"title": "Machine Learning Engineer", "company": "CompanyC"}
    ]

    keywords = ["python", "machine learning"]

    filtered = filter_jobs(jobs, keywords)

    print(filtered)