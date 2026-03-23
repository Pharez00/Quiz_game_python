import random
import time

# List of questions
questions = [
    {
        "question": "Who won the 2018 FIFA World Cup?",
        "options": ["France", "Croatia", "Brazil", "Germany"],
        "answer": "France"
    },
    {
        "question": "Which country has the most World Cup wins?",
        "options": ["Brazil", "Germany", "Italy", "Argentina"],
        "answer": "Brazil"
    },
    {
        "question": "Who won the Golden Boot in 2014?",
        "options": ["James Rodriguez", "Lionel Messi", "Neymar", "Thomas Muller"],
        "answer": "James Rodriguez"
    },
    {
        "question": "Which country hosted the 2006 World Cup?",
        "options": ["Germany", "South Africa", "Brazil", "Japan"],
        "answer": "Germany"
    },
    {
        "question": "Which country won the first ever World Cup in 1930?",
        "options": ["Uruguay", "Argentina", "Italy", "Brazil"],
        "answer": "Uruguay"
    },
    {
        "question": "Who scored the 'Hand of God' goal?",
        "options": ["Diego Maradona", "Pelé", "Lionel Messi", "Cristiano Ronaldo"],
        "answer": "Diego Maradona"
    },
    {
        "question": "Which country won the 2010 World Cup?",
        "options": ["Spain", "Netherlands", "Germany", "Italy"],
        "answer": "Spain"
    },
    {
        "question": "Who has won the World Cup as a player and a coach?",
        "options": ["Mário Zagallo", "Pelé", "Franz Beckenbauer", "Didier Deschamps"],
        "answer": "Mário Zagallo"
    },
    {
        "question": "Which player has the most goals in a single World Cup?",
        "options": ["Just Fontaine", "Miroslav Klose", "Ronaldo", "Gerd Muller"],
        "answer": "Just Fontaine"
    },
    {
        "question": "Which country won the 1998 World Cup?",
        "options": ["France", "Brazil", "Croatia", "Netherlands"],
        "answer": "France"
    }
]

# Shuffle the questions
random.shuffle(questions)

score = 0
question_time = 10  # seconds per question

print("Welcome to the Football World Cup Quiz! ")
print(f"You have {question_time} seconds for each question.\n")

while True:
    for idx, q in enumerate(questions, start=1):
        print(f"Question {idx}: {q['question']}")

        # Shuffle options
        options = q['options'].copy()
        random.shuffle(options)

        for i, option in enumerate(options, start=1):
            print(f"{i}. {option}")

        start_time = time.time()
        try:
            choice = int(input("Your answer (1-4): "))
            elapsed_time = time.time() - start_time
        except ValueError:
            choice = 0
            elapsed_time = time.time() - start_time

        if elapsed_time > question_time:
            print("Time's up! No points awarded.")
        elif choice < 1 or choice > 4:
            print("Invalid choice. No points awarded.")
        elif options[choice - 1] == q["answer"]:
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! The correct answer was: {q['answer']}\n")

        # Short pause before next question
        time.sleep(1)

    print(f"Quiz Finished! Your final score: {score}/{len(questions)}")

    should_continue = input('will you like to play again? (y/n): ')
    if should_continue == 'n':
        break
