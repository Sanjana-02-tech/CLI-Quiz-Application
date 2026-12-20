
questions = [
    {
        "question": "1. Which language are we using?",
        "options": ["A. Java", "B. Python", "C. C++", "D. HTML"],
        "answer": "B"
    },
    {
        "question": "2. Which function displays output in Python?",
        "options": ["A. input()", "B. print()", "C. type()", "D. int()"],
        "answer": "B"
    },
    {
        "question": "3. Which loop repeats while a condition is true?",
        "options": ["A. if", "B. else", "C. while", "D. break"],
        "answer": "C"
    },
    {
        "question": "4. Which data type stores True or False?",
        "options": ["A. int", "B. str", "C. float", "D. bool"],
        "answer": "D"
    },
    {
        "question": "5. Which symbol is used for comments?",
        "options": ["A. #", "B. @", "C. $", "D. &"],
        "answer": "A"
    }
]

score = 0

print("===== PYTHON QUIZ =====")

name = input("Enter your name: ")

for q in questions:
    print("\n" + q["question"])

    for option in q["options"]:
        print(option)

    while True:
       answer = input("Enter your answer (A/B/C/D): ").upper()

       if answer in ["A", "B", "C", "D"]:
         break
       else:
          print("Invalid choice! Try again.")

    if answer == q["answer"]:
        print("Correct!")
        score = score + 1
    else:
        print("Incorrect!")

print("\n===== QUIZ RESULT =====")
print("Name:", name)
print("Your score:", score, "/", len(questions))

print("Name:", name)
print("Your score:", score, "/", len(questions))
file = open("scores.txt", "a")
file.write(name + " - " + str(score) + "\n")
file.close()

print("Score saved successfully!")
print("\n===== PREVIOUS SCORES =====")
file = open("scores.txt", "r")
print(file.read())
file.close()
