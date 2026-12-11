import hashlib
import json
import logging
import sys
import time
from pathlib import Path

from colorama import Fore, init

# Initialize Colorama
init(autoreset=True)

# Configuration
BASELINE_FILE = "baseline.json"
CONFIG_FILE = "config.json"
TEST_FOLDER = "test_folder"
CHUNK_SIZE = 4096

# Logging
logging.basicConfig(
    filename="filewatch.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)


def hash_file(path):
    """
    Calculate SHA-256 hash of a file.
    """

    sha256 = hashlib.sha256()

    try:

        with open(path, "rb") as file:

            while chunk := file.read(CHUNK_SIZE):
                sha256.update(chunk)

        return sha256.hexdigest()

    except FileNotFoundError:

        logging.error(f"File not found: {path}")
        print(Fore.RED + f"[ERROR] File not found: {path}")

    except PermissionError:

        logging.error(f"Permission denied: {path}")
        print(Fore.RED + f"[ERROR] Permission denied: {path}")

    except Exception as error:

        logging.error(str(error))
        print(Fore.RED + f"[ERROR] {error}")

    return None


def load_config():
    """
    Load config.json.
    """

    try:

        with open(CONFIG_FILE, "r") as file:
            return json.load(file)

    except FileNotFoundError:

        return {
            "scan_interval": 10,
            "ignore_files": []
        }


def is_ignored(relative_path, ignored_files):
    """
    Check if file should be ignored.
    """

    return Path(relative_path).name in ignored_files


def build_snapshot(folder):
    """
    Build snapshot dictionary.
    """

    config = load_config()

    ignored_files = config.get(
        "ignore_files",
        []
    )

    snapshot = {}

    for file in folder.rglob("*"):

        if file.is_file():

            relative_path = str(
                file.relative_to(folder)
            )

            if is_ignored(
                relative_path,
                ignored_files
            ):
                continue

            file_hash = hash_file(file)

            if file_hash:
                snapshot[relative_path] = file_hash

    return snapshot


def save_baseline(snapshot):
    """
    Save baseline.
    """

    with open(BASELINE_FILE, "w") as file:

        json.dump(
            snapshot,
            file,
            indent=4
        )

    logging.info("Baseline saved")


def load_baseline():
    """
    Load baseline.json.
    """

    try:

        with open(BASELINE_FILE, "r") as file:

            return json.load(file)

    except FileNotFoundError:

        print(
            Fore.RED +
            "[ERROR] baseline.json not found. Create a baseline first."
        )

        return None


def compare_snapshots(old, new):
    """
    Compare snapshots.
    """

    old_files = set(old.keys())
    new_files = set(new.keys())

    added = sorted(new_files - old_files)
    deleted = sorted(old_files - new_files)

    modified = []

    for item in old_files & new_files:

        if old[item] != new[item]:
            modified.append(item)

    modified.sort()

    return added, modified, deleted


def display_section(title, items, color):
    """
    Display output sections.
    """

    print("\n" + color + title)

    if not items:

        print("  None")
        return

    for item in items:

        print(f"  - {item}")


def create_baseline():
    """
    Create baseline.json.
    """

    folder = Path(TEST_FOLDER)

    if not folder.exists():

        print(
            Fore.RED +
            f"[ERROR] Folder '{TEST_FOLDER}' not found."
        )

        return

    snapshot = build_snapshot(folder)

    save_baseline(snapshot)

    print(
        Fore.GREEN +
        "\n[+] Baseline created successfully."
    )

    print(
        Fore.CYAN +
        f"[+] Saved to {BASELINE_FILE}"
    )


def check_integrity():
    """
    Compare current snapshot with baseline.
    """

    baseline = load_baseline()

    if baseline is None:
        return

    current_snapshot = build_snapshot(
        Path(TEST_FOLDER)
    )

    added, modified, deleted = compare_snapshots(
        baseline,
        current_snapshot
    )

    if not added and not modified and not deleted:

        print(
            Fore.GREEN +
            "\n[✓] No changes detected."
        )

        logging.info(
            "No changes detected"
        )

        return

    display_section(
        "[ADDED FILES]",
        added,
        Fore.GREEN
    )

    display_section(
        "[MODIFIED FILES]",
        modified,
        Fore.YELLOW
    )

    display_section(
        "[DELETED FILES]",
        deleted,
        Fore.RED
    )

    logging.info(
        f"Added={len(added)} "
        f"Modified={len(modified)} "
        f"Deleted={len(deleted)}"
    )


def alert(message):
    """
    Generate alert.
    """

    print(
        Fore.MAGENTA +
        f"\n[ALERT] {message}"
    )

    logging.warning(message)


def watch():
    """
    Continuous monitoring mode.
    """

    config = load_config()

    interval = config.get(
        "scan_interval",
        10
    )

    print(
        Fore.CYAN +
        "\n[WATCH MODE STARTED]"
    )

    print(
        Fore.CYAN +
        f"\nMonitoring: {TEST_FOLDER}"
    )

    print(
        Fore.CYAN +
        f"Scan Interval: {interval} seconds"
    )

    print(
        Fore.YELLOW +
        "\nPress CTRL+C to stop."
    )

    previous_snapshot = build_snapshot(
        Path(TEST_FOLDER)
    )

    logging.info(
        "Monitoring started"
    )

    try:

        while True:

            time.sleep(interval)

            current_snapshot = build_snapshot(
                Path(TEST_FOLDER)
            )

            added, modified, deleted = compare_snapshots(
                previous_snapshot,
                current_snapshot
            )

            for item in added:
                alert(f"Added: {item}")

            for item in modified:
                alert(f"Modified: {item}")

            for item in deleted:
                alert(f"Deleted: {item}")

            previous_snapshot = current_snapshot

    except KeyboardInterrupt:

        print(
            Fore.RED +
            "\nMonitoring stopped."
        )

        logging.info(
            "Monitoring stopped"
        )


def show_help():
    """
    Display help.
    """

    print(
        Fore.CYAN +
        "\nFILEWATCH - FILE INTEGRITY MONITOR"
    )

    print("\nUsage:")

    print(
        "  python filewatch.py baseline"
    )

    print(
        "  python filewatch.py check"
    )

    print(
        "  python filewatch.py watch"
    )


def main():

    if len(sys.argv) != 2:

        show_help()
        return

    command = sys.argv[1].lower()

    if command == "baseline":

        create_baseline()

    elif command == "check":

        check_integrity()

    elif command == "watch":

        watch()

    else:

        show_help()


if __name__ == "__main__":
    main()