from pydantic import BaseModel, Field, ValidationError


class Invoice(BaseModel):
    vendor: str
    total: float = Field(gt=0)   # NEW: a rule. total must be greater than 0
    currency: str


# Pretend these are replies from the model: the first is bad, the second is good
answers = [
    '{"vendor": "A", "total": -5, "currency": "INR"}',
    '{"vendor": "A", "total": 5, "currency": "INR"}',
]

for attempt, raw in enumerate(answers, start=1):
    try:
        invoice = Invoice.model_validate_json(raw)       # try to turn the text into an Invoice
        print("Attempt", attempt, "OK:", invoice)
        break                                            # it worked, so stop the loop
    except ValidationError as e:                         # it broke a rule, so do this instead of crashing
        print("Attempt", attempt, "rejected:", e.errors()[0]["msg"])
