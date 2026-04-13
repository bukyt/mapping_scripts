import pandas as pd
import matplotlib.pyplot as plt

# Load Data
df = pd.read_csv('Systematic_Mapping_Data_Sheet.csv')
df['Year'] = pd.to_numeric(df['Year'], errors='coerce').fillna(0).astype(int)

keywords = {
    "LLM/AI": ["llm", "machine learning", "ai", "generative ai"],
    "SQLi": ["sqli", "sql injection", "code injection"],
    "XSS": ["xss", "cross-site scripting"],
    "Authentication": ["authentication", "broken auth"],
    "CSRF": ["csrf"],
    "Access Control": ["access control", "authorization", "idor"],
    "SLR/Mapping": ["systematic literature review", "systematic mapping"],
    "SSRF": ["ssrf"]
}

topic_counts = {t: 0 for t in keywords.keys()}
years = sorted([y for y in df['Year'].unique() if 2020 <= y <= 2026])
trend_data = {y: {t: 0 for t in keywords.keys()} for y in years}

for _, row in df.iterrows():
    text = f"{row['Title']} {row['Notes']}".lower()
    for topic, terms in keywords.items():
        if any(term in text for term in terms):
            topic_counts[topic] += 1
            if row['Year'] in trend_data:
                trend_data[row['Year']][topic] += 1

# --- FINAL SUMMARY PRINT ---
print("\n" + "="*30)
print("TOTAL TOPIC SUMMARY")
print("="*30)
sorted_counts = sorted(topic_counts.items(), key=lambda x: x[1], reverse=True)
for topic, count in sorted_counts:
    print(f"{topic: <15}: {count} papers")

print("\n" + "="*30)
print("YEARLY BREAKDOWN")
print("="*30)
trend_df = pd.DataFrame(trend_data).T
print(trend_df)
print("="*30)

# (Visualization code stays the same)
trend_df.plot(kind='line', marker='o', figsize=(10,5)).get_figure().savefig('trends.png')