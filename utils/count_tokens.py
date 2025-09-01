#!/usr/bin/env python3
"""
Script for counting token statistics in JSONL files.
Counts minimum, maximum, and average number of tokens in 'text' fields.
"""

import json
import tiktoken
from pathlib import Path
import statistics
import argparse
import sys

def count_tokens_in_text(text, encoding):
    """Counts the number of tokens in text."""
    return len(encoding.encode(text))

def analyze_tokens_in_jsonl(file_path):
    """Analyzes JSONL file and returns token statistics."""

    # Initialize encoding for GPT model (can be changed to another)
    encoding = tiktoken.get_encoding("cl100k_base")  # GPT-4, GPT-3.5-turbo

    token_counts = []
    total_lines = 0
    processed_lines = 0

    print(f"Analyzing file: {file_path}")
    print("=" * 50)

    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            for line_num, line in enumerate(file, 1):
                total_lines += 1

                try:
                    # Parse JSON string
                    data = json.loads(line.strip())

                    # Check for presence of 'text' field
                    if 'text' in data:
                        text = data['text']
                        token_count = count_tokens_in_text(text, encoding)
                        token_counts.append(token_count)
                        processed_lines += 1

                        # Show progress every 1000 lines
                        if processed_lines % 1000 == 0:
                            print(f"Processed {processed_lines} lines...")

                except json.JSONDecodeError as e:
                    print(f"JSON parsing error in line {line_num}: {e}")
                    continue
                except Exception as e:
                    print(f"Error processing line {line_num}: {e}")
                    continue

    except FileNotFoundError:
        print(f"File {file_path} not found!")
        return
    except Exception as e:
        print(f"Error reading file: {e}")
        return

    if not token_counts:
        print("No 'text' fields found for analysis.")
        return

    # Calculate statistics
    min_tokens = min(token_counts)
    max_tokens = max(token_counts)
    avg_tokens = statistics.mean(token_counts)
    median_tokens = statistics.median(token_counts)

    # Display results
    print("\n" + "=" * 50)
    print("TOKEN ANALYSIS RESULTS")
    print("=" * 50)
    print(f"Total lines in file: {total_lines}")
    print(f"Processed lines with 'text' field: {processed_lines}")
    print(f"Minimum token count: {min_tokens:,}")
    print(f"Maximum token count: {max_tokens:,}")
    print(f"Average token count: {avg_tokens:.2f}")
    print(f"Median token count: {median_tokens:.2f}")
    print(f"Total token count: {sum(token_counts):,}")

    # Additional statistics
    print("\nAdditional statistics:")
    print(f"Standard deviation: {statistics.stdev(token_counts):.2f}")

    # Distribution by ranges
    ranges = [
        (0, 1000, "0-1K"),
        (1000, 5000, "1K-5K"),
        (5000, 10000, "5K-10K"),
        (10000, 50000, "10K-50K"),
        (50000, float('inf'), "50K+")
    ]

    print("\nToken distribution by ranges:")
    for min_range, max_range, label in ranges:
        count = sum(1 for tokens in token_counts if min_range <= tokens < max_range)
        percentage = (count / len(token_counts)) * 100
        print(f"{label}: {count} lines ({percentage:.1f}%)")

def main():
    """Main function to handle command line arguments and run the analysis."""
    parser = argparse.ArgumentParser(
        description="Count token statistics in JSONL files",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python utils/count_tokens.py dataset/next-js-dataset.jsonl
  python utils/count_tokens.py temp/train.jsonl
  python utils/count_tokens.py --help
        """
    )

    parser.add_argument(
        'file_path',
        help='Path to the JSONL file to analyze'
    )

    args = parser.parse_args()
    file_path = args.file_path

    # Check if file exists
    if not Path(file_path).exists():
        print(f"File {file_path} not found!")
        print("Make sure the file exists and the path is correct.")
        sys.exit(1)

    # Check if file has .jsonl extension
    if not file_path.endswith('.jsonl'):
        print(f"Warning: File {file_path} doesn't have .jsonl extension")
        response = input("Continue anyway? (y/N): ")
        if response.lower() != 'y':
            print("Analysis cancelled.")
            sys.exit(0)

    analyze_tokens_in_jsonl(file_path)

if __name__ == "__main__":
    main()
