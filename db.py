# db.py
import sqlite3
from datetime import datetime

DB = "jobs_agent.db"

def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('''
    CREATE TABLE IF NOT EXISTS jobs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        portal TEXT,
        job_id TEXT,
        title TEXT,
        company TEXT,
        location TEXT,
        experience TEXT,
        posted_date TEXT,
        link TEXT,
        raw_html TEXT,
        seen_at TEXT,
        applied INTEGER DEFAULT 0,
        cover TEXT
    )
    ''')
    conn.commit()
    conn.close()

def insert_job(job):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('''
    INSERT INTO jobs (portal, job_id, title, company, location, experience, posted_date, link, raw_html, seen_at)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        job.get('portal'),
        job.get('job_id'),
        job.get('title'),
        job.get('company'),
        job.get('location'),
        job.get('experience'),
        job.get('posted_date'),
        job.get('link'),
        job.get('raw_html'),
        datetime.utcnow().isoformat()
    ))
    conn.commit()
    conn.close()

def fetch_unapplied():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('SELECT * FROM jobs WHERE applied=0 ORDER BY seen_at DESC')
    rows = c.fetchall()
    conn.close()
    return rows

def mark_applied(job_id):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('UPDATE jobs SET applied=1 WHERE id=?', (job_id,))
    conn.commit()
    conn.close()
