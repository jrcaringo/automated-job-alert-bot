import smtplib
from email.mime.text import MIMEText

def send_email(jobs, sender, password, receiver):

    body = "\n\n".join(
        [f"{job['title']} at {job['company']}" for job in jobs]
    )

    msg = MIMEText(body)
    msg["Subject"] = "New Job Alerts"
    msg["From"] = sender
    msg["To"] = receiver

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender, password)
        server.send_message(msg)

from notifier import send_email

if __name__ == "__main__":

    jobs = [
        {"title": "Python Developer", "company": "TestCompany"}
    ]

    send_email(
        jobs,
        "jayclemente.aringo@gmail.com",
        "bjny ijma nyaz kadu",
        "jayclemente.aringo@gmail.com"
    )