import random

def generate_number():
    return random.randint(1,100)

def get_guess():
    guess=int(input("enter your guess:"))
    return guess

def check_guess(guess, number):
    if guess > number:
        return"Too High"
    elif guess < number:
        return "Too Low"
    else:
        return "correct!"

def play_game():
    number=generate_number()
    attempts=0
    max_attempts=6

    while attempts <max_attempts:
        guess=get_guess()
        attempts+= 1

    result=check_guess(guess,number)
    print(result)

    if result == "correct!":
        print("you win!")

    
        



    else:
        print("game over!")

    print("attempts=",attempts)

def main():
    play_game()


main()


