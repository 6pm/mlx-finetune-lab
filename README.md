##  Для чого цей проект
Цей проект створений для того, щоб зробити з документації Next.js в .md форматі датасет для finetuning в jsonl форматі. Датасет має поля: "question", "reasoning" та "answer".
І потім запустити тренування на MLX версії моделі на apple silicon локально на компютері. Сам процес тренування займає від 5 годин залежно від кількості VRAM на вашому компютері. Цей код не буде працювати на Windows чи ішних платформах крім Mac OS тому що MLX працює тільки на Mac OS.


## Запуск finetuning
1. записати датасет в інший формат
cd dataset && python preprocess_data.py



# Utils scripts


### python merge_and_shuffle_jsonl.py
This script merges all .jsonl files in the folder into a single .jsonl file and then shuffles it to ensure a random data distribution before model training.
Usage:
```sh
python merge_and_shuffle_jsonl.py dataset/jsonl merged_dataset.jsonl
python merge_and_shuffle_jsonl.py temp/ output/combined.jsonl
python merge_and_shuffle_jsonl.py --help
```



### preprocess_data.py
This script is used for the final preparation step before fine-tuning, converting structured data into the single text message format that models need for training. Output will be in this format:
```py
{"text": (
  f"### Question:\n{question}\n\n"
  f"### Reasoning:\n{reasoning}\n\n"
  f"### Answer:\n{answer}"
)}

```
Usage:
```sh
# Basic usage - preprocess JSONL files for fine-tuning
python utils/preprocess_data.py input.jsonl output.jsonl

# Examples
python utils/preprocess_data.py dataset/next-js-dataset.jsonl temp/train_formatted.jsonl
python utils/preprocess_data.py dataset/jsonl/sample.jsonl processed/sample_formatted.jsonl

# Get help
python utils/preprocess_data.py --help
```


### count_tokens.py
Utility script that analyzes .jsonl files by counting tokens in the "text" field of each line. It generates detailed statistics—including total, min, max, average, and median counts, plus distribution ranges—to quickly assess datasets before training language models.
**Note:** The script requires each line to be a JSON object with a "text" field and will not work with other structures (e.g., with "question", "answer" fields).

Example output:
```sh
==================================================
TOKEN ANALYSIS RESULTS
==================================================
Total lines in file: 930
Processed lines with 'text' field: 930
Minimum token count: 78
Maximum token count: 3,679
Average token count: 494.91
Median token count: 271.50
Total token count: 460,270

Additional statistics:
Standard deviation: 538.86

Token distribution by ranges:
0-1K: 808 lines (86.9%)
1K-5K: 122 lines (13.1%)
5K-10K: 0 lines (0.0%)
10K-50K: 0 lines (0.0%)
50K+: 0 lines (0.0%)
```

Usage:
```sh
python utils/count_tokens.py path/to/file.jsonl

# Examples
python utils/count_tokens.py temp/train.jsonl

# Get help
python utils/count_tokens.py --help
```


### compare_files.py
Usage:
```sh
# Basic usage - compare two directories
python utils/compare_files.py dir1 dir2

# Examples
python utils/compare_files.py dataset/jsonl dataset/next-js-docs
python utils/compare_files.py temp/ folder1/

# Save results to a file
python utils/compare_files.py dataset/jsonl dataset/next-js-docs -o results.txt

# Get help
python utils/compare_files.py --help
```



# System Prompt for parsing md files to jsonl dataset
"""Analyze all .mdx files in the dataset/next-js-docs directory. For each one, create a corresponding .jsonl file in dataset/jsonl.

Instructions:
- If a .jsonl output file already exists, skip it. Do not overwrite.
- For each new file, generate 3-5 training examples in JSONL format (one JSON object per line).
- Each JSON object must contain three keys: question, reasoning, and answer.
- All generated content must be in English.
- The answer field must be a code snippet.
- CRITICAL: Any content from a <PagesOnly> block is DEPRECATED.
    a. In the reasoning field, state that the Pages Router is outdated.
    b. In the answer code, add the comment: // DEPRECATED: Uses legacy Pages Router.
- Use Tailwind CSS for all styling examples.
- Do not add empty lines in the .jsonl files.

Perform this task directly. **Do not write a Python script**.
"""