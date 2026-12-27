
from openai import OpenAI
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Check environment variables
print("BASE_URL:", os.getenv("BASE_URL"))
print("API_KEY loaded:", bool(os.getenv("API_KEY")))
print("MODEL:", os.getenv("MODEL"))

calling_client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

response = calling_client.chat.completions.create(
    model=os.getenv("MODEL"),
    messages=[
        {
            "role": "user",
            "content": "Tell me something about India"
        }
    ]
)

print(response.choices[0].message.content)
