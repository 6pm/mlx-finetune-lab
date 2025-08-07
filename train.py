from mlx_lm import load, generate

MODEL_NAME = "mlx-community/Devstral-Samll-2507-bf16"




model, tokenizer = load(MODEL_NAME)

prompt = "what's is the difference between app router and page router in nextjs?"

if tokenizer.chat_template is not None:
    messages = [{"role": "user", "content": prompt}]
    prompt = tokenizer.apply_chat_template(
        messages, add_generation_prompt=True
    )

response = generate(model, tokenizer, prompt=prompt, verbose=True)

print(response)
