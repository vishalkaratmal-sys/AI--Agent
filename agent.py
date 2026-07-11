import os
from dotenv import load_dotenv
from google import genai

from tools.calculator import calculate
from memory import save, get_history

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
def process(user_input):

    history = get_history()

    messages = f"""
Previous Conversation:
{history}

User: {user_input}

AI:
"""

    math_symbols = ["+", "-", "*", "/", "%"]

    if any(symbol in user_input for symbol in math_symbols):
        answer = calculate(user_input)

        save("User", user_input)
        save("AI", answer)

        return answer

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=messages
    )

    answer = response.text

    save("User", user_input)
    save("AI", answer)

    return answer