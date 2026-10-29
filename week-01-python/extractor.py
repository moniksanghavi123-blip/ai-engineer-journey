from ollama import chat
from pydantic import BaseModel, Field, ValidationError, field_validator


class Invoice(BaseModel):
    vendor: str
    total: float = Field(gt=0)
    currency: str

    @field_validator("vendor")
    @classmethod
    def clean_vendor(cls, v):
        v = v.strip()              # remove spaces at both ends
        if not v:
            raise ValueError("vendor is empty")
        return v

    @field_validator("currency")
    @classmethod
    def check_currency(cls, v):
        v = v.strip().upper()      # "inr" becomes "INR"
        if len(v) != 3 or not v.isalpha():
            raise ValueError("currency must be a 3-letter code")
        return v


PROMPT = (
    "Extract vendor, total (number only) and ISO currency code from this text. "
    "Correct obvious typos in the vendor name and use proper capitalization. "
    "The total is the final amount due for THIS invoice only. "
    "Do not include subtotals, advances or previous balances.\n\n{text}"
)


def extract_invoice(text, model="qwen3.5:4b", max_attempts=1):
    # The conversation so far. We add to it when the model makes a mistake.
    messages = [{"role": "user", "content": PROMPT.format(text=text)}]

    for attempt in range(1, max_attempts + 1):
        response = chat(
            model=model,
            messages=messages,
            format=Invoice.model_json_schema(),
            think=False,
            options={"temperature": 0},
        )
        raw = response.message.content

        try:
            return Invoice.model_validate_json(raw)      # good answer: hand it back
        except ValidationError as e:
            # bad answer: show the model what it said and why it was rejected
            messages.append({"role": "assistant", "content": raw})
            messages.append({"role": "user", "content": f"That answer was invalid: {e}. Fix it and answer again."})

    return None   # every attempt failed, so the caller decides what to do
