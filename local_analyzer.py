import os
import pandas as pd
from llama_cpp import Llama

# --- SETTINGS (From your Chat Script) ---
MODEL_PATH = "C:/Users/joona/ylikool/magister/teine/masterseminar/L3-8B-Lunaris-v1-Q4_K_M.gguf"
CUDA_PATH = "C:/Program Files/NVIDIA GPU Computing Toolkit/CUDA/v12.6/bin"
INPUT_CSV = "scholar_results.csv"
OUTPUT_CSV = "Systematic_Mapping_Data_Sheet.csv"

if os.path.exists(CUDA_PATH):
    os.add_dll_directory(CUDA_PATH)

# --- INITIALIZE LLM (Using your exact Chat Script parameters) ---
print(f"--- Loading Model: {MODEL_PATH} ---")
llm = Llama(
    model_path=MODEL_PATH,
    n_gpu_layers=33, 
    n_ctx=16384,     
    verbose=False  # Set to False to stop the performance logs from spamming
)

def extract_metadata(row):
    print(f"Analyzing: {row['Title'][:60]}...")
    
    # Updated prompt: Removed <|begin_of_text|> to fix the duplicate warning
    # and strictly followed your Llama 3 format.
    prompt = f"""<|start_header_id|>system<|end_header_id|>
You are a data extraction bot for a Systematic Mapping Study. 
Extract information from the provided title and abstract.
STRICT RULES:
1. RESEARCH_FOCUS: Identify the primary vulnerability or area (e.g., XSS, SQLi, Broken Access Control).
2. METHODOLOGY: Identify the technical approach (e.g., LLM-augmented DAST, Static Analysis, Hybrid).
3. NOTES: Provide EXACTLY one sentence summarizing the core finding or tool result. No preamble.
Format: FOCUS: [text] | METHOD: [text] | NOTES: [text]<|eot_id|>
<|start_header_id|>user<|end_header_id|>
Title: {row['Title']}
Abstract: {row['Abstract']}<|eot_id|>
<|start_header_id|>assistant<|end_header_id|>
"""
    
    output = llm(
        prompt, 
        max_tokens=200, 
        stop=["<|eot_id|>", "<|start_header_id|>"], 
        temperature=0.1 # Lower temperature for more factual extraction
    )
    
    return output["choices"][0]["text"].strip()

# --- RUN ANALYSIS ---
def run_analysis():
    if not os.path.exists(INPUT_CSV):
        print(f"Error: {INPUT_CSV} not found!")
        return

    df = pd.read_csv(INPUT_CSV)
    
    # Apply extraction
    results = []
    for index, row in df.iterrows():
        analysis = extract_metadata(row)
        results.append(analysis)
    
    df['Extraction'] = results
    
    # Split the results into clean columns for your 4-page report table
    # This uses a regex to separate the FOCUS, METHOD, and NOTES
    try:
        df[['Focus', 'Method', 'Notes']] = df['Extraction'].str.extract(r'FOCUS: (.*?) \| METHOD: (.*?) \| NOTES: (.*)')
    except:
        print("Warning: Some rows failed to parse perfectly into columns.")

    # Save final sheet
    final_df = df[['Title', 'Year', 'Focus', 'Method', 'Notes', 'Link']]
    final_df.to_csv(OUTPUT_CSV, index=False)
    print(f"\n--- Done! Results saved to {OUTPUT_CSV} ---")

if __name__ == "__main__":
    run_analysis()