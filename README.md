# FileWatch - File Integrity Monitor

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![License](https://img.shields.io/badge/Status-Learning_Project-green)

A Python-based File Integrity Monitoring (FIM) tool developed as part of the SkillMe Cybersecurity Internship.

The project demonstrates how cryptographic hashing can be used to verify file integrity and identify unauthorized modifications.

---

## Features

- SHA-256 file hashing
- Automatic scanning of all files in a folder
- Colored terminal output
- Error handling for missing or inaccessible files
- Activity logging
- Demonstrates the Avalanche Effect in cryptographic hashing

---

## Screenshots

### Initial Scan

![Initial Scan](screenshots/before_change.png)

The tool calculates SHA-256 hashes for all files in the test folder.

### After One-Character Change

![After Change](screenshots/after_change.png)

After modifying a single character in file1.txt, a completely different SHA-256 hash is generated.

---

## Project Structure

```text
filewatch/
│
├── screenshots/
│   ├── before_change.png
│   └── after_change.png
│
├── test_folder/
│   ├── file1.txt
│   ├── file2.txt
│   ├── file3.txt
│   ├── file4.txt
│   └── file5.txt
│
├── .gitignore
├── requirements.txt
├── filewatch.log
├── filewatch.py
└── README.md

```

---

### Installation

```bash
git clone https://github/mdashah/file-integrity-monitor.git
cd filewatch
pip install -r requirements.txt
```

---

## Requirements

- Python 3.8+
- colorama

Install dependencies:

pip install -r requirements.txt

---

## How It Works

The program calculates a SHA-256 hash value for each file contained within the test folder.

If even a single character changes inside a file, the resulting hash changes completely.

This property is known as the Avalanche Effect and is one of the reasons cryptographic hashes are widely used in cybersecurity.

---

## Example Usage

Run:

python filewatch.py

Example Output:

[FILE] file1.txt

[SHA256] 4fda6f98f8c66d...

---

## Logging

All file hashing activities and errors are recorded inside:

filewatch.log

Example Log Entry:

2026-12-05 10:30:45 | INFO | Hashed file: test_folder/file1.txt

---

## Legal and Ethical Notice

This project is intended solely for educational and defensive cybersecurity purposes.

Monitoring, scanning, testing, or accessing systems that you do not own or do not have explicit written permission to use may violate laws, regulations, and organizational policies.

This tool was developed and tested only within a personal test environment. Always obtain proper authorization before monitoring any files, systems, or networks.

---

## Learning Outcomes

Through this project I learned:

- Cryptographic hashing fundamentals
- SHA-256 implementation in Python
- Reading files in binary mode
- Error handling techniques
- Logging security-related events
- File integrity monitoring concepts

---

## Future Improvements

- Baseline creation and comparison
- Real-time file monitoring
- Alert generation
- Dashboard visualization
- Integrity reports

These enhancements will be implemented in future phases of the FileWatch project.

---

## Author

Mohammad Amanat Shah

SkillMe Cybersecurity Internship