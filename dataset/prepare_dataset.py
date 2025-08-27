#!/usr/bin/env python3

import os
import re
import json
import glob
from typing import List, Dict

DATASET_NAME_JSONL = "next-js-dataset.jsonl"
DOCS_DIR = "next.js-docs"


class NextJSDatasetConverter:
    def __init__(self, docs_dir: str = DOCS_DIR):
        self.docs_dir = docs_dir
        self.sections = []

    def find_markdown_files(self) -> List[str]:
        """Find all .md and .mdx files in the docs directory."""
        pattern = os.path.join(self.docs_dir, "**/*.md*")
        files = glob.glob(pattern, recursive=True)
        return [f for f in files if f.endswith(('.md', '.mdx'))]

    def split_by_headings(self, content: str) -> List[Dict]:
        """Split content into sections based on headings (## or ###)."""
        lines = content.split('\n')
        sections = []
        current_section = {"title": "", "content": []}

        for line in lines:
            # Check for headings (## or ###)
            heading_match = re.match(r'^(#{2,3})\s+(.+)$', line)
            if heading_match:
                # Save previous section if it has content
                if current_section["content"] or current_section["title"]:
                    sections.append(current_section.copy())

                # Start new section
                title = heading_match.group(2).strip()
                current_section = {
                    "title": title,
                    "content": []
                }
            else:
                current_section["content"].append(line)

        # Add the last section
        if current_section["content"] or current_section["title"]:
            sections.append(current_section)

        return sections

    def process_file(self, filepath: str) -> List[Dict]:
        """Process a single markdown file."""
        print(f"Processing: {filepath}")

        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()

            # Split into sections
            sections = self.split_by_headings(content)

            # Add filename to each section
            for section in sections:
                section["filename"] = os.path.basename(filepath)

            return sections

        except Exception as e:
            print(f"Error processing {filepath}: {e}")
            return []

    def save_to_jsonl(self, output_file: str = DATASET_NAME_JSONL):
        """Save the sections to JSONL file."""
        with open(output_file, 'w', encoding='utf-8') as f:
            for section in self.sections:
                f.write(json.dumps(section, ensure_ascii=False) + '\n')

        print(f"Dataset saved to {output_file}")
        print(f"Total sections: {len(self.sections)}")

    def parse_all_files(self):
        """Main conversion process."""
        print("Starting Next.js documentation processing...")

        # Find all markdown files
        files = self.find_markdown_files()
        print(f"Found {len(files)} markdown files")

        # Process each file
        for filepath in files:
            sections = self.process_file(filepath)
            self.sections.extend(sections)

        print(f"Total sections found: {len(self.sections)}")


def main():
    """Main function to run the converter."""
    converter = NextJSDatasetConverter()
    converter.parse_all_files()

    # Save sections to a file
    output_file = "sections_output.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(converter.sections, f, ensure_ascii=False, indent=2)

    print(f"Sections saved to {output_file}")
    print(f"Total sections: {len(converter.sections)}")


if __name__ == "__main__":
    main()
