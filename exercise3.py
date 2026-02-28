print("Welcome to the Kaun Banega Crorepati game!")

questions = [
    ["Which is used to create web pages?", "html", "css", "javascript", "python", "a"],
    ["Which language is used for machine learning?", "python", "java", "c++", "javascript", "a"],
    ["Which programming language is used for data science?", "python", "java", "c++", "javascript", "a"],
]

levels = [1000, 2000, 3000]
money = 0

for i in range(len(questions)):
    question = questions[i]
    print(f"\nQuestion for Rs. {levels[i]}")
    print(question[0])
    print(f"a. {question[1]}    b. {question[2]}")
    print(f"c. {question[3]}    d. {question[4]}")

    reply = input("Enter your answer (a-d): ").strip().lower()

    if reply == question[5]:
        money = levels[i]
        print(f"Correct answer! You have won Rs. {levels[i]}")
    else:
        print("Wrong answer.")
        break

print(f"\nGame over! You take home Rs. {money}")

