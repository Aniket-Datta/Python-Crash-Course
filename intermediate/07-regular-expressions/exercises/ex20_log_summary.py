# Pull the level and the message out of each log line with groups
import re

lines = [
    "[INFO] Program started",
    "[ERROR] File not found",
    "[INFO] Trying again",
    "[ERROR] Disk is full",
]

errors = 0
for line in lines:
    match = re.fullmatch(r"\[(\w+)\] (.+)", line)   # \[ and \] are real brackets
    if match:
        level = match.group(1)
        message = match.group(2)
        print(f"{level:<6} {message}")
        if level == "ERROR":
            errors += 1

print(f"Errors: {errors}")   # Errors: 2
