from functions import get_difficulty
from functions import play_game

if __name__ == "__main__":
    while True:
        play_game()
        play_again = input("\nPlay again? (y/n): ").lower()
        if play_again != 'y':
            print("Thanks for playing!")
            break

