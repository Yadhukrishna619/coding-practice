
import re
from collections import Counter


def read_log_file(filename):
    """Read log entries from a file."""

    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.readlines()

    except FileNotFoundError:
        print("\nError: Log file not found!")
        return []


def analyze_logs(log_entries):
    """Analyze log entries and identify important events."""

    counts = Counter()
    failed_logins = Counter()
    ip_pattern = r"\b(?:\d{1,3}\.){3}\d{1,3}\b"

    for entry in log_entries:

        upper_entry = entry.upper()

        if "INFO" in upper_entry:
            counts["INFO"] += 1

        elif "WARNING" in upper_entry:
            counts["WARNING"] += 1

        elif "ERROR" in upper_entry:
            counts["ERROR"] += 1

        if "FAILED LOGIN" in upper_entry:
            match = re.search(ip_pattern, entry)

            if match:
                failed_logins[match.group()] += 1

    return counts, failed_logins


def display_report(counts, failed_logins):
    """Display the security analysis report."""

    print("\n" + "=" * 45)
    print("             LOG ANALYSIS REPORT")
    print("=" * 45)

    print("\nLOG SUMMARY")

    total_logs = sum(counts.values())
    total_failed = sum(failed_logins.values())

    print(f"Total Entries : {total_logs}")

    for level in ["INFO", "WARNING", "ERROR"]:
        print(f"{level:<14}: {counts[level]}")

    print(f"{'FAILED LOGINS':<14}: {total_failed}")

    print("\nFAILED LOGIN ATTEMPTS")

    if failed_logins:
        for ip, attempts in failed_logins.most_common():
            print(f"IP Address: {ip:<16} Attempts: {attempts}")
    else:
        print("No failed login attempts detected.")

    print("\nSUSPICIOUS ACTIVITY")

    suspicious_found = False

    for ip, attempts in failed_logins.items():
        if attempts >= 3:
            suspicious_found = True
            print(
                f"[ALERT] {ip} has {attempts} failed login attempts!"
            )

    if not suspicious_found:
        print("No repeated failed login activity detected.")

    print("\n" + "=" * 45)
    print("           ANALYSIS COMPLETED")
    print("=" * 45)


def main():
    print("=" * 45)
    print("             PYTHON LOG ANALYZER")
    print("=" * 45)

    filename = "sample.log"

    log_entries = read_log_file(filename)

    if not log_entries:
        print("No log entries available for analysis.")
        return

    counts, failed_logins = analyze_logs(log_entries)

    display_report(counts, failed_logins)


if __name__ == "__main__":
    main()
