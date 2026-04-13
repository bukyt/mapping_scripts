import pandas as pd
import matplotlib.pyplot as plt

# 1. Load your data
df = pd.read_csv('Systematic_Mapping_Data_Sheet.csv')

# 2. Define keyword map for classification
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

# 3. Analyze titles and notes to count occurrences
topic_counts = {topic: 0 for topic in keywords.keys()}
for _, row in df.iterrows():
    text = f"{str(row['Title'])} {str(row['Notes'])}".lower()
    for topic, terms in keywords.items():
        if any(term in text for term in terms):
            topic_counts[topic] += 1

# 4. Generate Visualization
topic_series = pd.Series(topic_counts).sort_values(ascending=True)
plt.figure(figsize=(10, 6))
topic_series.plot(kind='barh', color='#2c3e50')
plt.title('Distribution of Research Topics (2020-2026)', fontsize=14)
plt.xlabel('Number of Papers', fontsize=12)
plt.tight_layout()
plt.savefig('topic_distribution_chart.png')

# 5. Save the cleaned Sheet
df['Year'] = pd.to_numeric(df['Year'], errors='coerce').fillna(0).astype(int)
df.to_csv('Formatted_Mapping_Study_Sheet.csv', index=False)

print("Analysis Complete. Files generated: topic_distribution_chart.png, Formatted_Mapping_Study_Sheet.csv")