#!/usr/bin/env python3
"""
Utility script for final preparation before fine-tuning.

This script reads a JSONL file with 'question', 'reasoning', 'answer' fields
and converts it into a single 'text' field format suitable for fine-tuning.
Each line is formatted as a single text message with clear sections.
"""

import json
import argparse
import sys
from pathlib import Path

def format_dataset(source_path: str, destination_path: str):
    """
    Reads a JSONL file with 'question', 'reasoning', 'answer' fields
    and converts it into a single 'text' field format.
    """
    print(f"Opening {source_path}...")

    # Create output directory if it doesn't exist
    output_path = Path(destination_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(source_path, 'r', encoding='utf-8') as f_in, \
         open(destination_path, 'w', encoding='utf-8') as f_out:

        count = 0
        for line_num, line in enumerate(f_in, 1):
            try:
                # Load the original data
                original_data = json.loads(line)
                question = original_data.get('question', '')
                # Reasoning is important for the model to learn, so we include it
                reasoning = original_data.get('reasoning', '')
                answer = original_data.get('answer', '')

                # Create the new formatted text block
                # We add reasoning as part of the model's "thinking" before the answer
                formatted_text = (
                    f"### Question:\n{question}\n\n"
                    f"### Reasoning:\n{reasoning}\n\n"
                    f"### Answer:\n{answer}"
                )

                # Create the new JSON object
                new_data = {"text": formatted_text}

                # Write the new JSON object to the output file
                f_out.write(json.dumps(new_data, ensure_ascii=False) + '\n')
                count += 1

                # Show progress every 1000 lines
                if count % 1000 == 0:
                    print(f"Processed {count} records...")

            except json.JSONDecodeError:
                print(f"Warning: Could not decode line {line_num}: {line.strip()}")
            except Exception as e:
                print(f"Error processing line {line_num}: {e}")

    print(f"Successfully processed and saved {count} records to {destination_path}.")
    return count

def main():
    """Main function to handle command line arguments and run the preprocessing."""
    parser = argparse.ArgumentParser(
        description="Final preparation utility before fine-tuning - converts JSONL files to single text format",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
This utility script is needed to do final preparation before fine-tuning.
It converts each line into a single text message with clear sections.

Examples:
  python preprocess_data.py input.jsonl output.jsonl
  python preprocess_data.py dataset/next-js-dataset.jsonl temp/train_formatted.jsonl
  python preprocess_data.py --help
        """
    )

    parser.add_argument(
        'input_file',
        help='Input JSONL file with question, reasoning, answer fields'
    )

    parser.add_argument(
        'output_file',
        help='Output JSONL file with formatted text field'
    )

    args = parser.parse_args()
    input_file = args.input_file
    output_file = args.output_file

    # Check if input file exists
    if not Path(input_file).exists():
        print(f"Error: Input file {input_file} does not exist!")
        sys.exit(1)

    # Check if input file has .jsonl extension
    if not input_file.endswith('.jsonl'):
        print(f"Warning: Input file {input_file} doesn't have .jsonl extension")
        response = input("Continue anyway? (y/N): ")
        if response.lower() != 'y':
            print("Processing cancelled.")
            sys.exit(0)

    # Run preprocessing
    try:
        count = format_dataset(input_file, output_file)
        if count > 0:
            print(f"✅ Preprocessing completed successfully! Processed {count} records.")
        else:
            print("⚠️  No records were processed. Check your input file.")
            sys.exit(1)
    except Exception as e:
        print(f"❌ Error during preprocessing: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()