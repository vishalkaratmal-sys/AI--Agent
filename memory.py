memory = []

def save(role, text):
    memory.append({
        "role": role,
        "text": text
    })

def get_history():
    conversation = ""

    for message in memory:
        conversation += f"{message['role']}: {message['text']}\n"

    return conversation