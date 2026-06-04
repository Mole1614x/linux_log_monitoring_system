import os
from datetime import datetime
from collections import Counter

LOG_FILE = "logs/system.log"
REPORT_FILE = "reports/summary_report.txt"


def read_log_file(file_path):
    """
    Reads the log file and returns all lines.
    """

    if not os.path.exists(file_path):
        print(f"Error: Log file not found at {file_path}")
        return []

    with open(file_path, "r") as file:
        lines = file.readlines()

    return lines


def analyze_logs(log_lines):
    """
    Analyzes log lines and returns summary details.
    """

    total_logs = len(log_lines)

    info_count = 0
    warning_count = 0
    error_count = 0
    critical_count = 0

    failed_login_count = 0
    successful_login_count = 0

    failed_login_ips = []
    error_messages = []

    for line in log_lines:
        line = line.strip()

        if "INFO" in line:
            info_count += 1

        if "WARNING" in line:
            warning_count += 1

        if "ERROR" in line:
            error_count += 1
            error_messages.append(line)

        if "CRITICAL" in line:
            critical_count += 1

        if "failed login attempt" in line.lower():
            failed_login_count += 1

            words = line.split()
            if "from" in words:
                ip_index = words.index("from") + 1
                if ip_index < len(words):
                    failed_login_ips.append(words[ip_index])

        if "logged in successfully" in line.lower():
            successful_login_count += 1

    ip_counter = Counter(failed_login_ips)

    summary = {
        "total_logs": total_logs,
        "info_count": info_count,
        "warning_count": warning_count,
        "error_count": error_count,
        "critical_count": critical_count,
        "failed_login_count": failed_login_count,
        "successful_login_count": successful_login_count,
        "failed_login_ips": ip_counter,
        "error_messages": error_messages
    }

    return summary


def generate_report(summary):
    """
    Generates a text report based on log analysis.
    """

    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    report = []

    report.append("========================================")
    report.append("       Linux Log Monitoring Report      ")
    report.append("========================================")
    report.append(f"Report Generated At: {current_time}")
    report.append("")
    report.append("Log Summary")
    report.append("----------------------------------------")
    report.append(f"Total Log Entries       : {summary['total_logs']}")
    report.append(f"INFO Logs               : {summary['info_count']}")
    report.append(f"WARNING Logs            : {summary['warning_count']}")
    report.append(f"ERROR Logs              : {summary['error_count']}")
    report.append(f"CRITICAL Logs           : {summary['critical_count']}")
    report.append("")

    report.append("Login Activity")
    report.append("----------------------------------------")
    report.append(f"Successful Logins       : {summary['successful_login_count']}")
    report.append(f"Failed Login Attempts   : {summary['failed_login_count']}")
    report.append("")

    report.append("Suspicious IP Analysis")
    report.append("----------------------------------------")

    if summary["failed_login_ips"]:
        for ip, count in summary["failed_login_ips"].items():
            report.append(f"{ip} attempted failed login {count} time(s)")
    else:
        report.append("No suspicious IP found")

    report.append("")

    report.append("Error Logs")
    report.append("----------------------------------------")

    if summary["error_messages"]:
        for error in summary["error_messages"]:
            report.append(error)
    else:
        report.append("No error logs found")

    report.append("")

    report.append("Final Status")
    report.append("----------------------------------------")

    if summary["critical_count"] > 0:
        report.append("System Status: Critical issue found. Immediate attention required.")
    elif summary["error_count"] > 0:
        report.append("System Status: Errors found. Check application/system logs.")
    elif summary["warning_count"] > 0:
        report.append("System Status: Warnings found. Monitor system health.")
    else:
        report.append("System Status: Healthy")

    return "\n".join(report)


def save_report(report, file_path):
    """
    Saves the generated report into a text file.
    """

    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    with open(file_path, "w") as file:
        file.write(report)

    print(f"Report generated successfully: {file_path}")


def main():
    log_lines = read_log_file(LOG_FILE)

    if not log_lines:
        print("No logs available for analysis")
        return

    summary = analyze_logs(log_lines)

    report = generate_report(summary)

    print(report)

    save_report(report, REPORT_FILE)


if __name__ == "__main__":
    main()
