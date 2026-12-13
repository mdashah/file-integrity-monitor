# 🔐 FileWatch - File Integrity Monitor

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![License](https://img.shields.io/badge/Status-Learning_Project-green)

A Python-based File Integrity Monitoring (FIM) tool developed as part of the SkillMe Cybersecurity Internship.

The project demonstrates how cryptographic hashing can be used to verify file integrity and identify unauthorized modifications.

---

## Project Progress

### Week 1 ✅
- SHA-256 File Hashing
- Colored Terminal Output
- Activity Logging
- Error Handling

### Week 2 ✅
- Baseline Creation
- File Change Detection
- Added / Modified / Deleted Tracking
- JSON-Based State Storage
- Automated Testing (6 Tests Passed)

### Week 3 ✅
- Continuous Monitoring
- Watch Mode
- Real-Time Change Detection
- Alert Generation
- Ignore Rules
- Enhanced Logging

### Task 4 ✅
- Security Dashboard
- Integrity Report Generation
- Security Analytics
- Log Visualization
- Enhanced Test Coverage (12 Tests Passed)

---

## Features

### File Integrity Monitoring

- SHA-256 file hashing
- Baseline creation and storage
- File integrity verification
- Added file detection
- Modified file detection
- Deleted file detection

### Real-Time Monitoring

- Continuous monitoring mode
- Watch mode
- Real-time alert generation
- Recursive folder scanning
- Configurable scan intervals
- Ignore rules through configuration

### Dashboard & Reporting

- Interactive security dashboard
- Integrity report generation
- Log visualization
- Security event summary
- Monitoring statistics

### Monitoring & Logging

- Activity logging
- Alert logging
- Colored terminal output
- Error handling
- JSON-based baseline storage

### Quality Assurance

- Automated testing with Pytest
- 12 passing test cases

### Security Concepts Demonstrated

- Cryptographic hashing
- File Integrity Monitoring (FIM)
- Change detection
- Baseline comparison
- Continuous monitoring
- Security event logging
- Security analytics

---

## Screenshots

### Week 1 - Initial SHA-256 Scan

![Initial Scan](screenshots/before_change.png)

The tool calculates SHA-256 hashes for all files in the monitored folder.

---

### Week 1 - Hash Change Demonstration

![After Change](screenshots/after_change.png)

A one-character modification produces a completely different SHA-256 hash, demonstrating the Avalanche Effect.

---

### Week 2 - Baseline Creation

![Baseline Created](screenshots/baseline_created.png)

A baseline snapshot of file hashes is generated and stored in `baseline.json`.

---

### Week 2 - Change Detection

![Changes Detected](screenshots/changes_detected.png)

The tool compares the current folder state against the baseline and detects added, modified, and deleted files.

---

### Week 2 - Automated Testing

![Automated Tests](screenshots/pytest_tests_passed.png)

Pytest validates hashing, snapshot creation, file addition, modification, deletion, and no-change scenarios with all tests passing successfully.

---

#### Week 3 - Watch Mode

![Watch Mode](screenshots/watch_mode_started.png)

FileWatch continuously monitors the configured directory for integrity changes.

---

#### Week 3 - Real-Time Alerts

![Alert Detected](screenshots/alert_detected.png)

The monitoring engine generates alerts whenever files are added, modified, or deleted.

---

#### Week 3 - Monitoring Logs

![Monitoring Log](screenshots/monitoring_log.png)

All monitoring events and alerts are recorded in filewatch.log for auditing and review purposes.

---

### Week 4 - Dashboard Overview

![Dashboard Overview](screenshots/dashboard_overview.png)

The dashboard provides monitoring statistics and security event summaries.

### Week 4 - Dashboard Logs

![Dashboard Logs](screenshots/dashboard_logs.png)

Recent monitoring events are displayed in a visual format for quick analysis.

### Week 4 - Report Generation

![Report Generated](screenshots/report_generated.png)

FileWatch generates integrity reports using collected monitoring logs.

### Week 4 - Integrity Report

![Integrity Report](screenshots/integrity_report.png)

Generated reports provide a permanent record of monitoring events and security alerts.

---

## Project Structure

```text
file-integrity-monitor/
│
├── screenshots/
│
├── reports/
│
├── test_folder/
│
├── baseline.json
├── config.json
├── filewatch.log
├── filewatch.py
├── test_filewatch.py
│
├── dashboard.py
├── report_generator.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

### Installation

```bash
git clone https://github.com/mdashah/file-integrity-monitor.git
cd file-integrity-monitor
pip install -r requirements.txt
```

---

## Requirements

- Python 3.8+
- colorama
- pytest
- streamlit
- pandas

Install all dependencies:

```bash
pip install -r requirements.txt
```

---

## How It Works

The program calculates a SHA-256 hash value for each file contained within the test folder.

If even a single character changes inside a file, the resulting hash changes completely.

This property is known as the Avalanche Effect and is one of the reasons cryptographic hashes are widely used in cybersecurity.

---

## Example Usage

### Create a Baseline

```bash
python filewatch.py baseline
```

### Check File Integrity

```bash
python filewatch.py check
```

### Start Continuous Monitoring

```bash
python filewatch.py watch
```

### Launch Dashboard

```bash
streamlit run dashboard.py
```

### Generate Report

```bash
python report_generator.py
```

---

## Logging

All file hashing activities, baseline operations, monitoring events, alerts, and integrity checks are recorded in:

```text
filewatch.log
```

Example Log Entries:

```text
2026-12-05 10:30:45 | INFO | Baseline saved
2026-12-05 10:31:12 | INFO | Monitoring started
2026-12-05 10:31:25 | WARNING | Modified: file1.txt
2026-12-05 10:31:40 | WARNING | Added: file5.txt
2026-12-05 10:31:48 | WARNING | Deleted: new-file.txt
2026-12-05 10:32:10 | INFO | Monitoring stopped
```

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
- File Integrity Monitoring (FIM) concepts
- Building and managing hash baselines
- Detecting added, modified, and deleted files
- Working with JSON for data storage
- Writing automated tests using Pytest
- Continuous monitoring techniques
- Security alert generation
- Configuration management using JSON
- Real-time file integrity monitoring
- Dashboard development with Streamlit
- Security reporting and analytics

---

## Future Improvements

- Email notifications
- Database-backed event storage
- Multi-folder monitoring
- Cloud-based monitoring
- User authentication
- PDF report export
- Threat severity classification

These enhancements may be implemented in future versions of FileWatch.

---


## Author

Mohammad Amanat Shah

SkillMe Cybersecurity Internship
