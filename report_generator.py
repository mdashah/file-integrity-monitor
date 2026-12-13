from pathlib import Path
from datetime import datetime

REPORT_DIR = Path("reports")

REPORT_DIR.mkdir(
    exist_ok=True
)

LOG_FILE = Path(
    "filewatch.log"
)

timestamp = datetime.now().strftime(
    "%Y-%m-%d_%H-%M-%S"
)

report_file = (
    REPORT_DIR
    / f"integrity_report_{timestamp}.txt"
)

if not LOG_FILE.exists():

    print(
        "[ERROR] filewatch.log not found."
    )

    raise SystemExit()

with open(
    LOG_FILE,
    "r"
) as file:

    log_data = file.read()

with open(
    report_file,
    "w"
) as report:

    report.write(
        "FILEWATCH INTEGRITY REPORT\n"
    )

    report.write(
        "=" * 50 + "\n\n"
    )

    report.write(
        f"Generated: {datetime.now()}\n\n"
    )

    report.write(
        "SECURITY EVENTS\n"
    )

    report.write(
        "-" * 50 + "\n\n"
    )

    report.write(
        log_data
    )

print(
    f"[+] Integrity report generated successfully."
)

print(
    f"[+] Saved to: {report_file}"
)