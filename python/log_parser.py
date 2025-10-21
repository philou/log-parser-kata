# Input: a list of strings (log lines).
# Each entry starts with one of [DEBUG] [INFO] [WARN] [ERROR].
# Config: a current min_level to filter entries.
# Output: the list of lines for all entries with level ≥ min_level.
# Multiline: If an entry is selected, include its following lines up 
#   to (but not including) the next line that starts with [LEVEL].
def filter_logs(logs, level):
    levels = ["DEBUG", "INFO", "WARN", "ERROR", "DISABLED"]
    level_index = levels.index(level)
    filtered = []
    for log in logs:
        for i in range(level_index, len(levels)):
            if log.startswith(f"[{levels[i]}]"):
                filtered.append(log)
                break
    return filtered