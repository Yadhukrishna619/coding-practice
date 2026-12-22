# Python Log Analyzer

A beginner-friendly cybersecurity project built with Python to analyze log files, identify important events, and detect repeated failed login attempts.

## Features

- Reads log entries from text files.
- Counts INFO, WARNING, and ERROR messages.
- Detects failed login attempts.
- Extracts IPv4 addresses associated with failed logins.
- Identifies repeated failed login attempts.
- Generates a security analysis report in the terminal.

## Technologies Used

- Python 3
- Regular Expressions (`re`)
- Collections (`Counter`)
- File Handling

## Project Structure

```text
Python-Log-Analyzer/
├── log_analyzer.py
├── sample.log
└── README.md
```

## How to Run

1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run:

```bash
python log_analyzer.py
```

The program reads the `sample.log` file and displays an analysis report.

## Example Detection

The analyzer identifies IP addresses with three or more failed login attempts and displays a security alert.

Example:

```text
[ALERT] 192.168.1.105 has 3 failed login attempts!
```

## Concepts Learned

- Python file handling
- Regular expressions
- Dictionaries and counters
- String processing
- Log analysis
- Basic security event detection

## Limitations

This is an educational log analysis tool. It uses simple keyword matching and a basic IPv4 pattern. It does not validate IP addresses, correlate events across multiple files, or provide real-time monitoring.

## Disclaimer

This project is intended for educational and defensive cybersecurity purposes. The included log file contains sample data and does not represent real system activity.

## Author

Yadhukrishna619

GitHub: [Yadhukrishna619](https://github.com/Yadhukrishna619)