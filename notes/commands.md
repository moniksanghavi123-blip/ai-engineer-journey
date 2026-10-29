# Commands cheat sheet

## Models
- `ollama list` : models installed
- `ollama run qwen3.5:4b "question"` : quick test
## Python (uv)
- `uv run file.py` : run a script in the project environment
- `uv add package` : install a library
- `uv add --dev pytest` : install a dev-only tool
- `uv run python -m pytest -v` : run all tests
## Eval
- `uv run first_call.py qwen3.5:4b` : run the invoice exam with a chosen model
## Docker / database
- `docker start pgvector` : start Postgres after a restart
- `docker ps` : what is running
## Git
- `git status --short` : what changed
- `git add . && git commit -m "message" && git push` : save to GitHub
