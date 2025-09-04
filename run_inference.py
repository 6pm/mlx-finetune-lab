# generate.py
import os
from mlx_lm import load, generate

# --- Model Parameters ---
MODEL_NAME = os.getenv("MODEL_NAME", "mlx-community/Devstral-Small-2507-4bit")
ADAPTER_PATH = "./adapters/31-08-2025"

# Formulate your query in the same format as the training data
# It's important to end the prompt with the beginning of the section that the model should fill
PROMPT = (
    "### Question:\n"
    "Create a page with user info card component in Next.js using app router which will show user agent on the top and on the bottom Info if user is logged in or not, read this infor from the cookie 'LOGGED_IN'. "
    "Generate a code without explanation.\n\n"
    "### Reasoning:\n"
    "Need to create a React component. Use div as container. "
    "Add image, name, price and button. "
    "Apply Tailwind classes for shadows, spacing and text styling.\n\n"
    "### Answer:\n"
)

def run_inference(prompt: str):
    """
    Loads the model with the LoRA adapter and generates a response.
    """
    print("Loading model and adapter...")
    try:
        model, tokenizer = load(MODEL_NAME, adapter_path=ADAPTER_PATH)
    except Exception as e:
        print(f"Error loading model or adapter: {e}")
        return

    print("Generating response...")

    # generate() returns a generator, so we join its parts
    response_generator = generate(
        model,
        tokenizer,
        prompt=prompt,
        verbose=True, # Shows generation speed
        max_tokens=512 # Maximum response length
    )

    full_response = "".join(token for token in response_generator)

    # The response contains your prompt, so we could remove it
    # But for simplicity, we'll output everything as is

if __name__ == "__main__":
    run_inference(prompt=PROMPT)
