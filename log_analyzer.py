from pathlib import Path
import sys
from collections import Counter
from datetime import datetime

current_log = Path(input("Type the log path: "))

if current_log.is_file():
    with open(current_log, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f]
else:
    print("Invalid log path")
    sys.exit(1)

log_date = []    
log_type = []
log_message = []
for line in lines:
    splitted_log = line.split()
    if len(splitted_log) >= 4:
        if splitted_log[2] in ("DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"):
            try:
                log_date.append(datetime.strptime(splitted_log[0], "%Y-%m-%d"))
            except ValueError:
                continue
            log_type.append(splitted_log[2])
            log_message.append(" ".join(splitted_log[3:]))

        else:
            continue
    else:
        continue
    
try:
    start_date = datetime.strptime(input("Start date: ").strip(), "%Y-%m-%d")
    final_date = datetime.strptime(input("Final date: ").strip(), "%Y-%m-%d")
    if start_date > final_date:
        raise ValueError("Start date must not exceed final date")
except ValueError as error:
    print(error)
    sys.exit(1)

valid_log_levels = Counter()
most_common_message = Counter()

for date, log, message in zip(log_date, log_type, log_message):
    if start_date <= date <= final_date:
        valid_log_levels[log] += 1
        most_common_message[message] += 1

formatted_print = ""

for log_level, log_ocurrances in valid_log_levels.most_common():
    formatted_print += f"{log_level:20}{log_ocurrances:11}\n"

if not valid_log_levels:
    print("No log entries in this period")
else:
    print(f"""
Most common log level: {valid_log_levels.most_common(1)[0][0]}
Most common message: {most_common_message.most_common(1)[0][0]}
------------------------------------
{"Log level":20}{"Occurrences":>11}
------------------------------------
{formatted_print}
------------------------------------
{"Total":20}{sum(valid_log_levels.values()):11}""")