## Prompt
Проаналізуй кожен mdx файл в папці dataset/next-js-docs і створи датасет для кожного файлу в форматі jsonl в папку dataset/jsonl. Не створюй python скриптів, аналізуй файли сам. Ocь правила для датасету:
1. Використовуй AI для опрацювання кожного файлу. Все повинно бути на англійській мові.
2. Датасет повинен мати 3 поля: question, reasoning, answer. Твоя задача якісно згенерувати ці поля.
3. Поле answer повинно мати код. Цей датасет буде використовуватися для генерації коду і його результат буде в основному код з коментарями або без них.
4. З кожного mlx файлу згенеруй декілька питань для датасету для тренування.
5. Pages router в next.js повинен бути deprecated. Всі блоки в mdx файлах що огорнуті компонентом <PagesOnly> повинні бути позначені як deprecated щоб модель знала що вони вже DEPRECATED і не повинні виокристовуватися.
6. Для стилізації використовуй tailwind.

Результат має бути створено стільки файлів з розширенням jsonl скільки є mdx файлів в папці dataset/next-js-docs. Кожен цей файл має містити дані для fine tuning на основі інформації з mdx файлу. Деякі jsonl файли вже були створені, не замінюй їх. Не добавляй пусті рядки в jsonl файлах

## Запуск finetuning
1. записати датасет в інший формат
cd dataset && python preprocess_data.py



# Utils script

### count_tokens.py
Usage:
```sh
python utils/count_tokens.py path/to/your/file.jsonl

# Examples
python utils/count_tokens.py dataset/next-js-dataset.jsonl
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