
# Python File Integrity Monitor

A beginner-friendly cybersecurity tool that monitors files using SHA-256 hashing and detects unauthorized file changes.

## Features

- Generates SHA-256 hashes for files.
- Creates and stores a baseline of file hashes.
- Detects modified files.
- Detects newly added files.
- Detects deleted files.
- Displays an integrity report.
- Uses Python's built-in libraries.

## Technologies Used

- Python 3
- hashlib
- pathlib
- json

## Project Structure

File-Integrity-Monitor/
- file_integrity_monitor.py
- baseline.json
- monitored_files/
  - sample.txt
- README.md

## How to Run

Open PowerShell in the repository directory and execute:

```powershell
python ".\Python\Cybersecurity\File-Integrity-Monitor\file_integrity_monitor.py"
```

## How It Works

1. Create a baseline of the monitored files.
2. The program calculates SHA-256 hashes.
3. Hashes are stored in a JSON file.
4. During an integrity check, current hashes are compared with baseline hashes.
5. The program reports added, modified and deleted files.

## Learning Outcomes

- Understanding cryptographic hashing.
- Using SHA-256 in Python.
- Working with JSON files.
- Understanding file integrity monitoring.
- Learning basic cybersecurity monitoring concepts.

## Security Note

This project is intended for educational and local testing purposes. Protect the baseline file from unauthorized modification. A compromised baseline can undermine integrity checks.
