import tkinter as tk
import random

def play(user_choice):
    choices = ["Rock", "Paper", "Scissors"]
    computer_choice = random.choice(choices)

    if user_choice == computer_choice:
        result.set(f"Computer chose {computer_choice}. It's a Tie!")
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        result.set(f"Computer chose {computer_choice}. You Win!")
    else:
        result.set(f"Computer chose {computer_choice}. You Lose!")

root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("350x250")

tk.Label(root, text="Choose Rock, Paper, or Scissors:", font=("Arial", 12)).pack(pady=10)

tk.Button(root, text="Rock", width=12, command=lambda: play("Rock")).pack(pady=5)
tk.Button(root, text="Paper", width=12, command=lambda: play("Paper")).pack(pady=5)
tk.Button(root, text="Scissors", width=12, command=lambda: play("Scissors")).pack(pady=5)

result = tk.StringVar()
tk.Label(root, textvariable=result, font=("Arial", 12), fg="blue").pack(pady=20)

root.mainloop()
