questions = [
    {'question': 'Do we need to add semi-colon in python ?', 'answer': 'No'},
    {'question': 'What () means in python ?', 'answer': 'Tuple'},
    {'question': 'What [] means in python ?', 'answer': 'List'},
    {'question': 'What to use to catch ValueError ?', 'answer': 'try/except'},
    {'question': 'Which keyword is for loops: while, if, break', 'answer': 'while'}
]


def save_score(score):
    with open('score.txt', 'w') as f:
        f.write(f"Score: {score}/{len(questions)}")


score = 0
for q in questions:
    question = q['question']
    user_answer = input(question+"\n").lower().strip()
    if user_answer == q['answer'].lower():
        score += 1
        print('Correct!')
    else:
        print(f"Wrong! Answer was {q['answer']}")

print(f"Final score: You got {score}/{len(questions)}")
if score >= 4:
    print("You are a Python pro!")
else:
    print("Keep practicing!")

save_score(score)