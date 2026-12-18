from pathlib import Path
import sys
from collections import Counter

current_log = Path(input("Type the log path: "))

if current_log.is_file():
    with open(current_log, "r") as f:
        lines = [line.strip() for line in f]
else:
    print("Invalid log path")
    sys.exit(1)
    
log_messages = []
for line in lines:
    splitted_message = line.split()
    log_messages.append(splitted_message[2])

log_counter = Counter(log_messages)

for log_type, count in log_counter.most_common():
    print(log_type, count)
