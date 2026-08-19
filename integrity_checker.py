#!/usr/bin/env python3
"""
File Integrity Checker - Task 1
Monitors changes in files by calculating and comparing SHA-256 hash values.
"""

import hashlib
import json
import os
import argparse
from pathlib import Path
from typing import Dict, List, Tuple


class FileIntegrityChecker:
    def __init__(self, baseline_file: str = "baseline_hashes.json"):
        self.baseline_file = baseline_file
        self.baseline_hashes: Dict[str, str] = {}

    def calculate_hash(self, file_path: str) -> str:
        """Calculate SHA-256 hash of a file."""
        sha256 = hashlib.sha256()
        try:
            with open(file_path, "rb") as f:
                for chunk in iter(lambda: f.read(4096), b""):
                    sha256.update(chunk)
            return sha256.hexdigest()
        except (IOError, OSError) as e:
            return f"ERROR: {e}"

    def scan_directory(self, directory: str) -> Dict[str, str]:
        """Scan directory and return hash for each file."""
        hashes = {}
        for root, _, files in os.walk(directory):
            for file in files:
                file_path = os.path.join(root, file)
                rel_path = os.path.relpath(file_path, directory)
                hashes[rel_path] = self.calculate_hash(file_path)
        return hashes

    def save_baseline(self, hashes: Dict[str, str]) -> None:
        """Save baseline hashes to JSON file."""
        with open(self.baseline_file, "w") as f:
            json.dump(hashes, f, indent=2)
        print(f"Baseline saved to {self.baseline_file}")

    def load_baseline(self) -> Dict[str, str]:
        """Load baseline hashes from JSON file."""
        if os.path.exists(self.baseline_file):
            with open(self.baseline_file, "r") as f:
                self.baseline_hashes = json.load(f)
        return self.baseline_hashes

    def compare_hashes(self, current_hashes: Dict[str, str]) -> Tuple[List[str], List[str], List[str]]:
        """Compare current hashes with baseline.
        Returns: (modified_files, added_files, deleted_files)"""
        modified = []
        added = []
        deleted = []

        baseline = self.baseline_hashes
        current = current_hashes

        for file_path, hash_val in current.items():
            if file_path in baseline:
                if baseline[file_path] != hash_val:
                    modified.append(file_path)
            else:
                added.append(file_path)

        for file_path in baseline:
            if file_path not in current:
                deleted.append(file_path)

        return modified, added, deleted

    def report_changes(self, modified: List[str], added: List[str], deleted: List[str]) -> None:
        """Print report of changes."""
        print("\n=== File Integrity Report ===")
        if not modified and not added and not deleted:
            print("No changes detected. All files match baseline.")
            return

        if modified:
            print(f"\nModified files ({len(modified)}):")
            for f in modified:
                print(f"  [MODIFIED] {f}")

        if added:
            print(f"\nAdded files ({len(added)}):")
            for f in added:
                print(f"  [ADDED] {f}")

        if deleted:
            print(f"\nDeleted files ({len(deleted)}):")
            for f in deleted:
                print(f"  [DELETED] {f}")


def main():
    parser = argparse.ArgumentParser(description="File Integrity Checker")
    parser.add_argument("directory", nargs="?", default=".", help="Directory to scan")
    parser.add_argument("--baseline", "-b", default="baseline_hashes.json", help="Baseline JSON file")
    parser.add_argument("--init", "-i", action="store_true", help="Create initial baseline")
    parser.add_argument("--check", "-c", action="store_true", help="Check against baseline")

    args = parser.parse_args()

    checker = FileIntegrityChecker(args.baseline)
    directory = os.path.abspath(args.directory)

    if not os.path.exists(directory):
        print(f"Error: Directory '{directory}' does not exist")
        return

    if args.init:
        print(f"Creating baseline for: {directory}")
        hashes = checker.scan_directory(directory)
        checker.save_baseline(hashes)
        print(f"Baseline created with {len(hashes)} files")

    elif args.check:
        print(f"Checking integrity of: {directory}")
        checker.load_baseline()
        if not checker.baseline_hashes:
            print("No baseline found. Run with --init first.")
            return

        current_hashes = checker.scan_directory(directory)
        modified, added, deleted = checker.compare_hashes(current_hashes)
        checker.report_changes(modified, added, deleted)

    else:
        parser.print_help()


if __name__ == "__main__":
    main()