# Lesson 2: Functions and loops

## Why
One invoice is easy. A real job has thousands. Write the logic once, reuse it.

## Analogy
A function is a recipe card. A loop is "make this recipe for every order in the list".

## Key ideas
- `def extract_invoice(text):` defines the reusable block. Nothing runs until you call it.
- `return` hands the result back so the caller can use it.
- `for t in texts:` runs the same code once per item.
- Because pydantic makes `total` a real number, you can aggregate it (like SQL SUM). But validation cannot know that adding INR to USD is meaningless. That is a business rule I must write myself.

## What I built
- `lesson2.py`: extract_invoice() function plus a loop over 3 invoices.

## Self-quiz
1. What is the difference between defining and calling a function?
2. What does `return` do?
3. Why did adding up totals work only after pydantic?
4. What check can validation NOT do for mixed currencies?
5. What changes when I add a 4th invoice to the list?

## Explain it simply
I put the extraction into a function and ran it in a loop, so the same code handles one invoice or a thousand.
