def scoreQuiz():
    key = input("Enter your answer key with commas between each letter: ")
    answers = input("Enter your answers with commas between each letter: ")

    key = list(key)
    answers = list(answers)
    correct = 0
    incorrect = 0

    for i in range(0, key):
        if key[i] == answers[i]:
            correct += 1
        else:
            incorrect += 1
pass