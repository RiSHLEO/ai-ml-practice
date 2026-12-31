from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

expenses = [
    "Paid 320 for biryani at Paragon",
    "Uber to the airport 780",
    "KSEB electricity bill 1450",
]

INSTRUCTIONS = """You sort expenses into categories.
Use only: food, travel, bills, shopping, other.
Answer with one word only."""

for expense in expenses:
    response = client.responses.create(
        model="gpt-6-luna",
        reasoning={"effort": "none"},
        instructions=INSTRUCTIONS,
        input=expense,
    )

    cost = response.usage.input_tokens / 1_000_000 * 0.10 + response.usage.output_tokens / 1_000_000 * 0.50
    print(f"{expense} | {response.output_text} | {cost:.7f}")
