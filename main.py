# main.py
from db import init_db, insert_job
from scrapers.indeed_scraper import fetch_indeed
from scrapers.cutshort_scraper import fetch_cutshort
from filter_and_rank import rank_jobs
from cover_generator import make_cover
from notifier import send_email
import os, json

def run():
    init_db()
    all_jobs = []
    # Fetch from Indeed
    try:
        all_jobs += fetch_indeed(keyword="Data Scientist", location="Bangalore, India", days=1, max_pages=2)
    except Exception as e:
        print("Indeed failed:", e)
    # Fetch from CutShort
    try:
        all_jobs += fetch_cutshort(keyword="Data Scientist", location="Bangalore", days=1, max_pages=2)
    except Exception as e:
        print("CutShort failed:", e)
    ranked = rank_jobs(all_jobs)  # keep only matching
    # Insert into DB and compose email summary
    summary_lines=[]
    for j in ranked:
        insert_job(j)
        summary_lines.append(f"<li><a href='{j['link']}'>{j['title']} - {j['company']}</a> ({j['location']})</li>")
    if summary_lines:
        html = "<h3>Today's matching jobs</h3><ul>" + "\n".join(summary_lines) + "</ul>"
        send_email("Daily Data Scientist Jobs", html)
    else:
        print("No matching jobs found today.")

if __name__ == "__main__":
    run()
