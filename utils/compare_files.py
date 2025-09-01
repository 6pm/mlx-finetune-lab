#!/usr/bin/env python3
import os
import argparse
import sys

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

def compare_directories(dir1, dir2, output_file=None):
    """Compare two directories and return comparison results"""
    
    # Get files without extensions
    dir1_files = get_files_without_extensions(dir1)
    dir2_files = get_files_without_extensions(dir2)

    # Convert to sets for easier comparison
    dir1_set = set(dir1_files)
    dir2_set = set(dir2_files)

    # Find differences
    only_in_dir1 = dir1_set - dir2_set
    only_in_dir2 = dir2_set - dir1_set
    common_files = dir1_set & dir2_set

    # Print results
    print("=" * 60)
    print(f"FILE COMPARISON: {dir1} vs {dir2}")
    print("=" * 60)

    print(f"\n📁 {os.path.basename(dir1)} files ({dir1}): {len(dir1_files)}")
    print(f"📁 {os.path.basename(dir2)} files ({dir2}): {len(dir2_files)}")

    print(f"\n✅ Common files (both formats): {len(common_files)}")
    if common_files:
        print("Files that exist in both formats:")
        for file in sorted(common_files):
            print(f"  • {file}")

    print(f"\n❌ Only in {os.path.basename(dir1)} (missing in {os.path.basename(dir2)}): {len(only_in_dir1)}")
    if only_in_dir1:
        print(f"Files that exist only in {os.path.basename(dir1)} format:")
        for file in sorted(only_in_dir1):
            print(f"  • {file}")

    print(f"\n❌ Only in {os.path.basename(dir2)} (missing in {os.path.basename(dir1)}): {len(only_in_dir2)}")
    if only_in_dir2:
        print(f"Files that exist only in {os.path.basename(dir2)} format:")
        for file in sorted(only_in_dir2):
            print(f"  • {file}")

    print(f"\n📊 Summary:")
    print(f"  • Total files to process: {len(only_in_dir2)}")
    print(f"  • Files already processed: {len(common_files)}")
    print(f"  • Coverage: {len(common_files)}/{len(dir2_files)} ({len(common_files)/len(dir2_files)*100:.1f}%)")

    # Save results to file if specified
    if output_file:
        with open(output_file, "w", encoding="utf-8") as f:
            f.write("FILE COMPARISON RESULTS\n")
            f.write("=" * 40 + "\n\n")
            f.write(f"{os.path.basename(dir1)} files: {len(dir1_files)}\n")
            f.write(f"{os.path.basename(dir2)} files: {len(dir2_files)}\n")
            f.write(f"Common files: {len(common_files)}\n")
            f.write(f"Only in {os.path.basename(dir1)}: {len(only_in_dir1)}\n")
            f.write(f"Only in {os.path.basename(dir2)}: {len(only_in_dir2)}\n\n")

            f.write(f"FILES TO PROCESS (only in {os.path.basename(dir2)}):\n")
            f.write("-" * 30 + "\n")
            for file in sorted(only_in_dir2):
                f.write(f"{file}\n")

        print(f"\n💾 Results saved to: {output_file}")

def main():
    """Main function to handle command line arguments and run the comparison."""
    parser = argparse.ArgumentParser(
        description="Compare files between two directories",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python compare_files.py dataset/jsonl dataset/next-js-docs
  python compare_files.py dataset/jsonl dataset/next-js-docs -o results.txt
  python compare_files.py --help
        """
    )
    
    parser.add_argument(
        'dir1',
        help='First directory to compare'
    )
    
    parser.add_argument(
        'dir2',
        help='Second directory to compare'
    )
    
    parser.add_argument(
        '-o', '--output',
        help='Output file to save results (optional)',
        default=None
    )
    
    args = parser.parse_args()
    dir1 = args.dir1
    dir2 = args.dir2
    output_file = args.output

    # Check if directories exist
    if not os.path.exists(dir1):
        print(f"Error: Directory {dir1} does not exist!")
        sys.exit(1)
    
    if not os.path.exists(dir2):
        print(f"Error: Directory {dir2} does not exist!")
        sys.exit(1)
    
    # Run comparison
    compare_directories(dir1, dir2, output_file)

if __name__ == "__main__":
    main()
