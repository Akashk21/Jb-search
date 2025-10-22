# filter_and_rank.py
import re
from datetime import datetime, timedelta

KEYWORDS = ["python","sql","machine learning","ml","pandas","scikit-learn","deep learning","tensorflow","pytorch","feature engineering","statistics"]

def matches_keywords(text, keywords=KEYWORDS):
    t = text.lower()
    score = sum(1 for k in keywords if k in t)
    return score

def filter_job(job, min_score=1, locations_allowed=("Bangalore","Bengaluru","India","Remote")):
    txt = " ".join([job.get('title',''), job.get('company',''), job.get('location',''), job.get('raw_html','')])
    score = matches_keywords(txt)
    if score < min_score:
        return False, score
    loc = job.get('location','').lower()
    if not any(l.lower() in loc for l in locations_allowed):
        return False, score
    # Basic last-24h check: rely on posted_date containing 'hour'/'today'/'just' or run-time filter by inserting time from scraper
    return True, score

def rank_jobs(jobs):
    ranked = []
    for j in jobs:
        ok, score = filter_job(j)
        if ok:
            j['score'] = score
            ranked.append(j)
    return sorted(ranked, key=lambda x: x['score'], reverse=True)
