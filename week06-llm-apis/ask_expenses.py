import json
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()


TOOLS = [
    {
        "type": "function",
        "name": "get_total",                               # same name as your Python function
        "description": "Get total spent on one category.",   # how the model decides when to use it
        "parameters": {                                      # the inputs it needs
            "type": "object",
            "properties": {
                "category": {"type": "string", "enum": ["food", "travel", "bills", "shopping", "subscriptions", "other"]},
            },
            "required": ["category"],
            "additionalProperties": False,
        },
        "strict": True,
    },

    {
        "type": "function",
        "name": "get_budget_left",
        "description": "Get how many rupees are left in one category's budget this month. A negative number means over budget.",
        "parameters": {
            "type": "object",
            "properties": {
                "category": {"type": "string", "enum": ["food", "travel", "bills", "shopping", "subscriptions", "other"]},
            },
            "required": ["category"],
            "additionalProperties": False,
        },
        "strict": True,
    },
]



questions = [
    "What's the capital of France?",
    "Which categories am I over budget in?",
    "Which category did I go over budget in, and how much did I spend on it?",
]

EXPENSES = [
    {"shop": "Paragon", "amount": 320, "category": "food"},
    {"shop": "Netflix", "amount": 649, "category": "subscriptions"},
    {"shop": None, "amount": 200, "category": "travel"},
    {"shop": "Greenleaf Mart", "amount": 614.25, "category": "food"},
    {"shop": "Lulu", "amount": 2500, "category": "shopping"},
    {"shop": None, "amount": 450, "category": "food"},
]

BUDGETS = {"food": 1500, "travel": 2000, "bills": 3000, "shopping": 2000, "subscriptions": 1000, "other": 1000}

INSTRUCTIONS = "Answer in one short sentence. The amounts are in rupees."

def get_total(category):
    total_amount = sum(
        expense.get("amount", 0) 
        for expense in EXPENSES 
        if expense.get("category") == category
    )
    return total_amount

def get_budget_left(category):
    return BUDGETS[category] - get_total(category)

FUNCTIONS = {"get_total": get_total, "get_budget_left": get_budget_left}

def ask(question):
    messages = [{"role": "user", "content": question}]
    for _ in range(5): 
        # 1. ask: the model picks a tool  # 3. ask again: now it has the result, so it can answer
        response = client.responses.create(
            model="gpt-6-luna",
            reasoning={"effort": "none"},
            instructions=INSTRUCTIONS,
            input=messages,
            tools=TOOLS,
        )
        messages += response.output                         # keep what it asked for

        calls = [item for item in response.output if item.type == "function_call"]
        if not calls:                        # no tools wanted: it's finished
            return response.output_text

        for item in calls:
            print("  tool:", item.name, item.arguments)
            args = json.loads(item.arguments)           # text -> dictionary
            result = FUNCTIONS[item.name](**args)       # run your function
            messages.append({
                "type": "function_call_output",
                "call_id": item.call_id,                # which request this answers
                "output": str(result),
            })

    return "Sorry, I couldn't work that out."

for question in questions:
    print(f"{question} -> {ask(question)}")