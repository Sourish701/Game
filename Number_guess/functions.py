import random
import os

def get_difficulty(choice):

    if choice == 1:
        return 50, 5
    elif choice == 2:
        return 100, 7
    elif choice == 3:
        return 500, 10


def start_game(max_num):
    secret_num = random.randint(1, max_num)
    attempts = 0
    return secret_num, attempts


def check_guess(guess, secret_num, lives, attempts):

    attempts += 1

    if guess == secret_num:
        return "win", lives, attempts

    elif guess < secret_num:
        lives -= 1
        return "greater", lives, attempts

    else:
        lives -= 1
        return "lower", lives, attempts


def calculate_score(lives):
    return lives * 10


def load_highscore():
    if not os.path.exists("highscore.txt"):
        return 0

    with open("highscore.txt", "r") as f:
        return int(f.read())


def save_highscore(score):
    high = load_highscore()

    if score > high:
        with open("highscore.txt", "w") as f:
            f.write(str(score))