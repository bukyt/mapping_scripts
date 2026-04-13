import pandas as pd
from scholarly import scholarly
import time
import csv
import random

# --- 1. CONFIGURATION ---
# The specific prompt you provided
SEARCH_QUERY = ('("web application" OR "web applications") AND '
                '("automated security testing" OR "vulnerability scanner") AND '
                '("OWASP" OR "Injection" OR "XSS" OR "SSRF" OR "CSRF" OR "Broken Access Control" OR "Authentication") AND '
                '(source:IEEE OR source:ACM OR source:Springer OR source:Elsevier)')

START_YEAR = 2020
MAX_RESULTS = 700  # Set lower to avoid bot detection; increase at your own risk
OUTPUT_FILE = "scholar_results.csv"

# Vulnerability Map for keyword tagging
vuln_map = {
    "SQL Injection": ["sql injection", "sqli", "injection"],
    "XSS": ["xss", "cross-site scripting"],
    "CSRF": ["csrf", "cross-site request forgery"],
    "Access Control": ["access control", "authorization", "idor", "broken access"],
    "SSRF": ["ssrf", "server-side request forgery"],
    "Authentication": ["authentication", "broken auth", "session management"],
    "API Security": ["api security", "bola", "mass assignment"]
}

def fetch_scholar_data():
    print(f"Starting Search: {SEARCH_QUERY}")
    
    try:
        search_query = scholarly.search_pubs(SEARCH_QUERY, year_low=START_YEAR)
        processed_count = 0
        data = []

        with open(OUTPUT_FILE, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            # Added Link and Abstract columns
            writer.writerow(["Title", "Year", "Link", "Vulnerability_Tags", "Abstract"])

            for paper in search_query:
                if processed_count >= MAX_RESULTS:
                    break
                
                bib = paper.get('bib', {})
                title = bib.get('title', 'Unknown Title')
                year = bib.get('pub_year', 'Unknown')
                link = paper.get('pub_url', 'No Link')
                
                # Abstract is usually a snippet unless you use scholarly.fill(paper)
                # WARNING: scholarly.fill(paper) is much slower and triggers bans faster
                abstract = bib.get('abstract', 'No snippet available')

                # Auto-tagging based on title
                found_tags = [v for v, keywords in vuln_map.items() if any(k in title.lower() for k in keywords)]
                
                writer.writerow([title, year, link, "|".join(found_tags), abstract])
                
                processed_count += 1
                print(f"[{processed_count}] Saved: {title[:50]}...")

                # Crucial: Variable sleep to mimic human browsing
                time.sleep(random.uniform(5, 10))

    except Exception as e:
        print(f"\nStopped early! Reason: {e}")
        print("Note: If you get a '429', Google has temporarily blocked your IP.")

if __name__ == "__main__":
    fetch_scholar_data()