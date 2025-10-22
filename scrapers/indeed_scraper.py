# scrapers/indeed_scraper.py
import requests
from bs4 import BeautifulSoup
from urllib.parse import quote_plus
import time
import hashlib

def _make_job_id(text):
    return hashlib.sha1(text.encode()).hexdigest()

def fetch_indeed(keyword="Data Scientist", location="Bangalore, India", days=1, max_pages=1):
    jobs = []
    base = "https://www.indeed.co.in/jobs"
    params_template = "?q={q}&l={l}&fromage={fromage}&start={start}"
    for page in range(max_pages):
        start = page*10
        url = f"{base}{params_template.format(q=quote_plus(keyword), l=quote_plus(location), fromage=days, start=start)}"
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
        }
        r = requests.get(url, headers=headers, timeout=15)
        time.sleep(1.2)  # polite
        if r.status_code != 200:
            continue
        soup = BeautifulSoup(r.text, 'html.parser')
        cards = soup.select("div.job_seen_beacon")
        for c in cards:
            title_tag = c.select_one("h2 > a")
            if not title_tag: continue
            title = title_tag.get_text(strip=True)
            link = "https://www.indeed.co.in" + title_tag.get('href', '')
            company = c.select_one("span.companyName")
            company = company.get_text(strip=True) if company else ""
            loc = c.select_one("div.companyLocation")
            loc = loc.get_text(strip=True) if loc else location
            posted = c.select_one("span.date")
            posted_text = posted.get_text(strip=True) if posted else ""
            job_id = _make_job_id(link)
            jobs.append({
                "portal": "indeed",
                "job_id": job_id,
                "title": title,
                "company": company,
                "location": loc,
                "experience": "",  # Indeed sometimes puts yrs in description
                "posted_date": posted_text,
                "link": link,
                "raw_html": str(c)
            })
    return jobs
