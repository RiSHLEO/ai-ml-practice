from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()                 # reads key from .env
client = OpenAI()             # finds the key by itself

response = client.responses.create(
    model="gpt-6-luna",
    reasoning={"effort": "none"},
    instructions="You are a travel guide. Answer in one short sentence.",
    input="What is Kannur famous for?",
)

print(response.output_text)
print(response.usage.input_tokens, response.usage.output_tokens)