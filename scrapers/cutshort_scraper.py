# scrapers/cutshort_scraper.py
import requests, time, hashlib
from bs4 import BeautifulSoup

def _make_job_id(text):
    return hashlib.sha1(text.encode()).hexdigest()

def fetch_cutshort(keyword="Data Scientist", location="Bangalore", days=1, max_pages=1):
    jobs=[]
    base = "https://cutshort.io/search"
    for page in range(1, max_pages+1):
        params = {
            "q": keyword,
            "location": location,
            "page": page
        }
        r = requests.get(base, params=params, timeout=15, headers={"User-Agent":"Mozilla/5.0"})
        time.sleep(1.0)
        if r.status_code != 200:
            continue
        soup = BeautifulSoup(r.text, 'html.parser')
        cards = soup.select("a.result-card")
        for c in cards:
            title = c.select_one(".title").get_text(strip=True) if c.select_one(".title") else ""
            company = c.select_one(".company").get_text(strip=True) if c.select_one(".company") else ""
            link = "https://cutshort.io" + c.get('href')
            loc = c.select_one(".location").get_text(strip=True) if c.select_one(".location") else location
            posted_date = ""  # if available parse
            job_id = _make_job_id(link)
            jobs.append({
                "portal": "cutshort",
                "job_id": job_id,
                "title": title,
                "company": company,
                "location": loc,
                "experience": "",
                "posted_date": posted_date,
                "link": link,
                "raw_html": str(c)
            })
    return jobs
