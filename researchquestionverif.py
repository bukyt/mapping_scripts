import pandas as pd
import re
from collections import Counter

# 1. Load and clean the data
df = pd.read_csv('Systematic_Mapping_Data_Sheet.csv')
df['Year'] = pd.to_numeric(df['Year'], errors='coerce')

# Combine text fields for searching keywords
df['Combined_Text'] = (
    df['Focus'].fillna('') + " " + 
    df['Method'].fillna('') + " " + 
    df['Notes'].fillna('')
).str.lower()

# --- RQ1: Publication Trends & Venues ---
def extract_venue(link):
    if pd.isna(link): return 'Unknown'
    link = str(link).lower()
    if 'ieeexplore' in link: return 'IEEE Xplore'
    if 'springer' in link: return 'Springer'
    if 'acm.org' in link: return 'ACM'
    if 'sciencedirect' in link or 'elsevier' in link: return 'ScienceDirect'
    return 'Other/Regional'

df['Venue'] = df['Link'].apply(extract_venue)
venue_stats = df['Venue'].value_counts()
yearly_counts = df.groupby('Year').size()

# --- RQ2: Tools and Techniques ---
tools_to_find = ['OWASP ZAP', 'Burp Suite', 'Nessus', 'Acunetix', 'Arachni', 'OpenVAS', 'CodeQL']
techs_to_find = ['AI', 'LLM', 'Machine Learning', 'Fuzzing', 'SAST', 'DAST', 'IAST', 'Static Analysis']

def find_mentions(text, search_list):
    return [item for item in search_list if item.lower() in text]

tool_mentions = Counter([t for sub in df['Combined_Text'].apply(lambda x: find_mentions(x, tools_to_find)) for t in sub])
tech_mentions = Counter([t for sub in df['Combined_Text'].apply(lambda x: find_mentions(x, techs_to_find)) for t in sub])

# --- RQ3 & RQ5: Effectiveness & Limitations (Snippets) ---
# Filter for notes that contain quantitative improvements or common problems
performance_notes = df[df['Combined_Text'].str.contains(r'(\d+%|\d+x|outperform|speedup|detection rate)', regex=True)]
limitation_notes = df[df['Combined_Text'].str.contains(r'(false positive|logic|limit|manual|gap)', regex=True)]

# --- RQ4: Standards ---
standards_to_find = ['OWASP', 'Top 10', 'NIST', 'ISO', 'CVE', 'CWE']
standard_mentions = Counter([s for sub in df['Combined_Text'].apply(lambda x: find_mentions(x, standards_to_find)) for s in sub])

# --- PRINT FINAL REPORT ---
print("="*40)
print("RQ1: PUBLICATION VENUES")
print(venue_stats)

print("\n" + "="*40)
print("RQ2: TOP TOOLS MENTIONED")
for tool, count in tool_mentions.most_common(5):
    print(f"- {tool}: {count} papers")

print("\nRQ2: TOP TECHNIQUES")
for tech, count in tech_mentions.most_common(5):
    print(f"- {tech}: {count} papers")

print("\n" + "="*40)
print("RQ4: STANDARDS REFERENCED")
print(standard_mentions)

print("\n" + "="*40)
print("RQ3 & RQ5: KEY FINDINGS (EXAMPLES)")
print("Effectiveness Snippet:", performance_notes['Notes'].iloc[2][:150], "...")
print("Limitation Snippet:", limitation_notes['Notes'].iloc[4][:150], "...")