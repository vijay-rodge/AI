
# Assignment 5: Intelligent Agent - Number Guessing Game

def guessing_agent(low, high):
    attempts = 0

    print("Think of a number between 1 and 100.")

    while low <= high:
        guess = (low + high) // 2
        attempts += 1

        print("Agent Guess:", guess)
        feedback = input("Enter higher, lower or correct: ").lower()

        if feedback == "higher":
            low = guess + 1

        elif feedback == "lower":
            high = guess - 1

        elif feedback == "correct":
            print("Number guessed successfully!")
            print("Total attempts:", attempts)
            return

        else:
            print("Invalid feedback!")

    print("Invalid feedback sequence!")


guessing_agent(1, 100)
