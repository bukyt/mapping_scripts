import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the data
FILE_NAME = "scholar_results.csv"

try:
    df = pd.read_csv(FILE_NAME)
    print(f"Successfully loaded {len(df)} records from {FILE_NAME}")
except FileNotFoundError:
    print(f"Error: {FILE_NAME} not found. Make sure the file is in the same folder as this script.")
    exit()

def visualize_results(dataframe):
    # 2. Extract and count vulnerabilities
    # We split the strings by '|' and flatten the list
    all_vulns = []
    for row in dataframe['Found_Vulnerabilities'].dropna():
        if isinstance(row, str) and row.strip():
            # Split by the pipe character and strip whitespace
            parts = [v.strip() for v in row.split('|')]
            all_vulns.extend(parts)
    
    if not all_vulns:
        print("No vulnerabilities were found in the CSV to visualize.")
        return

    # Create a frequency series
    vuln_counts = pd.Series(all_vulns).value_counts().sort_values(ascending=True)

    # 3. Create the Visualization
    plt.figure(figsize=(12, 8))
    
    # Using a horizontal bar chart for better readability of long names
    colors = plt.cm.viridis(range(len(vuln_counts))) # Optional: Adds a color gradient
    vuln_counts.plot(kind='barh', color='teal', edgecolor='black')

    # Formatting
    plt.title("Frequency of Vulnerability Types in Research Papers (2020-2026)", fontsize=14, pad=20)
    plt.xlabel("Number of Mentions in Titles", fontsize=12)
    plt.ylabel("Vulnerability Category", fontsize=12)
    plt.grid(axis='x', linestyle='--', alpha=0.7)
    
    # Add data labels to the end of each bar
    for i, v in enumerate(vuln_counts):
        plt.text(v + 0.1, i, str(int(v)), color='black', va='center', fontweight='bold')

    plt.tight_layout()
    
    # Save the plot
    plt.savefig("vulnerability_analysis.png", dpi=300)
    print("Graph saved as 'vulnerability_analysis.png'")
    plt.show()

if __name__ == "__main__":
    visualize_results(df)