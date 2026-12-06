import hashlib
import logging
from pathlib import Path
from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)

# Logging configuration
logging.basicConfig(
    filename="filewatch.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

CHUNK_SIZE = 4096


def hash_file(path):
    sha256 = hashlib.sha256()

    try:
        with open(path, "rb") as f:
            while chunk := f.read(CHUNK_SIZE):
                sha256.update(chunk)

        file_hash = sha256.hexdigest()

        logging.info(f"Hashed file: {path}")

        return file_hash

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


def scan_folder(folder):
    print(Fore.CYAN + "=" * 70)
    print(Fore.CYAN + " FILEWATCH - SHA256 FILE INTEGRITY MONITOR ")
    print(Fore.CYAN + "=" * 70)

    for file in sorted(folder.iterdir()):
        if file.is_file():

            file_hash = hash_file(file)

            if file_hash:
                print(
                    Fore.GREEN + f"\n[FILE] {file.name}" +
                    Style.RESET_ALL
                )

                print(
                    Fore.YELLOW + "[SHA256] " +
                    Fore.WHITE + file_hash
                )


def main():
    folder = Path("test_folder")

    if not folder.exists():
        print(Fore.RED + "[ERROR] test_folder does not exist")
        return

    scan_folder(folder)

    print(
        Fore.CYAN +
        "\nScan complete. Log saved to filewatch.log"
    )


if __name__ == "__main__":
    main()
