# 02_rock_paper_scissors.py
# Topic: Games - rock, paper, scissors
# This program plays 3 rounds of rock-paper-scissors against
# the computer (seeded, so the demo is the same every run).

import random

random.seed(1)  # fixed seed so the demo is the same every run
choices = ["rock", "paper", "scissors"]
player_moves = ["rock", "paper", "scissors"]  # change these values to try your own input

wins = {"rock": "scissors", "paper": "rock", "scissors": "paper"}
player_score = computer_score = 0

for round_no, player in enumerate(player_moves, start=1):
    computer = random.choice(choices)
    print(f"Round {round_no}: you chose {player}, computer chose {computer}.", end=" ")
    if player == computer:
        print("Draw!")
    elif wins[player] == computer:
        print("You win this round!")
        player_score += 1
    else:
        print("Computer wins this round!")
        computer_score += 1

print(f"Final score - You: {player_score}, Computer: {computer_score}")

# Sample run:
#   $ python3 02_rock_paper_scissors.py
#   Output:
#   Round 1: you chose rock, computer chose rock. Draw!
#   Round 2: you chose paper, computer chose scissors. Computer wins this round!
#   Round 3: you chose scissors, computer chose rock. Computer wins this round!
#   Final score - You: 0, Computer: 2
