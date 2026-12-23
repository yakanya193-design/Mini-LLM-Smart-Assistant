import ollama

print("Welcome to Mini LLM Smart Assistant!")

messages = [
    {
        "role": "system",
        "content": "You are a friendly study assistant. Explain every topic in simple English with examples."
    }
]

while True:
    question = input("\nYou: ")

    if question.lower() == "exit":
        print("Goodbye!")
        break

    messages.append({
        "role": "user",
        "content": question
    })

    response = ollama.chat(
    model="qwen2.5:0.5b",
    messages=messages,
    options={
        "temperature": 0.7
    }
)
    

    answer = response["message"]["content"]

    print("\nAI:", answer)

    messages.append({
        "role": "assistant",
        "content": answer
    })