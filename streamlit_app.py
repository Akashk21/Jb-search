# streamlit_app.py
import streamlit as st
import pandas as pd
import sqlite3
from db import init_db

init_db()
conn = sqlite3.connect("jobs_agent.db", check_same_thread=False)

def load_jobs():
    df = pd.read_sql_query("SELECT id,title,company,location,link,applied FROM jobs ORDER BY seen_at DESC", conn)
    return df

st.title("Job Agent Dashboard")
df = load_jobs()
st.table(df.head(30))

sel = st.selectbox("Select job id to view", df['id'].tolist() if not df.empty else [])
if sel:
    row = pd.read_sql_query(f"SELECT * FROM jobs WHERE id={sel}", conn).iloc[0]
    st.write(row.to_dict())
    if st.button("Open link"):
        import webbrowser; webbrowser.open(row['link'])
    if st.button("Generate cover and mark applied"):
        from cover_generator import make_cover
        cover = make_cover(row)
        st.text_area("Cover", cover, height=200)
        # mark as applied in DB
        cur = conn.cursor()
        cur.execute("UPDATE jobs SET applied=1, cover=? WHERE id=?", (cover, sel))
        conn.commit()
        st.success("Marked applied")

