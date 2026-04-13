import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Create the folder for charts
output_folder = 'charts'
os.makedirs(output_folder, exist_ok=True)

# 1. Load and Filter Data
file_path = 'exclusion - Formatted_Mapping_Study_Sheet(4).csv'
df = pd.read_csv(file_path)

# Identify the 'INCLUDED' column and filter for primary studies
included_col = [c for c in df.columns if 'INCLUDED' in c.upper()][0]
df_included = df[df[included_col].astype(str).str.strip().str.upper() == 'TRUE'].copy()

# 2. Categorization Logic
def categorize_focus(text):
    text = str(text).lower()
    if 'sql' in text: return 'SQL Injection'
    elif 'xss' in text or 'cross-site scripting' in text: return 'Cross-Site Scripting (XSS)'
    elif 'scanning' in text or 'scanner' in text or 'assessment' in text: return 'Vuln. Scanning & Assessment'
    elif 'access control' in text: return 'Access Control'
    elif 'dependencies' in text: return 'Dependencies / Supply Chain'
    elif 'threat modeling' in text: return 'Threat Modeling'
    elif 'automated security testing' in text: return 'Automated Security Testing'
    elif 'firewalls' in text: return 'Firewall Inspection'
    else: return 'Other'

def categorize_method(text):
    text = str(text).lower()
    if 'machine learning' in text or 'reinforcement learning' in text: return 'AI / Machine Learning'
    elif 'grammar' in text or 'algorithm' in text or 'string match' in text: return 'Algorithms & Grammars'
    elif 'comparative' in text or 'framework' in text or 'ontology' in text: return 'Frameworks & Analysis'
    elif 'proxy' in text or 'scanner' in text or 'scanning' in text or 'burp' in text or 'nessus' in text: return 'Automated Scanning Tools'
    elif 'black-box' in text: return 'Black-box Testing'
    else: return 'Other / Unspecified'

df_included['Focus_Category'] = df_included['Focus'].apply(categorize_focus)
df_included['Method_Category'] = df_included['Method'].apply(categorize_method)

# Set global visual style
sns.set_theme(style="whitegrid")

# --- CHART 1: Publications per Year (Bar Chart) ---
plt.figure(figsize=(8, 5))
year_counts = df_included['Year'].value_counts().sort_index()
ax = sns.barplot(x=year_counts.index.astype(int), y=year_counts.values, palette="viridis")
plt.title('Publications per Year', fontsize=14)
plt.xlabel('Year', fontsize=12)
plt.ylabel('Number of Publications', fontsize=12)
plt.yticks(range(0, int(year_counts.max()) + 2))
# Annotate bars with counts
for p in ax.patches:
    ax.annotate(f'{int(p.get_height())}', (p.get_x() + p.get_width() / 2., p.get_height()),
                ha='center', va='bottom', fontsize=11, xytext=(0, 5), textcoords='offset points')
plt.tight_layout()
plt.savefig(os.path.join(output_folder, 'pubs_per_year.png'), dpi=300)
plt.close()

# --- CHART 2: Focus Areas (Horizontal Bar Chart) ---
plt.figure(figsize=(10, 6))
focus_counts = df_included['Focus_Category'].value_counts()
sns.barplot(y=focus_counts.index, x=focus_counts.values, palette="mako")
plt.title('Distribution of Research Focus Areas', fontsize=14)
plt.xlabel('Number of Publications', fontsize=12)
plt.xticks(range(0, int(focus_counts.max()) + 2))
plt.tight_layout()
plt.savefig(os.path.join(output_folder, 'focus_areas.png'), dpi=300)
plt.close()

# --- CHART 3: Method Types (Pie Chart) ---
plt.figure(figsize=(8, 8))
method_counts = df_included['Method_Category'].value_counts()
plt.pie(method_counts.values, labels=method_counts.index, autopct='%1.1f%%', 
        startangle=140, colors=sns.color_palette("Set2"))
plt.title('Distribution of Research Methods', fontsize=14)
plt.tight_layout()
plt.savefig(os.path.join(output_folder, 'methods_distribution.png'), dpi=300)
plt.close()

# --- CHART 4: Heat Map (Year vs Focus Area) ---
plt.figure(figsize=(10, 6))
heatmap_data = pd.crosstab(df_included['Focus_Category'], df_included['Year'].astype(int))
sns.heatmap(heatmap_data, annot=True, cmap="YlGnBu", cbar_kws={'label': 'Number of Publications'}, 
            fmt='g', linewidths=.5)
plt.title('Heatmap: Research Focus Evolution over Time', fontsize=14)
plt.xlabel('Year', fontsize=12)
plt.ylabel('Focus Category', fontsize=12)
plt.tight_layout()
plt.savefig(os.path.join(output_folder, 'heatmap_year_focus.png'), dpi=300)
plt.close()

print(f"All charts have been generated and saved in the '{output_folder}' folder.")