# Log File Analyzer

A beginner Python project that analyzes server login logs to detect suspicious activity, 
such as repeated failed login attempts that may indicate a brute-force attack.

## What it does
- Reads a log file line by line
- Counts failed login attempts grouped by IP address
- Flags any IP with 3 or more failed attempts as a possible brute-force attack
- Saves the findings to a report.txt file

## Files
- `log_analyzer.py` — the main script
- `sample.log` — example log file used for testing
- `report.txt` — generated report (created after running the script)

## How to run it
1. Make sure `sample.log` is in the same folder as `log_analyzer.py`
2. Run: `python log_analyzer.py`
3. Check `report.txt` for the results

## Example output
=== Log Analysis Report ===

Failed login attempts by IP:
192.168.1.10: 3 failed attempts
⚠️ WARNING: Possible brute-force attack from 192.168.1.10
10.0.0.5: 2 failed attempts

## What I learned
- Reading and parsing text files in Python
- Using dictionaries to count and group data
- Basic pattern detection used in security log analysis (SOC-style thinking)

## Next steps
- Add detection for successful logins after failures (could indicate a successful breach)
- Support real log formats (Apache, SSH, Windows Event Logs)
- Add command-line arguments to specify which log file to analyze
