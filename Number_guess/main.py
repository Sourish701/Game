import tkinter as tk
from tkinter import ttk
from functions import *

class NumberGame:

    def __init__(self, root):

        self.root = root
        self.root.title("🎮 Number Guesser")
        self.root.geometry("420x450")
        self.root.config(bg="#121212")

        self.highscore = load_highscore()

        self.title = tk.Label(
            root,
            text="NUMBER GUESSER",
            font=("Arial",22,"bold"),
            fg="cyan",
            bg="#121212"
        )
        self.title.pack(pady=15)

        self.info = tk.Label(
            root,
            text="Choose Difficulty",
            font=("Arial",12),
            fg="white",
            bg="#121212"
        )
        self.info.pack()

        self.rules = tk.Label(
            root,
            text="Easy: 1-50 | Medium: 1-100 | Hard: 1-500",
            fg="gray",
            bg="#121212"
        )
        self.rules.pack(pady=5)

        tk.Button(root,text="Easy",width=15,command=lambda:self.start(1)).pack(pady=3)
        tk.Button(root,text="Medium",width=15,command=lambda:self.start(2)).pack(pady=3)
        tk.Button(root,text="Hard",width=15,command=lambda:self.start(3)).pack(pady=3)

        self.high_label = tk.Label(
            root,
            text=f"🏆 High Score: {self.highscore}",
            fg="gold",
            bg="#121212"
        )
        self.high_label.pack(pady=10)


    def start(self, level):

        self.max_num, self.lives = get_difficulty(level)
        self.secret, self.attempts = start_game(self.max_num)

        self.info.config(text=f"Guess a number between 1 and {self.max_num}")

        self.entry = tk.Entry(self.root, font=("Arial",14))
        self.entry.pack(pady=10)
        self.entry.focus()

        self.guess_btn = tk.Button(self.root,text="Guess",command=self.play)
        self.guess_btn.pack()

        self.root.bind("<Return>", lambda event: self.play())

        self.status = tk.Label(
            self.root,
            text=f"Lives: {self.lives}   Attempts: {self.attempts}",
            fg="yellow",
            bg="#121212"
        )
        self.status.pack(pady=10)

        self.progress = ttk.Progressbar(
            self.root,
            orient="horizontal",
            length=200,
            mode="determinate"
        )
        self.progress.pack()

        self.progress["maximum"] = self.lives
        self.progress["value"] = self.lives

        self.result = tk.Label(
            self.root,
            text="",
            font=("Arial",12),
            fg="white",
            bg="#121212"
        )
        self.result.pack(pady=15)

        # Restart button (always visible but disabled initially)
        self.restart_btn = tk.Button(
            self.root,
            text="Restart Game",
            command=self.restart
        )
        self.restart_btn.pack(pady=10)
        self.restart_btn.config(state="disabled")


    def play(self):

        try:
            guess = int(self.entry.get())

            if guess < 1 or guess > self.max_num:
                self.result.config(
                    text=f"Enter number between 1 and {self.max_num}",
                    fg="red"
                )
                return

            result, self.lives, self.attempts = check_guess(
                guess,
                self.secret,
                self.lives,
                self.attempts
            )

            if result == "win":

                score = calculate_score(self.lives)
                save_highscore(score)

                self.result.config(
                    text=f"🏆 You Win!\nAttempts: {self.attempts}\nScore: {score}",
                    fg="lightgreen"
                )

                self.guess_btn.config(state="disabled")
                self.restart_btn.config(state="normal")

            elif result == "greater":
                self.result.config(text="⬆ Guess a greater number", fg="orange")

            elif result == "lower":
                self.result.config(text="⬇ Guess a lower number", fg="orange")

            self.status.config(
                text=f"Lives: {self.lives}   Attempts: {self.attempts}"
            )

            self.progress["value"] = self.lives

            if self.lives == 0:

                self.result.config(
                    text=f"💀 Game Over!\nNumber was {self.secret}",
                    fg="red"
                )

                self.guess_btn.config(state="disabled")
                self.restart_btn.config(state="normal")

        except ValueError:
            self.result.config(text="Enter a valid number!", fg="red")


    def restart(self):

        for widget in self.root.winfo_children():
            widget.destroy()

        self.__init__(self.root)


root = tk.Tk()
game = NumberGame(root)
root.mainloop()