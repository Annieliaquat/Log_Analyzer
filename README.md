# Log Analyzer

## Overview
This project is a command-line log analyzer that processes server log files and produces useful insights such as:
- Top requested endpoints
- Status code distribution
- Slowest endpoints
- Count of malformed log lines

It is designed to handle real-world messy logs with inconsistent formats and malformed entries.

---

## How to Install

Install dependencies:

bash
pip install -r requirements.txt
```

---

## How to Generate Test Logs

```bash
python scripts\generate_logs.py
```

---

## How to Run the Analyzer

```bash
python main.py logs\sample.log
```

---

## How to Run Tests

```bash
python -m pytest
```

---

## Features

- Handles multiple log formats
- Supports JSON and text logs
- Gracefully skips malformed lines
- Tracks error and status distributions
- Computes slowest endpoints

---

## Notes

The system is designed to **never crash on malformed input**. Instead, it skips invalid lines and continues processing.