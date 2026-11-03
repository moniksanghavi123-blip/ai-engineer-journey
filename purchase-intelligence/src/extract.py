import json
import sys

import ollama

from schema import Invoice

MODEL = "qwen3.5:4b"  # change to whichever model you have: run `ollama list`

SYSTEM_PROMPT = (
    "You extract data from restaurant purchase invoices. "
    "Return only data present in the text. Never guess missing values."
)


def extract_invoice(text: str) -> Invoice:
    response = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": text},
        ],
        format=Invoice.model_json_schema(),  # constrains output to our schema
        options={"temperature": 0},          # least random = most repeatable
    )
    return Invoice.model_validate_json(response.message.content)


if __name__ == "__main__":
    text = open(sys.argv[1]).read()
    invoice = extract_invoice(text)
    print(json.dumps(invoice.model_dump(), indent=2))
