from pathlib import Path
import sys

current_log = Path(input("Type the log path: "))

if current_log.is_file():
    with open(current_log, "r") as f:
        lines = [line.strip() for line in f]
else:
    print("Invalid log path")
    sys.exit(1)