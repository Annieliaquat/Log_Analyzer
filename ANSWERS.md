# ANSWERS.md

## 1. How to run the project

Install dependencies:
```bash
pip install -r requirements.txt
```

Generate logs:
```bash
python scripts\generate_logs.py
```

Run the tool:
```bash
python main.py logs\sample.log
```

Run tests:
```bash
python -m pytest
```

---

## 2. Stack choice

I used Python because it is well-suited for text processing, log parsing, and quick CLI tool development.

Python provides:
- Strong support for string manipulation and regex
- Easy handling of inconsistent and malformed data
- Simple CLI execution without extra frameworks

### Why not other stacks:
- Java/C#: Too verbose for this kind of parsing task, and haven't used them often
- Node.js: Less efficient for complex parsing and data aggregation

---

## 3. One real edge case handled

### Edge case: malformed log lines and inconsistent formats

Handled in:
- `parser.py` → `parse_line()` function

### What is handled:
- Empty lines
- Partial log entries
- Broken JSON logs
- Incorrect formats that do not match expected pattern

### Behavior:
Instead of crashing, the system:
- Returns `None` for invalid lines
- Skips them safely
- Counts them as malformed entries

### Why this matters:
Without this handling, a single bad line could crash the entire program. Instead, the system remains stable and continues processing valid logs.

---

## 4. AI usage

AI (ChatGPT) was used in the following areas:

### Used for:
- Creating regex for log parsing
- Debugging pytest import errors
- Improving robustness of malformed log handling



## 5. Honest gap

One limitation of this project is that it does not support streaming optimization for extremely large log files.

### Current limitation:
- Processes logs in memory
- Stores parsed results in lists/dictionaries



### Improvement plan:
- Implement streaming processing (line-by-line aggregation)
- Add memory-efficient generators
- Optimize for large-scale production use