# Python Network Packet Analyzer

A Python-based cybersecurity project that analyzes network packets from PCAP capture files using Scapy.

## Overview

The Network Packet Analyzer reads offline packet capture files (`.pcap`) and extracts useful network information, including source and destination IP addresses, protocols, and port numbers.

It also generates basic statistics to help understand the network traffic captured in the file.

## Features

- Read and analyze offline PCAP files.
- Identify TCP, UDP, and ICMP packets.
- Extract source and destination IP addresses.
- Display source and destination port numbers.
- Count packets by protocol.
- Identify the top source IP addresses.
- Identify the top destination IP addresses.
- Display total packets analyzed.

## Technologies Used

- Python 3
- Scapy
- Collections module
- Pathlib module

## Project Structure

```text
Python-Network-Packet-Analyzer/
│
├── packet_analyzer.py
├── requirements.txt
├── README.md
│
└── samples/
    └── sample.pcap
```

## Installation

Clone the repository and navigate to the project directory.

Install the required dependency:

```bash
python -m pip install -r requirements.txt
```

## Usage

Run the analyzer:

```bash
python packet_analyzer.py
```

Enter the path to a PCAP file when prompted.

Example:

```text
samples/sample.pcap
```

The program displays packet details and protocol statistics.

## Sample Test Results

The included sample capture contains five artificial packets.

| Protocol | Packets |
|---|---:|
| TCP | 2 |
| UDP | 2 |
| ICMP | 1 |
| Total | 5 |

## Concepts Learned

- Network packet analysis
- TCP/IP networking fundamentals
- IP addressing
- Network protocols
- Packet parsing using Scapy
- Python modules and data structures
- Basic network traffic statistics

## Limitations

- Currently supports offline PCAP file analysis.
- Does not capture live network traffic.
- Does not perform deep packet inspection.
- Does not identify malicious traffic automatically.
- Only displays basic packet and protocol information.

## Disclaimer

This project is intended for educational and defensive cybersecurity purposes. Analyze only packet captures that you own or have permission to inspect.

## Author

Yadhukrishna619

GitHub: https://github.com/Yadhukrishna619