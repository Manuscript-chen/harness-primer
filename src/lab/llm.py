from openai import OpenAI

client = OpenAI(base_url="http://127.0.0.1:11434/v1", api_key="Ollama")
MODEL = "qwen3.5:4b"