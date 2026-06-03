#!/usr/bin/env python3
"""
Spartans_300 Data Generator
============================
88 named files × 10 values × 100 iterations = 88,000 lines
Each named file is a char* style security value store.
"""
import os
import sys
import json
import hashlib
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import DATA_DIR, ITERATIONS, VALUES_PER_FILE, TOTAL_FILES, EXPECTED_LINES
from core.security_values import SECURITY_FILES


def generate_line(file_name: str, value: str, iteration: int, value_idx: int) -> str:
    """Generate a single structured output line."""
    ts = datetime.now(timezone.utc).isoformat()
    line_hash = hashlib.sha256(f"{file_name}:{value_idx}:{iteration}".encode()).hexdigest()[:16]
    return (
        f"[{ts}] "
        f"FILE={file_name} "
        f"IDX={value_idx:02d} "
        f"ITER={iteration:03d} "
        f"HASH={line_hash} "
        f"VALUE=\"{value}\""
    )


def generate_all_data():
    """Generate 88,000 lines across 88 named files × 100 iterations."""
    os.makedirs(DATA_DIR, exist_ok=True)

    total_lines = 0
    file_count = 0
    manifest = {}

    file_names = sorted(SECURITY_FILES.keys())
    assert len(file_names) == TOTAL_FILES, f"Expected {TOTAL_FILES} files, got {len(file_names)}"

    for file_name in file_names:
        values = SECURITY_FILES[file_name]
        assert len(values) == VALUES_PER_FILE, f"{file_name}: expected {VALUES_PER_FILE} values"

        file_path = os.path.join(DATA_DIR, f"{file_name}.dat")
        lines_in_file = 0

        with open(file_path, "w") as f:
            # Header
            f.write(f"# char *{file_name}[{VALUES_PER_FILE}] × {ITERATIONS} iterations\n")
            f.write(f"# Generated: {datetime.now(timezone.utc).isoformat()}\n")
            f.write(f"# Lines: {VALUES_PER_FILE * ITERATIONS}\n")
            f.write("#" + "=" * 79 + "\n")

            for iteration in range(ITERATIONS):
                for idx, value in enumerate(values):
                    line = generate_line(file_name, value, iteration, idx)
                    f.write(line + "\n")
                    lines_in_file += 1
                    total_lines += 1

        file_count += 1
        manifest[file_name] = {
            "path": file_path,
            "values": VALUES_PER_FILE,
            "iterations": ITERATIONS,
            "lines": lines_in_file,
        }

        # Progress
        if file_count % 10 == 0 or file_count == TOTAL_FILES:
            print(f"  Generated {file_count}/{TOTAL_FILES} files, {total_lines:,} lines so far")

    # Write manifest
    manifest_path = os.path.join(DATA_DIR, "manifest.json")
    with open(manifest_path, "w") as f:
        json.dump({
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "total_files": file_count,
            "total_lines": total_lines,
            "expected_lines": EXPECTED_LINES,
            "files": manifest,
        }, f, indent=2)

    return file_count, total_lines


if __name__ == "__main__":
    print("=" * 60)
    print("SPARTANS_300 DATA GENERATOR")
    print(f"  {TOTAL_FILES} files × {VALUES_PER_FILE} values × {ITERATIONS} iterations")
    print(f"  Expected: {EXPECTED_LINES:,} lines")
    print("=" * 60)

    fc, tl = generate_all_data()

    print("=" * 60)
    print(f"COMPLETE: {fc} files, {tl:,} lines generated")
    assert tl == EXPECTED_LINES, f"Line count mismatch: {tl} != {EXPECTED_LINES}"
    print(f"VERIFIED: {tl:,} == {EXPECTED_LINES:,} (PASS)")
    print("=" * 60)
