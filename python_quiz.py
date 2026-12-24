questions = (
    "1. What is the capital of France?",
    "2. What is the largest planet in our solar system?",
    "3. What is the chemical symbol for gold?",
    "4. What is the powerhouse of the cell?",
    "5. What is the largest mammal in the world?",
    "6. What is the capital of Japan?"
)

options = (
    ("A) London", "B) Berlin", "C) Paris", "D) Madrid"),
    ("A) Earth", "B) Jupiter", "C) Saturn", "D) Neptune"),
    ("A) Ag", "B) Al", "C) As", "D) Au"),
    ("A) Nucleus", "B) Mitochondria", "C) Ribosome", "D) Endoplasmic Reticulum"),
    ("A) Blue Whale", "B) Elephant", "C) Giraffe", "D) Hippopotamus"),
    ("A) Beijing", "B) Seoul ", "C) Tokyo", "D) Bangkok")
)

answers = ("C", "B", "D", "B", "A", "C")
guesses = []
score = 0
question_num = 0

for question in questions:
    print ("--------------------------------")
    print (question)
    
    for option in options[question_num]:
        print (option)
    guess = input("Enter (A, B, C, or D): ").upper()
    guesses.append(guess)

    if guess == answers[question_num]:
        question_num += 1
        score += 1
    else:
        question_num += 1

print ("--------------------------------")
print ("Results")
print (f"you scored {score} out of 6 questions")


