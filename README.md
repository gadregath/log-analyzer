# Log Analyzer

- Python script for analyzing log files, identifying severity levels, and generating statistical summaries

## Features

- Accepts and validates the log file path
- Supports DEBUG, INFO, WARNING, ERROR, and CRITICAL levels
- Skips empty and malformed log entries based on date, severity level, and field count
- Filters log entries by a specified date range
- Validates the provided date range
- Identifies the most frequent log level and message
- Counts and ranks log levels by frequency
- Displays a formatted statistical report with the total number of matching log entries

## Requirements

- Python 3.9 or higher
- No external dependencies

## Usage

- Run the command `python log_analyzer.py` in the terminal.
- Enter the path to the log file.
- Enter the start and final dates in `YYYY-MM-DD` format.

## Supported Log Format

```text
2026-12-19 18:42:00 ERROR File not found
```