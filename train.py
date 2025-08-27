from mlx_lm import load, generate, stream_generate

# MODEL_NAME = "mlx-community/Devstral-Samll-2507-bf16"
MODEL_NAME = "mlx-community/Devstral-Small-2507-4bit"

model, tokenizer = load(MODEL_NAME)

user_prompt = "generate next.js page using app router with metadata title and seo tags. Page should contain paragraph, title footer. Return only code without any explanation."


def generate_chat_template(prompt):
    if tokenizer.chat_template is not None:
        messages = [{"role": "user", "content": prompt}]

        return tokenizer.apply_chat_template(
            messages, add_generation_prompt=True
        )

    else:
        return prompt

prompt = generate_chat_template(user_prompt)

# ------------------
# звичайна генерація, чекаємо поки вся відповідь згенерується
# response = generate(model, tokenizer, prompt=prompt, verbose=True)
# print(response)
# ------------------
# Стрімінг генерація
for response in stream_generate(model, tokenizer, prompt=prompt):
    print(response.text, end='', flush=True)
