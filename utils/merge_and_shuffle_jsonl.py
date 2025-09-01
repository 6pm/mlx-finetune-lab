#!/usr/bin/env python3
"""
Script to merge all JSONL files from a directory into a single file
with shuffled elements.
"""

import random
import argparse
import sys
from pathlib import Path

def merge_and_shuffle_jsonl(input_dir, output_file):
    """Merge all JSONL files and shuffle the elements."""

    # Convert to Path objects
    jsonl_dir = Path(input_dir)
    output_path = Path(output_file)

    # Check if directory exists
    if not jsonl_dir.exists():
        print(f"Error: Directory {jsonl_dir} does not exist!")
        return False

    # Collect all JSONL files
    jsonl_files = list(jsonl_dir.glob("*.jsonl"))

    if not jsonl_files:
        print(f"No JSONL files found in {jsonl_dir}")
        return False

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

    # Create output directory if it doesn't exist
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Write to output file
    print(f"Writing to {output_file}...")
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            for line in all_lines:
                f.write(line + '\n')

        print(f"Successfully created {output_file} with {len(all_lines)} lines")

        # Verify the output file
        with open(output_path, 'r', encoding='utf-8') as f:
            output_lines = f.readlines()
            print(f"Verification: {output_file} contains {len(output_lines)} lines")

        return True

    except Exception as e:
        print(f"Error writing to {output_file}: {e}")
        return False

def main():
    """Main function to handle command line arguments and run the merge operation."""
    parser = argparse.ArgumentParser(
        description="Merge all JSONL files from a directory into a single shuffled file",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python merge_jsonl.py dataset/jsonl merged_dataset.jsonl
  python merge_jsonl.py temp/ output/combined.jsonl
  python merge_jsonl.py --help
        """
    )
    
    parser.add_argument(
        'input_dir',
        help='Input directory containing JSONL files to merge'
    )
    
    parser.add_argument(
        'output_file',
        help='Output file path for the merged JSONL file'
    )
    
    args = parser.parse_args()
    input_dir = args.input_dir
    output_file = args.output_file

    # Check if input directory exists
    if not Path(input_dir).exists():
        print(f"Error: Input directory {input_dir} does not exist!")
        sys.exit(1)
    
    # Check if input directory is actually a directory
    if not Path(input_dir).is_dir():
        print(f"Error: {input_dir} is not a directory!")
        sys.exit(1)
    
    # Run merge operation
    success = merge_and_shuffle_jsonl(input_dir, output_file)
    
    if not success:
        sys.exit(1)

if __name__ == "__main__":
    main()
