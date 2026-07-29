
from google import genai
from google.genai import types

client = genai.Client(api_key="OPENAI_API_KEY")

response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents="What is coding?",
    config=types.GenerateContentConfig(
        system_instruction="You are Jarvis, a helpful AI assistant."
    )
)

print(response.text)