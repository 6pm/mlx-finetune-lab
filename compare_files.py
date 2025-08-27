#!/usr/bin/env python3
import os
from pathlib import Path

def get_files_without_extensions(directory):
    """Get list of files without extensions from a directory"""
    if not os.path.exists(directory):
        print(f"Directory {directory} does not exist!")
        return []

    files = []
    for file in os.listdir(directory):
        if os.path.isfile(os.path.join(directory, file)):
            # Remove file extension
            name_without_ext = os.path.splitext(file)[0]
            files.append(name_without_ext)

    return sorted(files)

def main():
    # Define directories
    jsonl_dir = "dataset/jsonl"
    mdx_dir = "dataset/next-js-docs"

    # Get files without extensions
    jsonl_files = get_files_without_extensions(jsonl_dir)
    mdx_files = get_files_without_extensions(mdx_dir)

    # Convert to sets for easier comparison
    jsonl_set = set(jsonl_files)
    mdx_set = set(mdx_files)

    # Find differences
    only_in_jsonl = jsonl_set - mdx_set
    only_in_mdx = mdx_set - jsonl_set
    common_files = jsonl_set & mdx_set

    # Print results
    print("=" * 60)
    print("FILE COMPARISON: dataset/jsonl vs dataset/next-js-docs")
    print("=" * 60)

    print(f"\n📁 JSONL files (dataset/jsonl): {len(jsonl_files)}")
    print(f"📁 MDX files (dataset/next-js-docs): {len(mdx_files)}")

    print(f"\n✅ Common files (both formats): {len(common_files)}")
    if common_files:
        print("Files that exist in both formats:")
        for file in sorted(common_files):
            print(f"  • {file}")

    print(f"\n❌ Only in JSONL (missing MDX): {len(only_in_jsonl)}")
    if only_in_jsonl:
        print("Files that exist only in JSONL format:")
        for file in sorted(only_in_jsonl):
            print(f"  • {file}")

    print(f"\n❌ Only in MDX (missing JSONL): {len(only_in_mdx)}")
    if only_in_mdx:
        print("Files that exist only in MDX format:")
        for file in sorted(only_in_mdx):
            print(f"  • {file}")

    print(f"\n📊 Summary:")
    print(f"  • Total files to process: {len(only_in_mdx)}")
    print(f"  • Files already processed: {len(common_files)}")
    print(f"  • Coverage: {len(common_files)}/{len(mdx_files)} ({len(common_files)/len(mdx_files)*100:.1f}%)")

    # Save results to files for reference
    with open("comparison_results.txt", "w", encoding="utf-8") as f:
        f.write("FILE COMPARISON RESULTS\n")
        f.write("=" * 40 + "\n\n")
        f.write(f"JSONL files: {len(jsonl_files)}\n")
        f.write(f"MDX files: {len(mdx_files)}\n")
        f.write(f"Common files: {len(common_files)}\n")
        f.write(f"Only in JSONL: {len(only_in_jsonl)}\n")
        f.write(f"Only in MDX: {len(only_in_mdx)}\n\n")

        f.write("FILES TO PROCESS (only in MDX):\n")
        f.write("-" * 30 + "\n")
        for file in sorted(only_in_mdx):
            f.write(f"{file}.mdx\n")

    print(f"\n💾 Results saved to: comparison_results.txt")

if __name__ == "__main__":
    main()
