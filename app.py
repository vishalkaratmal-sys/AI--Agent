from agent import process

print("🤖 Vishal AI")
print("Type 'exit' to quit.\n")

while True:
    user = input("You: ")

    if user.lower() == "exit":
        break

    answer = process(user)
    print("\nAI:", answer)
    print()