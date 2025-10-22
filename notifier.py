# notifier.py
import smtplib
from email.mime.text import MIMEText
import os

SMTP_HOST = os.getenv("SMTP_HOST","smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT",587))
SMTP_USER = os.getenv("SMTP_USER")
SMTP_PASS = os.getenv("SMTP_PASS")
FROM = SMTP_USER
TO = os.getenv("NOTIFY_TO", SMTP_USER)

def send_email(subject, html_body):
    if not SMTP_USER or not SMTP_PASS:
        print("SMTP creds not set. Skipping email.")
        return
    msg = MIMEText(html_body,'html')
    msg['Subject'] = subject
    msg['From'] = FROM
    msg['To'] = TO
    s = smtplib.SMTP(SMTP_HOST, SMTP_PORT)
    s.starttls()
    s.login(SMTP_USER, SMTP_PASS)
    s.sendmail(FROM, [TO], msg.as_string())
    s.quit()
