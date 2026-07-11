import os
import json
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_summary(article):
    with open("prompts/summarization_rules.json", "r") as file:
        rules_data = json.load(file)

    rules = "\n".join(rules_data["rules"])

    prompt = f"""
You are an accurate news article summarizer.

Follow these rules:
{rules}

Return output exactly in this format:

One-Line Summary:
...

One-Paragraph Summary:
...

Key Takeaways:
- ...
- ...
- ...
- ...
- ...

Article:
{article}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content