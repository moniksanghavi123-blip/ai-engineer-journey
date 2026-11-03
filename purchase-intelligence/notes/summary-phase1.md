# Phase 1 summary: reading one invoice reliably

## The product
Reads a vendor invoice and tells the restaurant owner if the numbers are wrong.

## The pipeline (everything we built fits one of these boxes)
    invoice text -> AI reads it -> form validated -> maths checked -> flags
                    (model)        (schema.py)       (checks.py)
- AI: reads messy text. It is the ONLY AI step.
- schema.py: the form. Rejects missing boxes and garbage (e.g. date "banana"),
  and cleans dates to YYYY-MM-DD. Plain code.
- checks.py: recomputes the maths and raises flags. Plain code.
- extract.py: connects the stages; retries if the AI returns nothing.
- tests/: practice exams that prove schema.py and checks.py still work.
  They check OUR code, not the AI. They run in about a second.

## What happened to us
1. Built the pipeline. Real run caught: Onion 60 x 32 = 1920 but invoice said
   1950, and items summed to 6170 vs printed 6140. This is the sellable output.
2. invoice_number started coming back null. The checker flagged it, so the
   problem was loud, not silent.
3. Hunt for the cause. Three things had changed since it worked:
   thinking mode off, schema descriptions, and the prompt wording.
   - Sticky note on the form ("usually labelled Invoice No"): still null.
     So the form was not the cause.
   - Same AI, same form, same invoice, ONLY the prompt differed:
       old prompt  -> SFV-2291 (correct)
       new prompt ("... use null instead") -> null
     So the "use null instead" sentence caused it.
4. Fix: put the old sentence back, then re-test all four invoices.

## Lessons
1. AI reads, code decides. Maths, dates and rules go in plain code.
2. Never trust AI output unchecked. Validate it.
3. Instructions to an AI have side effects. Test every prompt change.
4. Change ONE thing at a time, or you cannot find the cause.
5. Make failures loud (flags), never silent (blank values in a database).
6. The checker finds inconsistency, not every misread. If the AI misreads
   1920 as 1590 the flag blames the invoice, not the AI. Measuring how often
   the AI reads correctly is Phase 2.

## Commands I use
    uv run python src/extract.py data/invoices/FILE.txt   run one invoice
    uv run pytest -q                                      run the practice exams
    git add . && git commit -m "message"                  save a checkpoint

## Check yourself
1. Which stage uses AI? Which use plain code?
2. Why reject "banana" at the schema stage?
3. Why did the sticky note not fix the blank invoice number?
4. Why did the decisive test only change the prompt?

## Open item
- sample_no_total: with the null wording removed, does the AI invent a total
  (6140.0) or leave it null? Result: (fill in)

## Next: Phase 2 - measure accuracy
Make a set of invoices with known-correct answers, score the AI against them,
and get a real number ("reads 95% correctly").

## Update: invoice number fallback (resolved)
- Removing "use null instead" fixed 3 of 4 invoices. sample_no_total still
  returned a null invoice_number even though "Invoice No: SFV-2291" was printed.
  The prompt was A cause, not THE cause: always test every sample, not one.
- Fix: src/fallbacks.py searches the raw text for a labelled invoice number
  (regular expression). extract.py uses it only when the AI returns null.
- Pattern: AI tries first -> plain code fallback -> flag if both fail.
- Result: all 4 sample invoices correct; 19 tests pass.
- Bug caught by my own test: first pattern missed "Inv. No." (period after Inv).
