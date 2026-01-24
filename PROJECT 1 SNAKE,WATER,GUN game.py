import random

n = int(input("DO YOU WANT SOME FUN? (1 for YES / 0 for NO): "))

if n == 1:
    while True:
        print("\nSnake Water Gun Game")
        print("Choose anyone:\nSnake\nWater\nGun  \n'q' to quit")

        user = input("Your choice (snake/water/gun/q): ").lower()

        if user == 'q':
            print("Thanks for playing! Goodbye!")
            break

        if user not in ['snake', 'water', 'gun']:
            print("WRONG INPUT! Please choose from snake, water, or gun.")
            continue

        computer = random.choice(['snake', 'water', 'gun'])

        print(f"\nYou chose: {user}")
        print(f"Computer chose: {computer}")

        if user == computer:
            print("It's a tie!")
        elif (user == 'snake' and computer == 'water') or \
             (user == 'water' and computer == 'gun') or \
             (user == 'gun' and computer == 'snake'):
            print("You win!")
        else:
            print("Computer wins!")

else:
    print("No problem! Maybe next time 😊")


