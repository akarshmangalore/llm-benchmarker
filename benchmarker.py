import os
import time
import pandas as pd
from groq import Groq



client = Groq(api_key=os.environ["GROQ_API_KEY"])

MODELS = [
    "llama-3.1-8b-instant",
    "llama-3.3-70b-versatile",
]

PROMPTS = [
    "Explain supply chain disruption in 2 sentences.",
    "What is machine learning? Explain in 2 sentences.",
    "What are the benefits of AI in logistics? Answer in 2 sentences."
]

def benchmark_model(model, prompt):
    start = time.time()
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=150
        )
        elapsed = round(time.time() - start, 2)
        output = response.choices[0].message.content.strip()
        word_count = len(output.split())
        return {
            "Model": model,
            "Prompt": prompt[:40] + "...",
            "Response Time (s)": elapsed,
            "Word Count": word_count,
            "Output": output
        }
    except Exception as e:
        print(f"Error for {model}: {e}")
        return {
            "Model": model,
            "Prompt": prompt[:40] + "...",
            "Response Time (s)": None,
            "Word Count": None,
            "Output": str(e)
        }

if __name__ == "__main__":
    results = []
    for prompt in PROMPTS:
        for model in MODELS:
            print(f"Testing {model}...")
            results.append(benchmark_model(model, prompt))
    df = pd.DataFrame(results)
    df.to_csv("results.csv", index=False)
    print(df[["Model", "Prompt", "Response Time (s)", "Word Count"]].to_string(index=False))