#!/usr/bin/env python3
"""Rock, paper, scissors against the computer."""

import random


def winner(player, computer):
    # decide the result
    if player == computer:
        return "Draw"
    rules = [("rock", "scissors"), ("paper", "rock"), ("scissors", "paper")]
    for win, lose in rules:
        if player == win and computer == lose:
            return "You win"
    return "Computer wins"


def main():
    # simple exmaple round
    options = ["rock", "paper", "scissors"]
    player = random.choice(options)
    computer = random.choice(options)
    print("You:", player)
    print("Computer:", computer)
    print("Result:", winner(player, computer))


if __name__ == "__main__":
    main()
