#!/usr/bin/env python3
"""Apply exact-label corrections from a CSV editorial ledger atomically."""

import argparse
import csv
import fcntl
import json
import os
import tempfile
from pathlib import Path

from translation_csv import FIELDS, csv_rows
from translation_review import check_tags

EDITORIAL_MARKER = "Gateway v3 editorial: "


def replacement(record):
    text = record.get("new_proposal", record.get("current"))
    if not isinstance(text, str) or not text:
        raise ValueError("Ledger entry has no usable replacement")
    return text


def load_ledger(path):
    records = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(records, dict):
        raise ValueError("Ledger must be an object keyed by file:label")
    result = {}
    for key, record in records.items():
        if not isinstance(record, dict):
            raise ValueError(f"Invalid ledger entry: {key}")
        file, label = record.get("file"), record.get("label")
        if not isinstance(file, str) or not isinstance(label, str) or key != f"{file}:{label}":
            raise ValueError(f"Ledger key does not match file/label: {key}")
        result[key] = record
    return result


def apply(csv_path, ledger_path, write):
    ledger = load_ledger(ledger_path)
    seen, changes = set(), []
    rows = []
    for row in csv_rows(csv_path):
        key = f'{row["file"]}:{row["label"]}'
        record = ledger.get(key)
        if record is None:
            rows.append(row)
            continue
        seen.add(key)
        expected_source = record.get("source")
        if expected_source is not None and expected_source != row["source"]:
            raise ValueError(f"Source changed for {key}")
        proposal = replacement(record)
        check_tags(row["source"], proposal)
        if row["proposal"] != proposal:
            changes.append(key)
            row["proposal"] = proposal
            row["status"] = "draft"
            reason = record.get("reason", "Editorial ledger correction")
            row["notes"] = EDITORIAL_MARKER + reason
        rows.append(row)
    missing = sorted(set(ledger) - seen)
    if missing:
        raise ValueError(f"Ledger labels not found in CSV: {missing[:5]}")
    if not write:
        return changes

    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8-sig", newline="",
                                     dir=csv_path.parent, delete=False) as handle:
        temporary = Path(handle.name)
        try:
            writer = csv.DictWriter(handle, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(rows)
            handle.flush()
            os.fsync(handle.fileno())
            handle.close()
            os.replace(temporary, csv_path)
        finally:
            temporary.unlink(missing_ok=True)
    return changes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", required=True, type=Path)
    parser.add_argument("--ledger", required=True, type=Path)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    csv_path, ledger_path = args.csv.resolve(), args.ledger.resolve()
    lock_path = csv_path.with_name(csv_path.name + ".lock")
    with lock_path.open("a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise ValueError("CSV is in use by another process") from None
        changes = apply(csv_path, ledger_path, args.apply)
    action = "Applied" if args.apply else "Would apply"
    print(f"{action} {len(changes)} editorial corrections.")
    for key in changes:
        print(key)


if __name__ == "__main__":
    main()
