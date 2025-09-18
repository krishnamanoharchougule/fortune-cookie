# my_script.py
import random

def get_answer(question: str) -> str:
    responses = {
        1: "Yes - definitely.",
        2: "It is decidedly so.",
        3: "Without a doubt.",
        4: "Reply hazy, try again.",
        5: "Ask again later.",
        6: "Better not tell you now.",
        7: "My sources say no.",
        8: "Outlook not so good.",
        9: "Very doubtful."
    }
    random_num = random.randint(1, 9)
    return responses[random_num]
