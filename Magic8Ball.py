
import random

responses = {
    "serious": [
        "Yes, definitely!",
        "Ask again later.",
        "No chance!",
        "It is certain.",
        "The future looks bright."
    ],

    "funny": [
        "Even Google doesn't know!",
        "Don't ask me, I'm just a ball!",
        "Maybe after some snacks.",
        "404: Answer not found!",
        "Absolutely not. Nice try!"
    ],

    "motivational": [
        "Believe in yourself!",
        "You can do it!",
        "Never give up!",
        "Great things take time.",
        "Your hard work will pay off!"
    ]
}

print("Welcome to the Magic 8-Ball!")
print("Ask a question and let fate decide.")
print("Type 'quit' to exit.")

while True:
    question = input("\nEnter your question: ").strip()

    if question.lower() == "quit":
        print("Thanks for playing! Goodbye!")
        break

    if question == "":
        print("Please enter a question.")
        continue

    print("\nChoose a category:")
    print("1. Serious")
    print("2. Funny")
    print("3. Motivational")

    choice = input("Enter your choice (1-3): ").strip()

    if choice == "1":
        category = "serious"
    elif choice == "2":
        category = "funny"
    elif choice == "3":
        category = "motivational"
    else:
        print("Invalid choice! Please select 1, 2 or 3.")
        continue

    answer = random.choice(responses[category])

    print("\nMagic 8-Ball says:", answer)
