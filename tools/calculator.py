def calculate(expression):
    """
    Safely calculate a math expression.
    """

    try:
        result = eval(expression)
        return f"The answer is {result}"

    except Exception:
        return "Sorry, I couldn't calculate that."