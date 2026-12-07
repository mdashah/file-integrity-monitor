import hashlib
import json
import logging
import sys
from pathlib import Path

from colorama import Fore, Style, init

# Initialize Colorama
init(autoreset=True)

# Configuration
BASELINE_FILE = "baseline.json"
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
        with open(path, "rb") as f:
            while chunk := f.read(CHUNK_SIZE):
                sha256.update(chunk)

        return sha256.hexdigest()

    except FileNotFoundError:
        logging.error(f"File not found: {path}")
        print(Fore.RED + f"[ERROR] File not found: {path}")

    except PermissionError:
        logging.error(f"Permission denied: {path}")
        print(Fore.RED + f"[ERROR] Permission denied: {path}")

    except Exception as e:
        logging.error(str(e))
        print(Fore.RED + f"[ERROR] {e}")

    return None


def build_snapshot(folder):
    """
    Create snapshot of all files and hashes.
    """

    snapshot = {}

    for file in folder.rglob("*"):

        if file.is_file():

            relative_path = str(
                file.relative_to(folder)
            )

            file_hash = hash_file(file)

            if file_hash:
                snapshot[relative_path] = file_hash

    return snapshot


def save_baseline(snapshot):
    """
    Save snapshot to baseline.json
    """

    with open(BASELINE_FILE, "w") as f:
        json.dump(snapshot, f, indent=4)

    logging.info("Baseline saved")


def load_baseline():
    """
    Load baseline.json
    """

    try:

        with open(BASELINE_FILE, "r") as f:
            return json.load(f)

    except FileNotFoundError:

        print(
            Fore.RED +
            "[ERROR] baseline.json not found. Create a baseline first."
        )

        return None


def compare_snapshots(old, new):
    """
    Compare baseline and current snapshot.
    """

    old_files = set(old.keys())
    new_files = set(new.keys())

    added = sorted(new_files - old_files)
    deleted = sorted(old_files - new_files)

    modified = []

    for file in old_files & new_files:

        if old[file] != new[file]:
            modified.append(file)

    modified.sort()

    return added, modified, deleted


def create_baseline():
    """
    Create baseline.json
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
        f"[+] Baseline created successfully."
    )

    print(
        Fore.CYAN +
        f"[+] Saved to {BASELINE_FILE}"
    )


def display_section(title, items, color):
    """
    Pretty output helper.
    """

    print("\n" + color + title)

    if not items:
        print("  None")
        return

    for item in items:
        print(f"  - {item}")


def check_integrity():
    """
    Compare current state to baseline.
    """

    baseline = load_baseline()

    if baseline is None:
        return

    folder = Path(TEST_FOLDER)

    current_snapshot = build_snapshot(folder)

    added, modified, deleted = compare_snapshots(
        baseline,
        current_snapshot
    )

    if not added and not modified and not deleted:

        print(
            Fore.GREEN +
            "\n[✓] No changes detected."
        )

        logging.info("No changes detected")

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


def show_help():
    """
    Help menu.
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


def main():

    if len(sys.argv) != 2:

        show_help()
        return

    command = sys.argv[1].lower()

    if command == "baseline":

        create_baseline()

    elif command == "check":

        check_integrity()

    else:

        show_help()


if __name__ == "__main__":
    main()