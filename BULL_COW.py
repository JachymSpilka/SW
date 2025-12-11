# projekt_2.py - druhý projekt do Engeto Online Python Akademie
# autor: Petr Svet
# email: petr.svet@gmail.com

import random

def generate_secret():
    digits = list("0123456789")
    random.shuffle(digits)
    if digits[0] == "0":
        for i in range(1, 10):
            if digits[i] != "0":
                digits[0], digits[i] = digits[i], digits[0]
                break
    return "".join(digits[:4])

def validate_input(guess):
    return len(guess) == 4 and guess.isdigit() and len(set(guess)) == 4

def count_bulls_and_cows(secret, guess):
    bulls = sum(s == g for s, g in zip(secret, guess))
    cows = sum(g in secret for g in guess) - bulls
    return bulls, cows

def main():
    print("Hi there!")
    print("--------------------------------------------------")
    print("I've generated a random 4 digit number for you.")
    print("Let's play a bulls and cows game.")
    print("--------------------------------------------------")

    secret = generate_secret()
    attempts = 0

    while True:
        guess = input("Enter a number: ")

        if not validate_input(guess):
            print("--------------------------------------------------")
            print("Invalid input! Enter 4 different digits.")
            print("--------------------------------------------------")
            continue

        attempts += 1
        bulls, cows = count_bulls_and_cows(secret, guess)

        print("--------------------------------------------------")
        print(f"{bulls} bull{'s' if bulls != 1 else ''}, {cows} cow{'s' if cows != 1 else ''}")
        print("--------------------------------------------------")

        if bulls == 4:
            print(f"Correct, you've guessed the right number in {attempts} guesses!")
            print("That's amazing!")
            break

if __name__ == "__main__":
    main()