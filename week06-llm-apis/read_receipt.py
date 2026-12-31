import base64
from pydantic import BaseModel
from dotenv import load_dotenv
from openai import OpenAI
from pathlib import Path
from typing import Literal

load_dotenv()
client = OpenAI()
image = base64.b64encode((Path(__file__).parent / "receipt.png").read_bytes()).decode()

sum_total = 0

class Item(BaseModel):
    name: str
    price: float

class Receipt(BaseModel):
    shop: str | None
    date: str | None
    items: list[Item]
    tax: float | None
    total: float
    category: Literal["food", "travel", "bills", "shopping", "subscriptions", "other"]

INSTRUCTIONS = """Extract the details from this receipt. Dates on the receipt are written as DD/MM/YYYY."""

response = client.responses.parse(
    model="gpt-6-luna",
    reasoning={"effort": "none"},
    instructions=INSTRUCTIONS,
    input=[{
        "role": "user",
        "content": [
            {"type": "input_text", "text": "Here is the receipt."},
            {"type": "input_image", "image_url": f"data:image/png;base64,{image}"},
        ],
    }],
    text_format=Receipt,
)

receipt = response.output_parsed
print(f"{receipt.shop} | {receipt.date} | {receipt.total}")

for item in receipt.items:
    print(f"{item.name} | {item.price}")
    sum_total += item.price

taxed_total = round(sum_total + (receipt.tax or 0), 2)

if taxed_total == receipt.total:
    print("OK")
else:
    print("Check this one")