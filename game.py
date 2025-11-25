import random

print("🎮 Rock-Paper-Scissors Game 🎮")

user_score = 0
computer_score = 0

while True:
    # User Input
    user_choice = input("Choose rock, paper, or scissors: ").lower()

    if user_choice not in ["rock", "paper", "scissors"]:
        print("Invalid choice! Try again.\n")
        continue

    # Computer Selection
    computer_choice = random.choice(["rock", "paper", "scissors"])

    # Display Both Choices
    print(f"You chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")

    # Game Logic
    if user_choice == computer_choice:
        print("It's a tie!")
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "scissors" and computer_choice == "paper") or \
         (user_choice == "paper" and computer_choice == "rock"):
        print("You win!")
        user_score += 1
    else:
        print("You lose!")
        computer_score += 1

    # Score Tracking
    print(f"Score → You: {user_score} | Computer: {computer_score}\n")

    # Play Again
    play_again = input("Do you want to play again? (yes/no): ").lower()
    if play_again != "yes":
        print("Thanks for playing!")
        break