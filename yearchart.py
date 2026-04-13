import pandas as pd
import matplotlib.pyplot as plt

# 1. Load and clean the data
df = pd.read_csv('Systematic_Mapping_Data_Sheet.csv')
df['Year'] = pd.to_numeric(df['Year'], errors='coerce').fillna(0).astype(int)

# 2. Define the topic keywords
keywords = {
    "XSS": ["xss", "cross-site scripting"],
    "SQLi": ["sqli", "sql injection", "code injection"],
    "CSRF": ["csrf"],
    "SSRF": ["ssrf"],
    "Access Control": ["access control", "authorization", "idor", "broken access"],
    "Authentication": ["authentication", "broken auth", "session management"],
    "LLM/AI": ["llm", "machine learning", "ai", "generative ai"],
    "SLR/Mapping": ["systematic literature review", "systematic mapping"]
}

# 3. Create a pivot table for yearly trends
years = sorted([y for y in df['Year'].unique() if 2020 <= y <= 2026])
trend_data = {year: {topic: 0 for topic in keywords.keys()} for year in years}

for _, row in df.iterrows():
    year = int(row['Year'])
    if year in trend_data:
        text = f"{str(row['Title'])} {str(row['Notes'])}".lower()
        for topic, terms in keywords.items():
            if any(term in text for term in terms):
                trend_data[year][topic] += 1

trend_df = pd.DataFrame(trend_data).T

# 4. Generate the Trend Chart
plt.figure(figsize=(12, 7))
for topic in trend_df.columns:
    plt.plot(trend_df.index, trend_df[topic], marker='o', label=topic, linewidth=2)

plt.title('Security Research Trends by Year (2020-2026)', fontsize=16)
plt.xlabel('Year', fontsize=12)
plt.ylabel('Number of Papers', fontsize=12)
plt.xticks(years)
plt.legend(title='Topics', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()

plt.savefig('topic_trends_chart.png')
trend_df.to_csv('research_trends_summary.csv')