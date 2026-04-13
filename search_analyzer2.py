import pandas as pd
from scholarly import scholarly
import time
import csv
import random

# --- 1. CONFIGURATION ---
# The specific prompt you provided
SEARCH_QUERY = (
    '("web application" OR "web applications") AND '
    '("automated security testing" OR "vulnerability scanning" OR "security testing" OR "vulnerability scanner") AND '
    '("OWASP" OR '
    '"Broken Access Control" OR '
    '"Cryptographic Failures" OR '
    '"Injection" OR '
    '"Insecure Design" OR '
    '"Security Misconfiguration" OR '
    '"Vulnerable and Outdated Components" OR '
    '"Software and Data Integrity Failures" OR '
    '"Security Logging and Monitoring Failures" OR '
    '"Server-Side Request Forgery" OR '
    '"SSRF" OR '
    '"XSS" OR '
    '"CSRF" OR '
    '"Authentication Failures") AND '
    '(source:IEEE OR source:ACM OR source:Springer OR source:Elsevier)')

START_YEAR = 2020
MAX_RESULTS = 2000  # Set lower to avoid bot detection; increase at your own risk
OUTPUT_FILE = "scholar_results.csv"

# Vulnerability Map for keyword tagging
vuln_map = {
    "A01 Broken Access Control": [
        "broken access control", "authorization", "idor", "access control"
    ],

    "A02 Cryptographic Failures": [
        "cryptographic failure", "weak encryption", "tls", "ssl", "encryption"
    ],

    "A03 Injection": [
        "injection", "sql injection", "xss", "cross-site scripting",
        "command injection", "ldap injection", "nosql injection"
    ],

    "A04 Insecure Design": [
        "insecure design", "threat modeling", "design flaw"
    ],

    "A05 Security Misconfiguration": [
        "security misconfiguration", "misconfiguration", "default credentials",
        "open port", "exposed service"
    ],

    "A06 Vulnerable and Outdated Components": [
        "vulnerable component", "outdated library", "dependency vulnerability",
        "supply chain component"
    ],

    "A07 Identification and Authentication Failures": [
        "authentication", "broken authentication", "session management",
        "login bypass", "credential stuffing"
    ],

    "A08 Software and Data Integrity Failures": [
        "software integrity", "supply chain", "code signing", "deserialization",
        "ci/cd", "dependency confusion"
    ],

    "A09 Security Logging and Monitoring Failures": [
        "logging failure", "insufficient logging", "monitoring",
        "alerting", "audit log"
    ],

    "A10 Server-Side Request Forgery (SSRF)": [
        "ssrf", "server-side request forgery"
    ]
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
                time.sleep(random.uniform(1.5, 3.5))

    except Exception as e:
        print(f"\nStopped early! Reason: {e}")
        print("Note: If you get a '429', Google has temporarily blocked your IP.")

if __name__ == "__main__":
    fetch_scholar_data()