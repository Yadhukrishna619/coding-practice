# Python Port Scanner

A beginner-friendly TCP port scanner built using Python.

## Features
- Scans a predefined list of TCP ports.
- Checks whether ports are open or closed.
- Uses Python's built-in socket module.
- Uses a connection timeout.
- Currently restricted to localhost (127.0.0.1).

## Technologies Used
- Python 3
- Socket module

## How to Run
Open PowerShell in the repository directory and run:

```powershell
python ".\Python\Cybersecurity\Python-Port-Scanner\port_scanner.py"
```

## Example Output
```text
Target: 127.0.0.1
Port 21   : CLOSED
Port 80   : CLOSED
Port 8080 : OPEN
```

## Learning Outcomes
- Understanding TCP ports.
- Using Python sockets.
- Understanding connection timeouts.
- Learning basic network scanning concepts.

## Safety
This project is configured for localhost testing. Only scan systems and networks for which you have explicit authorization.
