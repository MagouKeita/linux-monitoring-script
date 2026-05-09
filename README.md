# Linux Monitoring Script

A simple Python script to monitor a Linux server.

## Features

- CPU usage monitoring
- RAM usage monitoring
- Disk usage monitoring
- Log file generation
- Can be automated with cron

## Technologies used

- Python
- Linux
- psutil
- cron

## How to use

Create a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
pip install psutil


## Usage

Run manually:

```bash
python monitoring.py
```

Run automatically with cron:

```bash
* * * * * cd /home/user/scripts && /path/to/python monitoring.py
```

## Example Output

```text
==== SERVER STATUS ====
TIME : 2025-08-05 20:10:00
CPU  : 12%
RAM  : 48%
DISK : 61%
```


# What I learned
How to use Python for system monitoring
How to work with Linux commands
How to use a Python virtual environment
How to generate log files
How to automate tasks with cron
