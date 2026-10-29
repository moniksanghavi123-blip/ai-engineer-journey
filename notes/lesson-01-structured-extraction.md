# Lesson 1: Structured extraction (messy text to clean fields)

## Why
Real data is messy ("inv #221 sharma trdrs ... 14,250 INR"). Code and databases need clean fields (vendor, total, currency). An AI model can read messy text like a human, but it answers in free text.

## Analogy
The model is a smart intern. You give the intern a form to fill in (schema), check the form (validation), and test the intern on practice invoices with known answers (eval).

## Key ideas
- The model returns TEXT, not data. Python sees a string.
- Pydantic (`BaseModel`) is the form. It checks fields and types and gives you a real object (`invoice.total` is a number).
- `format=Invoice.model_json_schema()` makes Ollama block any output that does not match the form, so you always get valid JSON.
- Validation checks SHAPE, not TRUTH. "sharma trdrs" and 7124 (wrong total) both passed validation.
- An eval is a list of (input, expected answer) pairs plus a score. It catches answers that are valid but wrong.
- `temperature=0` means the same input gives the same output, which makes failures reproducible.

## What I built
- `first_call.py`: sends invoice text to the model, validates, runs 7 tests, prints a score. Run with `uv run first_call.py <model>`.
- `explained_call.py`: the same core, line by line.

## What went wrong, and what it taught me
- The model copied the typo "sharma trdrs": prompt said "extract", so it copied. Adding "fix typos" fixed it. Prompts shift probabilities.
- A script edit silently did not apply (model name bug). Do not trust a change until the output proves it.
- Test 7 failed: the model added a "previous balance" (7124 instead of 2124). Fixed with one sentence in the prompt, then re-ran ALL tests (regression testing).
- Both models (qwen3.5:4b and gemma4:12b) scored 7/7. Bigger was not better, only slower. Use the smallest model that passes.

## Loop to remember
write a test, see it fail, find the cause, fix one thing, re-run everything.

## Self-quiz
1. What does the model return: text or data?
2. What does pydantic check, and what can it NOT check?
3. Why temperature 0 for extraction?
4. Why re-run all tests after one fix?
5. What is an eval?

## Explain it simply
AI models read messy text well but make confident mistakes. So I give the model a form to fill in, check the answer against rules, and score it against practice questions with known answers.
