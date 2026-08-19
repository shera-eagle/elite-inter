# Task 1: File Integrity Checker

A Python tool to monitor changes in files by calculating and comparing SHA-256 hash values.

## Features
- Calculate SHA-256 hashes for all files in a directory
- Store baseline hashes in JSON format
- Detect modified, added, and deleted files
- Command-line interface with argparse

## Requirements
- Python 3.9+
- Standard library only (hashlib, json, os, argparse)

## Usage

### Create Initial Baseline
```bash
python integrity_checker.py /path/to/directory --init
```

### Check Integrity Against Baseline
```bash
python integrity_checker.py /path/to/directory --check
```

### Custom Baseline File
```bash
python integrity_checker.py /path/to/directory --init --baseline my_baseline.json
python integrity_checker.py /path/to/directory --check --baseline my_baseline.json
```

## Example Output

### Creating Baseline
```
Creating baseline for: C:\Users\HP\test_folder
Baseline saved to baseline_hashes.json
Baseline created with 5 files
```

### Checking Integrity
```
Checking integrity of: C:\Users\HP\test_folder

=== File Integrity Report ===

Modified files (1):
  [MODIFIED] document.txt

Added files (1):
  [ADDED] new_file.py

Deleted files (1):
  [DELETED] old_file.log
```

## How It Works
1. **Baseline Creation**: Scans directory recursively, computes SHA-256 for each file, stores in JSON
2. **Integrity Check**: Re-scans directory, compares current hashes with baseline
3. **Reports**: Shows modified, added, and deleted files

## Security Notes
- SHA-256 is cryptographically secure for integrity checking
- Baseline file should be stored securely (read-only, separate storage)
- Tool detects changes but doesn't prevent them