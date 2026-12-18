import random

def get_computer_choice():
    choices=["rock","paper","scissors"]
    return random.choice(choices)

def get_player_choice():
    player=(input("enter rock,paper or scissors:")).lower()
    return player

def check_winner(player,computer):
    print("player",player)
    print("computer",computer)

    if player == computer:
        print("it s a draw!")

    elif player =="rock" and computer =="scissors":
        print("player wins!")

    elif player =="scissors"and computer =="paper":
        print("players wins!")

    elif player =="paper"and computer=="rock":
        print("players wins!")

    else:
        print("computer wins!")

def play_game():
    player=get_player_choice()
    computer=get_computer_choice()
    check_winner(player,computer)

def main():
    print("welcome to the rock paper scissors game")
    play_game()
    
    
main()