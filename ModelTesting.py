import time
import os
import pandas as pd
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, Settings
from llama_index.llms.ollama import Ollama
from llama_index.embeddings.huggingface import HuggingFaceEmbedding

# 1. Setup - Point to your data
DATA_DIR = "./data"
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)
    print(f"Please put your test documents in {DATA_DIR}")
    exit()

# 2. Configure your specific embedding model
print("Loading Embedding Model: all-MiniLM-L6-v2...")
Settings.embed_model = HuggingFaceEmbedding(model_name="sentence-transformers/all-MiniLM-L6-v2")

# 3. List of models you want to test
# Make sure you have pulled these first: 'ollama pull <model_name>'
MODELS_TO_TEST = ["mistral-small", "llama3.3:8b", "qwen3:7b", "phi4:14b"]

results = []

print("Indexing documents...")
documents = SimpleDirectoryReader(DATA_DIR).load_data()
index = VectorStoreIndex.from_documents(documents)

test_query = "Summarize the main points of these documents in 3 sentences."

for model_name in MODELS_TO_TEST:
    print(f"\n--- Testing Model: {model_name} ---")
    try:
        # Update LLM in settings
        Settings.llm = Ollama(model=model_name, request_timeout=120.0)
        query_engine = index.as_query_engine()

        # Start Timer
        start_time = time.time()
        response = query_engine.query(test_query)
        end_time = time.time()

        # Calculate metrics
        duration = end_time - start_time
        
        results.append({
            "Model": model_name,
            "Time (s)": round(duration, 2),
            "Response": str(response)[:200] + "..." # Snippet for preview
        })
        
        print(f"Success! Time: {round(duration, 2)}s")
        print(f"Response Snippet: {str(response)[:100]}...")

    except Exception as e:
        print(f"Error testing {model_name}: {e}")

# 4. Export Results
df = pd.DataFrame(results)
df.to_csv("benchmark_results.csv", index=False)
print("\n--- Benchmarking Complete! Results saved to benchmark_results.csv ---")
print(df[["Model", "Time (s)"]])