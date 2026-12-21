
import hashlib
import json
from pathlib import Path


# Project paths
PROJECT_DIR = Path(__file__).parent
MONITORED_DIR = PROJECT_DIR / "monitored_files"
BASELINE_FILE = PROJECT_DIR / "baseline.json"


def calculate_hash(file_path):
    """Calculate the SHA-256 hash of a file."""

    sha256 = hashlib.sha256()

    try:
        with open(file_path, "rb") as file:
            for chunk in iter(lambda: file.read(4096), b""):
                sha256.update(chunk)

        return sha256.hexdigest()

    except OSError as error:
        print(f"Error reading {file_path}: {error}")
        return None


def create_baseline():
    """Save the current file hashes as the trusted baseline."""

    baseline = {}

    for file_path in MONITORED_DIR.rglob("*"):
        if file_path.is_file():
            relative_path = str(file_path.relative_to(MONITORED_DIR))
            file_hash = calculate_hash(file_path)

            if file_hash is not None:
                baseline[relative_path] = file_hash

    with open(BASELINE_FILE, "w", encoding="utf-8") as file:
        json.dump(baseline, file, indent=4)

    print("\nBaseline created successfully!")
    print(f"Files recorded: {len(baseline)}")


def check_integrity():
    """Compare current files against the saved baseline."""

    if not BASELINE_FILE.exists():
        print("\nNo baseline found. Create a baseline first.")
        return

    with open(BASELINE_FILE, "r", encoding="utf-8") as file:
        baseline = json.load(file)

    current_files = {}

    for file_path in MONITORED_DIR.rglob("*"):
        if file_path.is_file():
            relative_path = str(file_path.relative_to(MONITORED_DIR))
            file_hash = calculate_hash(file_path)

            if file_hash is not None:
                current_files[relative_path] = file_hash

    baseline_names = set(baseline)
    current_names = set(current_files)

    added = current_names - baseline_names
    deleted = baseline_names - current_names

    modified = {
        name
        for name in baseline_names & current_names
        if baseline[name] != current_files[name]
    }

    print("\n" + "=" * 45)
    print("       FILE INTEGRITY REPORT")
    print("=" * 45)

    if not added and not deleted and not modified:
        print("\nNo changes detected. Files are unchanged.")
    else:
        for name in sorted(added):
            print(f"[ADDED]    {name}")

        for name in sorted(modified):
            print(f"[MODIFIED] {name}")

        for name in sorted(deleted):
            print(f"[DELETED]  {name}")

    print("\nSummary:")
    print(f"Added files:    {len(added)}")
    print(f"Modified files: {len(modified)}")
    print(f"Deleted files:  {len(deleted)}")
    print("=" * 45)


def main():
    """Display the program menu."""

    MONITORED_DIR.mkdir(parents=True, exist_ok=True)

    while True:
        print("\n" + "=" * 45)
        print("       PYTHON FILE INTEGRITY MONITOR")
        print("=" * 45)
        print("1. Create baseline")
        print("2. Check file integrity")
        print("3. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            create_baseline()

        elif choice == "2":
            check_integrity()

        elif choice == "3":
            print("\nExiting File Integrity Monitor.")
            break

        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()
