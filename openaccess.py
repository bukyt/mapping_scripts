import requests
from bs4 import BeautifulSoup
import time

# List of keywords that usually indicate a paywall
PAYWALL_KEYWORDS = ["purchase", "buy article", "rent this article", "login to access"]

def check_availability(url):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    
    try:
        # 1. Check if the link itself is a direct PDF
        if url.lower().endswith('.pdf'):
            return True, "Direct PDF Link"

        response = requests.get(url, headers=headers, timeout=15)
        if response.status_code != 200:
            return False, f"Error: {response.status_code}"

        soup = BeautifulSoup(response.text, 'html.parser')
        page_text = response.text.lower()

        # 2. Check for "Open Access" badges
        oa_indicators = ["open access", "full text open", "download pdf"]
        is_oa = any(indicator in page_text for indicator in oa_indicators)

        # 3. Double check for paywall markers
        # If it says "Download PDF" but also "Buy Article", it's likely not free.
        has_paywall = any(pw in page_text for pw in PAYWALL_KEYWORDS)

        if is_oa and not has_paywall:
            return True, "Open Access Detected"
        elif "pdf" in page_text and not has_paywall:
            return True, "Likely Free Fulltext"
        
        return False, "Paywalled or Abstract Only"

    except Exception as e:
        return False, f"Failed to reach site: {str(e)}"

def main():
    input_file = "available.txt"
    output_file = "available_studies.txt"
    
    # Read links from your notepad file
    with open(input_file, "r") as f:
        links = [line.strip() for line in f if line.strip()]

    print(f"Checking {len(links)} links... this will take a moment.")
    
    available_links = []

    for link in links:
        print(f"Checking: {link[:50]}...")
        is_free, reason = check_availability(link)
        
        if is_free:
            print(f"  [+] FOUND: {reason}")
            available_links.append(link)
        
        # Be nice to servers to avoid getting IP banned
        time.sleep(2)

    # Save results
    with open(output_file, "w") as f:
        for link in available_links:
            f.write(link + "\n")

    print(f"\nDone! Found {len(available_links)} free sources.")
    print(f"Saved to {output_file}")

if __name__ == "__main__":
    main()