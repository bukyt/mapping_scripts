import pandas as pd
import requests
import io
from bs4 import BeautifulSoup
from pypdf import PdfReader  # Updated to modern 'pypdf'
import time

# Configuration
INPUT_CSV = "exclusion - Formatted_Mapping_Study_Sheet(1).csv"
OUTPUT_FILE = "verified_4plus_pages.txt"
MIN_PAGES = 4

def get_pdf_page_count(url):
    """Attempts to find a PDF and return the page count."""
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    try:
        # If it's a direct PDF link (like ResearchGate example)
        if url.lower().endswith('.pdf'):
            response = requests.get(url, headers=headers, timeout=20)
            if response.status_code == 200:
                with io.BytesIO(response.content) as f:
                    reader = PdfReader(f)
                    return len(reader.pages)
            return None

        # If it's a landing page (IEEE, Springer, ACM)
        response = requests.get(url, headers=headers, timeout=20)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Look for the citation PDF meta tag (standard for academic sites)
        pdf_meta = soup.find('meta', attrs={'name': 'citation_pdf_url'})
        if pdf_meta and pdf_meta.get('content'):
            pdf_url = pdf_meta['content']
            # Recursive check on the direct link
            return get_pdf_page_count(pdf_url)

        return None
    except Exception:
        return None

def main():
    # Load your mapping sheet
    df = pd.read_csv(INPUT_CSV)

    # Filter: Only check rows where no exclusion flag is currently set to TRUE
    # and we haven't already marked it as 'INCLUDED' or 'SHORTER THAN 4 PAGES'
    mask = (
        (df['BOOK'] == False) & 
        (df['NOT ON TOPIC'] == False) & 
        (df['NOT ENGLISH'] == False) &
        (df['NOT DESIGN SCIENCE OR ENGINEERING'] == False) &
        (df['SHORTER THAN 4 PAGES'] == False)
    )
    
    candidates = df[mask]
    print(f"Found {len(candidates)} candidates to check.")

    results = []

    for index, row in candidates.iterrows():
        url = row['Link']
        print(f"Checking: {url[:50]}...")
        if(row['INCLUDED'] == False):
            print("  [SKIP] Already marked as NOT INCLUDED.")
            continue
        page_count = get_pdf_page_count(url)
        
        if page_count:
            if page_count >= MIN_PAGES:
                print(f"  [PASS] {page_count} pages.")
                results.append(f"{url} | Pages: {page_count}")
            else:
                print(f"  [FAIL] {page_count} pages.")
        else:
            results.append(f"{url}")
        
        # Delay to avoid getting blocked by publishers
        time.sleep(2)

    # Save final list
    with open(OUTPUT_FILE, "w") as f:
        f.write("\n".join(results))

    print(f"\nFinished! Results saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()