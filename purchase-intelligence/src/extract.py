import json
import sys

import ollama
from pydantic import ValidationError

from checks import check_invoice
from schema import Invoice

MODEL = "qwen3.5:4b"  # change to whichever model you have: run `ollama list`
MAX_ATTEMPTS = 3

SYSTEM_PROMPT = (
    "You extract data from restaurant purchase invoices. "
    "Copy values exactly as printed. Return only data present in the text. "
    "Never guess or calculate missing values; use null instead."
)


def extract_invoice(text: str) -> Invoice:
    last_problem = "unknown"
    for attempt in range(1, MAX_ATTEMPTS + 1):
        response = ollama.chat(
            model=MODEL,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": text},
            ],
            format=Invoice.model_json_schema(),
            options={"temperature": 0},
            think=False,  # don't let a reasoning model burn its output on thinking
        )
        content = response.message.content

        if not content or not content.strip():
            last_problem = (
                f"empty response (done_reason={response.done_reason}, "
                f"thinking_present={bool(response.message.thinking)})"
            )
            print(f"[attempt {attempt}/{MAX_ATTEMPTS}] {last_problem}", file=sys.stderr)
            continue

        try:
            return Invoice.model_validate_json(content)
        except ValidationError as error:
            last_problem = f"validation failed: {error.errors()[0]['msg']}"
            print(f"[attempt {attempt}/{MAX_ATTEMPTS}] {last_problem}", file=sys.stderr)

    raise RuntimeError(f"Extraction failed after {MAX_ATTEMPTS} attempts. Last problem: {last_problem}")


if __name__ == "__main__":
    text = open(sys.argv[1]).read()
    invoice = extract_invoice(text)
    flags, computed = check_invoice(invoice)
    print(json.dumps(invoice.model_dump(), indent=2))
    print(f"\nComputed total (our code): {computed}")
    print("FLAGS:" if flags else "No flags: invoice is consistent.")
    for flag in flags:
        print(" -", flag)
