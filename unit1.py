# The "Python Pioneer" Interactive Application
# A terminal-based trivia game about the history, features, and basics of Python.

# ---------------------------------------------------------------
# Questions: each is a tuple of (question, options, correct letter)
# ---------------------------------------------------------------
questions = [
    (
        "Who created the Python programming language?",
        {"A": "James Gosling", "B": "Guido van Rossum", "C": "Dennis Ritchie", "D": "Bjarne Stroustrup"},
        "B",
    ),
    (
        "In which year was Python first released?",
        {"A": "1985", "B": "1991", "C": "2000", "D": "2008"},
        "B",
    ),
    (
        "What is the Python language named after?",
        {"A": "A snake", "B": "A Greek myth", "C": "Monty Python's Flying Circus", "D": "A math term"},
        "C",
    ),
    (
        "Which feature does Python use to define code blocks?",
        {"A": "Curly braces {}", "B": "Semicolons ;", "C": "Indentation", "D": "BEGIN/END keywords"},
        "C",
    ),
    (
        "Which of these is the correct file extension for Python scripts?",
        {"A": ".pt", "B": ".pyt", "C": ".python", "D": ".py"},
        "D",
    ),
    (
        "Which data type does input() always return?",
        {"A": "int", "B": "str", "C": "float", "D": "bool"},
        "B",
    ),
    (
        "Which operator is used to add to a variable and assign the result (e.g. score ...= 1)?",
        {"A": "+=", "B": "==", "C": "!=", "D": "//"},
        "A",
    ),
]

# ---------------------------------------------------------------
# Welcome message and instructions
# ---------------------------------------------------------------
print("=" * 50)
print("   Welcome to the Python Pioneer Trivia Game!")
print("=" * 50)

# Ask for the user's name (String data type)
player_name = input("What is your name? ").strip()
if player_name == "":
    player_name = "Player"  # default name if nothing was entered

print(f"\nHello, {player_name}! Here is how to play:")
print("  - You will be asked multiple-choice questions about Python.")
print("  - Type the letter of your answer (A, B, C, or D) and press Enter.")
print("  - Each correct answer earns 1 point.\n")

# ---------------------------------------------------------------
# Main game loop: repeats while the user wants to keep playing
# ---------------------------------------------------------------
playing = True
while playing:
    score = 0  # reset score to 0 (Integer data type) at the start of each game

    # Loop through every question
    for number, (question, options, correct) in enumerate(questions, start=1):
        print(f"Question {number}/{len(questions)}: {question}")

        # Display each multiple-choice option
        for letter, text in options.items():
            print(f"  {letter}) {text}")

        # Keep asking until the user gives a valid letter
        answer = input("Your answer: ").strip().upper()
        while answer not in options:
            answer = input("Please enter A, B, C, or D: ").strip().upper()

        # Check the answer and give immediate feedback
        if answer == correct:
            print("Correct!\n")
            score += 1  # increment the score
        else:
            print(f"Incorrect. The right answer was {correct}) {options[correct]}\n")

    # -----------------------------------------------------------
    # Show the final score with a custom message
    # -----------------------------------------------------------
    total = len(questions)
    print("-" * 50)
    print(f"{player_name}, your final score is {score} out of {total}.")

    if score >= total - 1:  # almost or fully perfect
        print("Excellent job!")
    elif score >= total // 2:  # at least half correct
        print("Good effort!")
    else:
        print("You need more practice.")
    print("-" * 50)

    # -----------------------------------------------------------
    # Ask whether to play again
    # -----------------------------------------------------------
    again = input("Would you like to play again? (yes/no) ").strip().lower()
    while again not in ("yes", "no"):
        again = input("Please type 'yes' or 'no': ").strip().lower()

    if again == "yes":
        print("\nGreat, let's go again!\n")  # loop continues, score resets at top
    else:
        playing = False  # ends the while loop

# Goodbye message after the loop ends
print(f"\nThanks for playing, {player_name}! Keep coding in Python!")
