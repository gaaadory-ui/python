import random as r

def genrate_num():
    return r.randint(0, 100)

def game_play():
    num = genrate_num()
    print("\n--- Game Started ---")
    attempts = 0
    while True:
        guess = input(f"Attempt {attempts + 1}/3 - Enter your guess: ")
        
        if not guess.isdigit() or int(guess) < 0 or int(guess) > 100:
            print("Please enter a number between 0 and 100.")
            continue
            
        guess = int(guess)
        attempts += 1 
        if guess < num:
            print("Too low!")
        elif guess > num:
            print("Too high!")
        else:
            print(f"Congratulations ^-^ , You've guessed the number {num}!")
            break

        if attempts >= 3:
            print(f"Game Over -_-!, No attempts left. The number was {num}.")
            break


if __name__ == "__main__":
    print("Welcome to the Number Guessing Game")
    print("You have 3 attempts to guess the number between 0 and 100.")
    choice = True
    while choice:
        game_play()
        replay = input("Do you want to play again? press 'y' for yes or any other key to quit: ").lower()
        if replay != 'y':
            choice = False
            print("Thank you for playing, Goodbye")
