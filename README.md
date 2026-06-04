# Linux Log Monitoring System

This project is a Python-based Linux Log Monitoring System designed to analyze system log files and generate useful summary reports.

The system reads log files, identifies different log levels such as INFO, WARNING, ERROR, and CRITICAL, detects failed and successful login attempts, extracts important error messages, and creates a clean summary report.

It is useful for basic system administration, log analysis, security monitoring, and Linux automation practice.

## Features

- Read Linux system log files
- Count INFO, WARNING, ERROR, and CRITICAL logs
- Detect failed login attempts
- Track successful login attempts
- Extract IP addresses from failed logins
- Generate summary report files
- Automatically create required folders
- Can be scheduled using cron job

## Technologies Used

- Python
- Linux
- File Handling
- OS Module
- Datetime Module
- Collections Module
- Cron Job
