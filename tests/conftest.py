import os

# Must be set before src.ai is imported, since OpenAI() validates the key at init time.
os.environ.setdefault("OPENAI_API_KEY", "test-key-not-real")
