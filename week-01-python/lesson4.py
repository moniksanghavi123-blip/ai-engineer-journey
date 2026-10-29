from ollama import chat

MODEL = "qwen3.5:4b"


def ask(messages, **options):
    return chat(
        model=MODEL,
        messages=messages,
        think=False,
        options={"temperature": 0, **options},
    )


# ---- EXPERIMENT 1: the model has no memory ----
print("=== 1. No memory ===")
r1 = ask([{"role": "user", "content": "My name is Asha. Remember it."}])
print("Call 1 reply:", r1.message.content.strip())

# A brand new call: nothing from call 1 is sent
r2 = ask([{"role": "user", "content": "What is my name?"}])
print("Call 2 (separate call):", r2.message.content.strip())

# Same question, but now WE resend the history. This is what chat apps do.
history = [
    {"role": "user", "content": "My name is Asha. Remember it."},
    {"role": "assistant", "content": r1.message.content},
    {"role": "user", "content": "What is my name?"},
]
r3 = ask(history)
print("Call 3 (history resent):", r3.message.content.strip())

# ---- EXPERIMENT 2: the system role changes behaviour ----
print("\n=== 2. System prompt ===")
q = "Explain what a database index is."
plain = ask([{"role": "user", "content": q}])
styled = ask([
    {"role": "system", "content": "You are a patient teacher. Answer in exactly 2 short sentences using a kitchen analogy."},
    {"role": "user", "content": q},
])
print("Without system prompt:", len(plain.message.content.split()), "words")
print("With system prompt:", len(styled.message.content.split()), "words")
print(styled.message.content.strip())

# ---- EXPERIMENT 3: tokens are not words ----
print("\n=== 3. Tokens vs words ===")
texts = {
    "English short": "The invoice total is fourteen thousand rupees.",
    "English x10": "The invoice total is fourteen thousand rupees. " * 10,
    "Hindi": "चालान की कुल राशि चौदह हज़ार रुपये है।",
}
for name, t in texts.items():
    r = ask([{"role": "user", "content": t}], num_predict=1)   # num_predict=1: don't generate a long answer
    print(f"{name:14} words: {len(t.split()):3}  prompt tokens: {r.prompt_eval_count}")

# ---- EXPERIMENT 4: the context window is a desk of fixed size ----
print("\n=== 4. Context window ===")
filler = "The weather in the city was pleasant and the market was busy. " * 80
prompt = "The secret code is 4417.\n\n" + filler + "\n\nWhat is the secret code? Reply with the number only."
for ctx in [4096, 256]:
    r = ask([{"role": "user", "content": prompt}], num_ctx=ctx)
    print(f"window {ctx:5} -> answer: {r.message.content.strip()!r}   prompt tokens seen: {r.prompt_eval_count}")
