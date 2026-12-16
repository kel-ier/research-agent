import ollama

response = ollama.chat(
    model = "qwen3:4b",
    messages = [
        {
            "role":"user",
            "content": "Explain how a GPU operates differently from a CPU"
        }
    ]
)

print(response.message.role)