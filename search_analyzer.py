import pandas as pd
import matplotlib.pyplot as plt
from scholarly import scholarly
import time
import csv
import random

# 1. Configuration
SEARCH_QUERY = '("web application" OR "web applications") AND ("automated security testing" OR "vulnerability scanner") AND ("OWASP" OR "Injection" OR "XSS" OR "SSRF" OR "CSRF")'
START_YEAR = 2020
OUTPUT_FILE = "scholar_results.csv"
UPDATE_EVERY = 100  # Note: This will now only affect console logging

# 2. Comprehensive Vulnerability Map
vuln_map = {
    "SQL Injection": ["sql injection", "sqli", "injection", "blind sql"],
    "XSS": ["xss", "cross-site scripting", "stored xss", "reflected xss", "dom xss"],
    "CSRF": ["csrf", "cross-site request forgery", "xsrf"],
    "Access Control/IDOR": ["access control", "authorization", "idor", "broken access", "privilege escalation"],
    "SSRF": ["ssrf", "server-side request forgery"],
    "RCE": ["rce", "remote code execution", "code injection", "command injection"],
    "Authentication": ["authentication", "broken auth", "session management", "credential stuffing", "mfa bypass"],
    "Sensitive Data": ["sensitive data", "exposure", "data leak", "cryptographic failure", "cleartext"],
    "Security Misconfiguration": ["misconfiguration", "default credentials", "directory listing", "unsecured s3", "cors misconfiguration"],
    "XXE": ["xxe", "xml external entity"],
    "Insecure Deserialization": ["deserialization", "untrusted data", "object injection"],
    "Business Logic Flaws": ["logic flaw", "logic error", "functional vulnerability", "workflow bypass"],
    "API Specific": ["bola", "mass assignment", "broken object level authorization", "api security", "shadow api"],
    "Software/Data Integrity": ["integrity failure", "dependency confusion", "supply chain", "insecure update"],
    "Insecure Design": ["insecure design", "threat modeling", "design flaw"],
    "Directory Traversal": ["path traversal", "directory traversal", "lfi", "rfi"],
    "DoS/DDoS": ["denial of service", "dos", "ddos", "algorithmic complexity attack"],
    "AI/LLM Vulnerabilities": ["prompt injection", "adversarial attack", "model inversion", "training data poisoning"]
}

def analyze_all_scholar_results():
    print(f"Starting search for: {SEARCH_QUERY}...")
    
    # Initialize stable tracking
    stats = {key: 0 for key in vuln_map.keys()}
    categories = list(stats.keys())
    
    # Prepare the Plot (Non-interactive)
    fig, ax = plt.subplots(figsize=(10, 8))
    bars = ax.barh(categories, [0]*len(categories), color='teal')
    plt.tight_layout()

    def update_plot(count, current_title):
        """Helper function to populate the bars at the end"""
        for bar, cat in zip(bars, categories):
            bar.set_width(stats[cat])
        ax.set_title(f"Final Analysis: {count} Papers Total\n(Year Range: {START_YEAR}-Present)")
        ax.set_xlabel("Frequency in Titles")
        ax.set_xlim(0, max(stats.values()) + 1)
        # No plt.draw() or plt.pause needed for end-only drawing

    try:
        search_query = scholarly.search_pubs(SEARCH_QUERY, year_low=START_YEAR)
        processed_count = 0

        with open(OUTPUT_FILE, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(["Title", "Year", "Found_Vulnerabilities"])

            for paper in search_query:
                title = paper['bib'].get('title', '').lower()
                year = paper['bib'].get('pub_year', 'Unknown')
                
                found_this_paper = []
                for vuln, keywords in vuln_map.items():
                    if any(k in title for k in keywords):
                        stats[vuln] += 1
                        found_this_paper.append(vuln)
                
                processed_count += 1
                writer.writerow([title, year, "|".join(found_this_paper)])

                # Only print progress to console
                if processed_count % 10 == 0:
                    print(f"[{processed_count}] papers processed...")

                # Essential sleep to avoid IP bans
                time.sleep(random.uniform(2, 4))

    except Exception as e:
        print(f"\nStopped early! Reason: {e}")

    # DRAW ONLY AT THE END
    print("\nFinalizing results and generating graph...")
    if processed_count > 0:
        update_plot(processed_count, "Search Complete")
        plt.show()
    else:
        print("No data collected to plot.")

if __name__ == "__main__":
    analyze_all_scholar_results()