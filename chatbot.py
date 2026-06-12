import ollama

conversation_history = []

print("🤖 AI Q&A Chatbot (powered by Ollama) — type 'quit' to exit\n")

while True:
    user_input = input("You: ").strip()
    if user_input.lower() in ("quit", "exit"):
        print("Goodbye!")
        break
    if not user_input:
        continue

    # Add user message to history
    conversation_history.append({
        "role": "user",
        "content": user_input
    })

    # Call local Ollama model
    response = ollama.chat(
        model="llama3",
        messages=[
            {"role": "system", "content": "You are a helpful Q&A assistant. Answer questions clearly and concisely."},
            *conversation_history
        ]
    )

    assistant_reply = response["message"]["content"]

    # Add reply to history (multi-turn memory)
    conversation_history.append({
        "role": "assistant",
        "content": assistant_reply
    })

    print(f"\nBot: {assistant_reply}\n")