#!/usr/bin/env python3
"""
Script to merge all JSONL files from dataset/jsonl directory into a single file
with shuffled elements.
"""

import random
from pathlib import Path

def merge_and_shuffle_jsonl():
    """Merge all JSONL files and shuffle the elements."""

    # Path to the JSONL directory
    jsonl_dir = Path("dataset/jsonl")
    output_file = "next-js-dataset.jsonl"

    # Check if directory exists
    if not jsonl_dir.exists():
        print(f"Error: Directory {jsonl_dir} does not exist!")
        return

    # Collect all JSONL files
    jsonl_files = list(jsonl_dir.glob("*.jsonl"))

    if not jsonl_files:
        print(f"No JSONL files found in {jsonl_dir}")
        return

    print(f"Found {len(jsonl_files)} JSONL files:")
    for file in jsonl_files:
        print(f"  - {file.name}")

    # Read all lines from all files
    all_lines = []
    total_lines = 0

    for file_path in jsonl_files:
        print(f"Reading {file_path.name}...")
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                file_lines = f.readlines()
                # Filter out empty lines
                file_lines = [line.strip() for line in file_lines if line.strip()]
                all_lines.extend(file_lines)
                total_lines += len(file_lines)
                print(f"  Added {len(file_lines)} lines from {file_path.name}")
        except Exception as e:
            print(f"Error reading {file_path}: {e}")

    print(f"\nTotal lines collected: {total_lines}")

    # Shuffle all lines
    print("Shuffling lines...")
    random.shuffle(all_lines)

    # Write to output file
    print(f"Writing to {output_file}...")
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            for line in all_lines:
                f.write(line + '\n')

        print(f"Successfully created {output_file} with {len(all_lines)} lines")

        # Verify the output file
        with open(output_file, 'r', encoding='utf-8') as f:
            output_lines = f.readlines()
            print(f"Verification: {output_file} contains {len(output_lines)} lines")

    except Exception as e:
        print(f"Error writing to {output_file}: {e}")

if __name__ == "__main__":
    merge_and_shuffle_jsonl()
