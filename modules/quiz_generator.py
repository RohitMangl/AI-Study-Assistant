import random

def generate_quiz(text):

    words = text.split()

    quiz = []

    for i in range(5):

        word = random.choice(words)

        quiz.append(
            f"What is the meaning of '{word}'?"
        )

    return quiz