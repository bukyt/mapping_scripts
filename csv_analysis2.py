import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the data
FILE_NAME = "ExcFormatted_Mapping_Study_Sheet.csv"

try:
    df = pd.read_csv(FILE_NAME)
except FileNotFoundError:
    print(f"Error: {FILE_NAME} not found.")
    exit()

def map_to_category(text):
    """Maps raw focus strings to a known set of vulnerability categories."""
    text = str(text).upper()
    
    # Define your mapping logic here
    mapping = {
        "SQL Injection (SQLi)": ["SQL INJECTION", "SQLI"],
        "Cross-Site Scripting (XSS)": ["XSS", "CROSS-SITE SCRIPTING", "CROSS SITE SCRIPTING"],
        "Access Control": ["ACCESS CONTROL", "AUTHORIZATION", "BROKEN ACCESS"],
        "Injection (General/Other)": ["INJECTION"], # Catches other types of injection
        "Vulnerability Detection/Scanners": ["SCANNER", "DETECTION", "FRAMEWORK", "METRICS"],
        "Authentication": ["AUTHENTICATION", "LOGIN"],
        "CSRF": ["CSRF", "CROSS-SITE REQUEST FORGERY"],
        "Cloud/API Security": ["CLOUD", "API", "MICROSERVICES"]
    }
    
    found_categories = []
    for category, keywords in mapping.items():
        if any(kw in text for kw in keywords):
            found_categories.append(category)
    
    # If no keywords match, label as Other
    return found_categories if found_categories else ["Other/General Research"]

def visualize_results(dataframe):
    # 2. Filter for only INCLUDED studies
    included_df = dataframe[dataframe['INCLUDED'].astype(str).str.upper() == 'TRUE'].copy()
    
    # 3. Extract, map, and flatten
    all_mapped_vulns = []
    for row in included_df['Focus'].dropna():
        categories = map_to_category(row)
        all_mapped_vulns.extend(categories)
    
    if not all_mapped_vulns:
        print("No categories found to visualize.")
        return

    # Create frequency series
    vuln_counts = pd.Series(all_mapped_vulns).value_counts().sort_values(ascending=True)

    # 4. Create the Visualization
    plt.figure(figsize=(10, 6))
    
    # Clean teal bars
    vuln_counts.plot(kind='barh', color='#2b928f', edgecolor='black')

    # Formatting
    plt.title("Grouped Vulnerability Categories (Included Studies)", fontsize=14, pad=20)
    plt.xlabel("Number of Papers", fontsize=12)
    plt.ylabel("Category", fontsize=12)
    plt.grid(axis='x', linestyle='--', alpha=0.6)
    
    # Add data labels
    for i, v in enumerate(vuln_counts):
        plt.text(v + 0.1, i, str(int(v)), va='center', fontweight='bold')

    plt.tight_layout()
    plt.savefig("grouped_vulnerability_analysis.png", dpi=300)
    print("Chart generated successfully: 'grouped_vulnerability_analysis.png'")
    plt.show()

if __name__ == "__main__":
    visualize_results(df)