
---
# ACTUAL RESULTS (my real run) and Lesson 2b: Robustness

## A. What happened when I ran the three invoices

1. sample_messy_date.txt -> PASS
   Date "14th Oct 26" came out as 2026-10-14. The model extracted the text and
   OUR validator (dateutil, dayfirst=True) normalised it. Division of labour working.
   No flags, computed total 6140.0 matched printed 6140.0.

2. sample_no_total.txt -> CRASH (ValidationError: Invalid JSON, input_value='')
   The model returned an EMPTY string. Pydantic correctly rejected it, so the
   safety net worked, but our program died with an ugly traceback.
   Cause NOT confirmed. Candidates:
     a) a "thinking" model used up its output on reasoning, leaving content empty
     b) constrained-output grammar struggled with the new optional (null) field
     c) a one-off flaky generation
   Fix: retry + log why + think=False (see section B). Diagnostics will tell
   which candidate it was.

3. sample_bad_math.txt -> PASS (and the useful kind of pass)
   Flags raised:
     - Line 'Onion': 60 x 32 = 1920 but invoice says 1950
     - Items add up to 6170 but printed total is 6140
   Our code computed 6170.0 independently. This is the sellable feature:
   "this invoice does not add up, and here is exactly where".

## B. New idea: model output can be EMPTY or INVALID, so plan for failure

Real systems treat the model like an unreliable network service:
- It can return nothing.
- It can return malformed or schema-breaking output.
- It can be slow, or time out.
Production code must handle every one of these without crashing.

Pattern used: retry loop with logging.

    for attempt in 1..MAX_ATTEMPTS:
        call model
        if empty            -> log why, try again
        try validate        -> success: return it
        except ValidationError -> log why, try again
    after the last attempt   -> raise a CLEAR error (not a raw traceback)

Why log to stderr: stdout is for results (can be piped into other tools),
stderr is for diagnostics. Keeping them separate is standard practice.

What the logged fields mean:
- response.done_reason: why generation stopped ("stop" = finished normally,
  "length" = hit a token limit before finishing).
- response.message.thinking: hidden reasoning text from reasoning models.
  If thinking is present and content is empty, thinking ate the output.
- think=False: asks Ollama not to run the reasoning step.

Retry caveat: at temperature 0 the same input usually gives the same output,
so retrying identical input only fixes flaky/transient failures. If a failure
is deterministic, change something on retry: simplify the prompt, shorten the
input, switch model, or raise temperature slightly (e.g. 0.3) on later attempts.
That is a possible Lesson 3+ improvement.

## C. Vocabulary added

- stderr vs stdout: error/diagnostic stream vs normal result stream.
- Retry loop: try again a limited number of times before giving up.
- Graceful failure: fail with a clear message and enough detail to debug,
  not a crash.
- done_reason: why the model stopped generating.
- Thinking model: model that produces hidden reasoning before its answer.
- Transient vs deterministic failure: one-off glitch vs fails every time.

## D. Key takeaways

1. A crash on empty output is not a bug in Pydantic, it is Pydantic protecting us.
   The bug was OUR missing failure handling.
2. Treat the model like an unreliable external service: retries, logging,
   clear errors.
3. Log WHY something failed. "It failed" is useless; "empty response,
   done_reason=length, thinking present" tells you what to fix.
4. Flags are the product. The bad-math run is exactly what a client buys.
5. Unverified cause = say so. We recorded candidates and added diagnostics
   instead of pretending to know. Same discipline applies in production debugging.

## E. Self-quiz

1. Why did the program crash on the no-total invoice, and why was Pydantic right to refuse?
2. What do stdout and stderr each carry in our script?
3. Why might retrying at temperature 0 not help? Name two things you could change on a retry.
4. What does done_reason tell you?
5. Why is "log the reason for failure" more valuable than "retry silently"?

## F. My observations after the fix (fill in)
- Did no_total succeed on attempt 1?
- stderr lines seen (done_reason / thinking_present):
- grand_total value (null or 6140.0):
- pytest result:

## Open questions / things I didn't understand
-
