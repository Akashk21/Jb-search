# apply/playwright_auto_apply.py
from playwright.sync_api import sync_playwright
import os, time

def auto_apply(job_link, cover_text, resume_path, headless=True):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless)
        context = browser.new_context()
        page = context.new_page()
        page.goto(job_link, timeout=60000)
        time.sleep(2)
        # Heuristic: try to find EASY APPLY button or upload fields
        try:
            if page.query_selector("button:has-text('Apply')"):
                page.click("button:has-text('Apply')")
                time.sleep(1)
            # Attempt to paste cover text into any textareas
            if page.query_selector("textarea"):
                page.fill("textarea", cover_text[:5000])
            # Attempt to upload resume
            if resume_path and page.query_selector("input[type=file]"):
                page.set_input_files("input[type=file]", resume_path)
            # Note: do NOT click final submit automatically — leave for manual submit
            print("Prefill done — please review and submit manually.")
        except Exception as e:
            print("Auto-apply failed:", e)
        finally:
            # keep browser open for manual review
            print("Browser ready for manual finish.")
