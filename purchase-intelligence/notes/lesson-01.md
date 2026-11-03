# Lesson 1: Structured Extraction (first reliable LLM call)

Goal: turn messy invoice text into clean, validated data using a local LLM.
Why it matters: every AI product that touches business data (invoices, forms,
support tickets) depends on getting structured, trustworthy output from a model.

---

## 1. Big idea

An LLM predicts the next piece of text. By default it returns free text, e.g.
"Sure! The vendor is Sharma Fresh Vegetables and the total is about 6140."
A program cannot safely use that. We need:

    messy text  ->  LLM  ->  JSON in an exact shape  ->  validation  ->  clean object

Two safety layers, both needed:
1. Constrain the model's output to our schema (Ollama `format=`).
2. Validate the result ourselves (Pydantic `model_validate_json`).
Rule: NEVER trust model output without validating it.

## 2. Vocabulary

- LLM: language model that generates text one token at a time.
- Token: a chunk of text (word piece). Models read and write tokens, not letters.
- Prompt: the input given to the model.
- System message: sets the model's role and rules ("you extract invoice data").
- User message: the actual input for this request (the invoice text).
- Temperature: randomness of token choice. 0 = most likely token always.
- Schema: a formal description of the shape of data (fields, types).
- Pydantic: Python library that defines schemas as classes and validates data.
- Validation: checking data matches the schema; raising an error if not.
- Ollama: tool that runs open models locally. Data never leaves your machine
  (important selling point for client privacy).
- uv: fast Python package/project manager. pyproject.toml records dependencies.

## 3. Project layout

    purchase-intelligence/
      src/schema.py        shape of the data (Pydantic models)
      src/extract.py       calls the model, returns a validated Invoice
      data/invoices/       sample inputs (and edge-case variants)
      tests/               automated checks (starts in Lesson 2)
      notes/               this revision log
      pyproject.toml       dependencies (created by uv)

## 4. schema.py explained

    class LineItem(BaseModel):      one row on an invoice
        name: str
        quantity: float
        unit: str = Field(description="kg, litre, piece, etc.")
        unit_price: float
        total: float

    class Invoice(BaseModel):       the whole invoice
        vendor: str
        invoice_number: str | None = None     optional: None is allowed
        date: str = Field(description="YYYY-MM-DD")
        items: list[LineItem]                 list of rows (like a child table)
        grand_total: float

- BaseModel turns a class into a validator: wrong/missing types raise errors.
- Field(description=...) documents a field AND is sent to the model as a hint.
- `str | None = None` means optional. Without it, a field is REQUIRED.
- Database analogy: Invoice = parent table, LineItem = child table.

Known weaknesses (fixed in Lesson 2):
- date is a plain str, so "banana" passes.
- grand_total is required, which forces the model to invent a value if the
  invoice has none.
- Nothing checks that items add up to the total.

## 5. extract.py explained

    ollama.chat(
        model=MODEL,                          which local model to use
        messages=[system, user],              role/rules + the invoice text
        format=Invoice.model_json_schema(),   Pydantic class -> JSON schema;
                                              Ollama restricts output to it
        options={"temperature": 0},           repeatable output
    )
    Invoice.model_validate_json(response.message.content)
        parses the JSON string AND validates it; raises ValidationError if bad.

- `sys.argv[1]` = first command-line argument (the file path).
- `if __name__ == "__main__":` runs only when executed directly, not imported.
- `uv run python ...` runs inside the project's environment.

Why the system prompt says "never guess missing values": models try to be
helpful and will fill gaps with plausible inventions. Telling it not to helps
but does NOT guarantee it, so we also need checks in code.

## 6. Experiments and what they teach

### Experiment 1: messy date ("14th Oct 26")
Expected: model usually outputs 2026-10-14, but it is guessing, not computing.
Lessons:
- Schema controls type, not meaning. `str` accepts garbage.
- DD/MM vs MM/DD ambiguity is a real risk with Indian invoices.
Fix: parse and normalise dates in code; reject unparseable dates.

### Experiment 2: missing Total line
Expected: model outputs 6140 (summed itself) or 0.
Lessons:
- A required field forces the model to hallucinate when data is absent.
- For money, "I couldn't find it" must be a valid answer.
Fix: make grand_total optional; compute the total in code from items; compare
to the printed total; flag mismatches. (Mismatch detection is a product feature.)

### Experiment 3: temperature 1.2 vs 0
Expected: at 1.2 the 5 hashes mostly differ; at 0 they match (or nearly).
Lessons:
- Temperature = randomness of next-token choice.
- Extraction/classification: use 0. Brainstorming/creative: higher.
- "Near-deterministic": GPU floating-point can cause tiny rare differences.

### My own observations (fill in after running)
1. Date result:
2. Total result:
3. Hash results:

## 7. Common errors

- "model not found": run `ollama list`, set MODEL in extract.py to a listed name.
- Connection error: Ollama server not running; start the Ollama app/service.
- ValidationError: model output didn't match schema. This is the safety net
  working. Read the error: it names the field that failed.
- ModuleNotFoundError: you ran `python` instead of `uv run python`.

## 8. Key takeaways

1. LLM output is untrusted input, like user input on a web form. Validate it.
2. Design schemas so "not found" is allowed; never force the model to invent.
3. Do deterministic work (math, dates, units) in code, not in the model.
4. Use temperature 0 for extraction.
5. Local models = client data stays private = a selling point.

## 9. Self-quiz (answer from memory, then check above)

1. Why do we need BOTH format= and model_validate_json?
2. Why is a required grand_total a bug?
3. What does temperature change, and what value for extraction?
4. Why should totals be computed in code rather than by the model?
5. What does `str | None = None` mean?

## 10. Next: Lesson 2 (making extraction trustworthy)

- Optional totals, real date parsing, unit normalisation.
- Arithmetic checks (items sum vs printed total) with flags.
- A small test set with expected answers and automated tests (pytest).

## Open questions / things I didn't understand
-
