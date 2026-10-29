# Glossary (plain words)

- **LLM**: a model that predicts the next piece of text, one step at a time.
- **Token**: a small piece of text the model reads and writes (not exactly a word).
- **Embedding**: a list of numbers that captures a token's meaning; similar meanings sit close together.
- **Attention**: how the model looks at the whole input together to judge context.
- **Prompt**: instructions you give the model. It shifts which output is most likely.
- **Temperature**: randomness in picking the next piece. 0 = same answer every time. Only matters when several answers are reasonable.
- **Schema**: the shape of the answer you accept (fields and types).
- **Pydantic**: Python library that checks data against a schema and converts it.
- **Validation**: checking shape and rules. It cannot check truth.
- **Eval**: test list with known answers plus a score, run on the real model.
- **Regression testing**: re-running everything after a change to check nothing else broke.
- **Hallucination**: the model confidently inventing something not in the input.
- **Mock / fake**: a stand-in for the real model used in tests.
- **monkeypatch**: pytest tool that swaps something for a fake during one test.
- **Ollama**: program that runs models locally on my Mac.
- **pgvector**: Postgres extension for vector search (used from Week 6).
