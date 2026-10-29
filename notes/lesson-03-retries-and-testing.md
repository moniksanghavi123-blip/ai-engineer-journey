# Lesson 3: Retries, rules, and testing without the model

## Why
The model sometimes returns a bad answer (e.g. negative total). The program must not accept it, must try again, and must give up cleanly if it keeps failing.

## Key ideas
- Rules: `Field(gt=0)` rejects non-positive totals. `field_validator` can clean (strip, upper) or reject (raise ValueError) a field.
- `try / except ValidationError`: attempt, and if a rule breaks, handle it instead of crashing.
- Retry with feedback: append the model's bad answer and the error to `messages`, then ask again. At temperature 0, retrying with the same input just repeats the same answer.
- `return None` after max attempts: let a human check it. Never silently return bad data.
- Testing: replace the real `chat` with a fake that returns chosen answers (`monkeypatch.setattr`). Tests run in milliseconds, free, offline.
- Two kinds of testing: my CODE (pytest + fake model, fast) vs the MODEL's answers (eval + real model, slower).

## What I built
- `extractor.py`: Invoice with rules, extract_invoice() with retry loop.
- `tests/test_extractor.py`: 3 tests for retry logic. `tests/test_models.py`: 7 tests for the rules.

## What went wrong, and what it taught me
- 6 tests failed because test_models.py tested rules the code did not have yet. A failing test means: the code does not yet behave as described. Write test, watch it fail, write code to pass.

## Self-quiz
1. Why include the error message when retrying?
2. What does `return None` mean, and why is it better than returning a guess?
3. What does monkeypatch do?
4. What is the difference between testing my code and testing the model?
5. What does a failing test tell me?

## Explain it simply
I wrapped the model so bad answers are rejected, retried with feedback, and abandoned cleanly. I tested that logic with a fake model so it runs instantly without any AI.
