# Network Health Monitor

A beginner-friendly Python project for Ubuntu that checks basic network health from the terminal.

This project was created to practice Python, Ubuntu terminal usage, and basic networking concepts such as IP addresses, DNS, ping, ports, and connectivity.

## Features

- Show local network information
- Check internet connectivity
- Test ping latency to common websites
- Scan common local ports
- Save results to a log file
- Beginner-friendly code structure

## Why I Built This

I built this project because I want to study computer science, networking, or software engineering at an international university. This project shows that I can learn independently, use Linux tools, write Python code, organize a project, and explain my work clearly.

## What I Learned

- How to use Python on Ubuntu
- How to run terminal commands from Python
- How IP addresses and DNS work
- How ping can be used to test connectivity
- What network ports are
- How to save logs to a file
- How to structure a GitHub project

## Project Structure

```text
network-health-monitor/
├── README.md
├── requirements.txt
├── main.py
├── network_tools/
│   ├── __init__.py
│   ├── ip_info.py
│   ├── ping_check.py
│   ├── port_scanner.py
│   └── logger.py
└── sample_output.txt
```

## Requirements

- Ubuntu Linux
- Python 3

No external Python packages are required.

## How To Run On Ubuntu

1. Open the terminal.

2. Clone the project:

```bash
git clone https://github.com/YOUR-USERNAME/network-health-monitor.git
cd network-health-monitor
```

3. Run the program:

```bash
python3 main.py
```

## Example Output

```text
Network Health Monitor
======================
Hostname: ubuntu-laptop
Local IP: 192.168.1.20

Internet Connectivity:
google.com: Online
cloudflare.com: Online

Ping Test:
google.com: 24 ms average
cloudflare.com: 18 ms average

Common Port Scan:
Port 22: Closed
Port 80: Closed
Port 443: Closed
```

## Future Improvements

- Add a Flask web dashboard
- Add charts for ping history
- Send an email alert when the internet is down
- Scan devices on the local network
- Add Docker support

## Author

Created by a beginner developer learning Python, Ubuntu, and networking.
