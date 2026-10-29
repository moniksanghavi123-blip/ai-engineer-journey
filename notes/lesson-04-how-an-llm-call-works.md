# Lesson 4: How an LLM call really works

## Why
Forgetting, high cost, slowness and cut-off documents all come from five ideas. Knowing them means I can debug instead of guess.

## The five ideas
1. NO MEMORY. Every call starts from zero. Chat apps resend the whole conversation each time. Analogy: a goldfish with a notepad.
2. ROLES. user = me, assistant = earlier model replies, system = standing instructions that shape every answer.
3. TOKENS, NOT WORDS. The model reads and I am charged by tokens. Some languages (e.g. Hindi) need more tokens per word than English.
4. CONTEXT WINDOW. The maximum text (prompt + history + answer) the model sees at once. Overflow is cut off, usually silently. Analogy: a desk of fixed size.
5. COST AND SPEED follow token count. Local Ollama costs time; paid APIs cost money.

## What I built
- lesson4.py: four experiments (no memory, system prompt, tokens vs words, context window). Run: uv run lesson4.py
- helper ask(messages, **options) wraps chat() with temperature 0.

## Options I learned
- num_predict=1: limit how much the model generates
- num_ctx=N: size of the context window in tokens

## Practical rules
- To give a model "memory", keep a messages list and resend it.
- Put the most important instructions where they will not be cut off, and keep prompts short.
- Count tokens before sending large documents. Long inputs need chunking (Week 7: RAG).

## Self-quiz
1. Why does a chat app seem to remember me if the model has no memory?
2. What does the system role do?
3. Why can the same sentence cost more tokens in Hindi than in English?
4. What happens when input is bigger than the context window?
5. Why does token count matter even when the model is free and local?

## Explain it simply
An AI model forgets everything between calls, so apps resend the whole conversation each time. It reads in small pieces called tokens and can only see a limited amount at once. If you give it too much, it silently loses the rest.
