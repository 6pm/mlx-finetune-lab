from dotenv import load_dotenv
load_dotenv()

import subprocess
from datetime import datetime
import time
import os

# Configuration constants for MLX LoRA fine-tuning
MODEL_NAME = os.getenv("MODEL_NAME", "mlx-community/Devstral-Small-2507-4bit")  # Base model to fine-tune (can be overridden via environment variable)
DATA_PATH = "./temp"  # Path to the dataset directory containing train.jsonl and valid.jsonl files
CONFIG_FILE = "./config.yaml"  # LoRA configuration file with hyperparameters and training settings

# enable/disable Weights & Biases logging ---
WANDB_API_KEY = os.getenv("WANDB_API_KEY", None)
WANDB_PROJECT_NAME = "mlx-finetune-lab"

# Generate adapter output path with current date for organization
# Format: ./adapters/DD-MM-YYYY (e.g., ./adapters/31-08-2025)
current_date = datetime.now()
ADAPTER_PATH = f"./adapters/{current_date.day:02d}-{current_date.month:02d}-{current_date.year}"


def run_training():
    """
    Constructs and runs the MLX LoRA fine-tuning command with the updated syntax.
    """
    # Construct the MLX LoRA training command
    command = [
        "python", "-m", "mlx_lm", "lora",  # MLX LoRA module
        "--model", MODEL_NAME,              # Base model to fine-tune
        "--train",                          # Enable training mode
        "--data", DATA_PATH,                # Path to training dataset
        "--adapter-path", ADAPTER_PATH,     # Output path for the adapter
        "--config", CONFIG_FILE             # LoRA configuration file
    ]

     # enable wandb for logging when key is added to .env
    if WANDB_API_KEY:
        command.extend(["--wandb", WANDB_PROJECT_NAME])
        print("📊 Weights & Biases logging is enabled.")

    print("🚀 Starting fine-tuning with the following command:")
    print(' '.join(command))
    print("-" * 50)

    try:
        # Record start time for duration tracking
        start_time = time.time()

        # Execute the training command
        # check=True ensures the function raises an exception if the command fails
        subprocess.run(command, check=True)

        # Calculate and display training duration
        end_time = time.time()
        training_duration = end_time - start_time

        print("-" * 50)
        print(f"✅ Training completed successfully in {training_duration:.2f} seconds.")
        print(f"📁 Adapter saved to: {ADAPTER_PATH}")
        print(f"🔧 You can now use this adapter for inference with run_inference.py")

    except subprocess.CalledProcessError as e:
        print(f"❌ An error occurred during training: {e}")

if __name__ == "__main__":
    run_training()
