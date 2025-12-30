import random
import time
def flash_and_input(message,prompt):
    print(message,end="",flush=True)
    time.sleep(2)
    print("\r"+" "*len(message)+"\r",end="",flush=True)
    return input(prompt)
def get_difficulty():
    print("----Welcome to number guesser----")
    print("Choose level")
    print("Level-1: Easy, Number range=1-50, lives=5")
    print("Level-2: Medium, Number range=1-100, lives=7")
    print("Level-3: Hard, Number range=1-500, lives=10")
    while True:
        choice=input("Enter 1,2 or 3:")
        if choice=="1":
            return 50,5
        elif choice=="2":
            return 100,7
        elif choice=="3":
            return 500,10
get_difficulty
def play_game():
    max_num, lives=get_difficulty()
    secret_num=random.randint(1,max_num)
    attempts=0

    print(f"I'm thinking of a number between 1 and {max_num}")
    print(f"You have {lives} lives to guess it")
    while lives>0:
        try:
            guess=int(input("Enter a number:"))
            attempts+=1
            if guess==secret_num:
                 print(f"Winner! You guessed it with {lives} lives remaining and in {attempts} attempts.")
                 return
            elif guess<secret_num:
                print("Guess a greater number")
                lives-=1
            else:
                print("Guess a lower number")
                lives-=1
            
        except ValueError:
            guess=flash_and_input("Invalid number,please enter a whole number","Enter the number again:")
    print(f"Sorry! You have lost the game, the number was {secret_num}") 
        