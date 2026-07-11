import os
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_summary(article, language="English"):
    with open("prompts/summarization_rules.json", "r") as file:
        rules_data = json.load(file)

    rules = "\n".join(rules_data["rules"])

    prompt = f"""
You are an accurate news article summarizer.

Rules:
{rules}

Generate the complete final output in this language: {language}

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
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content