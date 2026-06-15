# LLM Benchmarker

A Python tool that benchmarks Large Language Models (LLMs) on response time and output quality using the Groq API.

## What it does
- Sends the same prompts to multiple LLM models simultaneously
- Measures response time and word count for each model
- Saves full results to a CSV file for further analysis

## Models Tested
- llama-3.1-8b-instant
- llama-3.3-70b-versatile

## Tech Stack
- Python
- Groq API
- Pandas

## Setup
1. Install dependencies: `pip install groq pandas python-dotenv`
2. Add your Groq API key to a `.env` file: `GROQ_API_KEY=your_key_here`
3. Run: `python benchmarker.py`

## Output
A comparison table printed to terminal and saved to `results.csv`