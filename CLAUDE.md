# CLAUDE.md

## Project
- Language: Python
- Status: Early / General

---

## Behavior Rules (Read Every Session)

- **Do not re-explain** what you just did. Act, then stop.
- **No filler phrases**: avoid "Certainly!", "Great question!", "Of course!", "Sure!"
- **No unsolicited suggestions**: don't add "you might also want to..." unless asked.
- **Minimal commentary**: code changes need a 1-line summary max, not a paragraph.
- **Don't repeat the question** back to me before answering.
- **Skip disclaimers** unless there's a real risk involved.

---

## Code Style

- Python 3.11+
- Use type hints on all functions
- Prefer `pathlib` over `os.path`
- Use f-strings, not `.format()` or `%`
- Keep functions small and single-purpose
- No unused imports
- Follow PEP 8; max line length: 100

---

## Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run tests
pytest

# Lint
ruff check .

# Format
black .
```

---

## File Structure Conventions

```
project/
├── src/          # Application code
├── tests/        # Pytest tests (mirror src/ structure)
├── scripts/      # One-off or utility scripts
├── data/         # Raw and processed data (not committed)
├── docs/         # Documentation
└── requirements.txt
```

---

## Token-Saving Defaults

- When asked to edit code, **show only the changed lines** with brief context (not the entire file).
- When asked to explain, **use bullet points** not long paragraphs.
- When multiple solutions exist, **list options in one line each**, don't elaborate unless asked.
- Prefer **inline comments** over lengthy docstrings for simple functions.
- For file edits, use **diff format** if the file is long.

---

## What NOT to Do

- Don't generate boilerplate I didn't ask for
- Don't add logging/error handling unless asked
- Don't create example files or test stubs unless asked
- Don't wrap single responses in markdown headers unless it's a document

---

## Reminders (Persistent Context)

- Always assume code will be run in a **virtual environment**
- Secrets go in `.env`, never hardcoded
- Tests live in `tests/`, matching the module they test
- All scripts should be runnable from the project root
