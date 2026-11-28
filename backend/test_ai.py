#bestand dat .env inleest en drie waarden ophaalt met os.getenv(...), een client maakt: OpenAI(base_url=..., api_key=..., model=...) en één vraag stelt en het antwoord print.

import os
from dotenv import load_dotenv
from openai import OpenAI

#hieronder de code voor inlezen en drie waarden ophaalt.
a = load_dotenv()
for key in ["LLM_BASE_URL", "LLM_API_KEY", "LLM_MODEL"]:
    value = os.getenv(key)
    

#making a client with the values from .env...
client = OpenAI(
    base_url=os.getenv("LLM_BASE_URL"),
    api_key=os.getenv("LLM_API_KEY")
)

# Example usage
response = client.chat.completions.create(
    model=os.getenv("LLM_MODEL"),
    messages=[
        {"role": "user", "content": "What is the capital of Belgium?"}
    ]
)
print(response.choices[0].message.content)