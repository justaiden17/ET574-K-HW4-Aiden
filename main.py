"""
Name: Aiden Brown
QCC ID: 24668959
Course: ET574
Assignment: HW4 - Dice Game Simulator
"""

import random

class Die:
    def __init__(self, sides=6):
        self.sides = sides

    def roll(self):
        random.seed(None)
        return random.randint(1, self.sides)


class DiceGame:
    def __init__(self):
        self.die1 = Die()
        self.die2 = Die()

    def play_round(self):
        roll1 = self.die1.roll()
        roll2 = self.die2.roll()
        total = roll1 + roll2
        result = self.evaluate_roll(total)  # renamed here
        return roll1, roll2, total, result

    def evaluate_roll(self, total):  # renamed function
        if total in (7, 11):
            return "Win"
        elif total in (2, 3, 12):
            return "Lose"
        else:
            return "Roll Again"


def main():
    game = DiceGame()
    print("Welcome to the Dice Game!")

    while True:
        input("\nPress Enter to roll the dice...")

        die1, die2, total, result = game.play_round()

        print(f"\nYou rolled {die1} and {die2} (Total = {total})")
        print(f"Result: {result}")

        if result in ("Win", "Lose"):
            break


if __name__ == "__main__":
    main()