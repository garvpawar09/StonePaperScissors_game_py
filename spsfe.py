import tkinter as tk
import random as rd 

#game function
def play(player):
    choices = ["stone","paper","scissors"]
    computer = rd.choice(choices)

    if player == computer:
        result = "It's a Draw "
     
    elif player == "stone" and computer == "scissors" or\
         player == "paper" and computer == "stone" or\
         player == "scissors" and computer == "paper" :
        result = "You Win :) \nYEAHHHHHHHHHHHHHHHHHHHHHHH"

    else :  
        result = "Computer Wins!!!!! :( "

    player_label.config(text=f"You chose : {player.capitalize()}")
    comp_label.config(text=f"Computer chose : {computer.capitalize()}")
    result_label.config(text =  result)

#display window
windows = tk.Tk()
windows.title("STONE PAPER SCISSORS")
windows.geometry("1000x650")
windows.configure(bg ="black")

#game heading 
game = tk.Label(windows , text ="STONE PAPER SCISSORS", font=("Arial",50,"bold"), fg="grey", bg="black")
game.pack(pady=20)

#instruction to the user 
Your_move = tk.Label(windows, text="Choose Your Move", font=("Arial",30), fg= "white",bg = "black")
Your_move.pack(pady=20)

#frame for buttons
buttons = tk.Frame(windows, bg ="black")
buttons.pack(pady=20)

stone = tk.Button(buttons, text = "Stone", font=("Georgia",15), width= 10, fg = "blue", command = lambda : play("stone"))
stone.grid(row=0, column=0, padx=10)

paper = tk.Button(buttons, text = "Paper", font=("Georgia",15), width= 10, fg = "blue", command = lambda : play("paper"))
paper.grid(row=0, column=1, padx=10)

scissors = tk.Button(buttons, text = "Scissors", font=("Georgia",15), width= 10, fg = "blue", command = lambda : play("scissors"))
scissors.grid(row=0, column=2, padx=10)

#user choice 
player_label= tk.Label(windows, text="", font=("Arial",20), fg="lightgreen", bg="black")
player_label.pack(pady=20)

#computer choice
comp_label = tk.Label(windows, text="", font=("Arial",20),fg ="red",bg= "black")
comp_label.pack(pady=10)

#final result
result_label = tk.Label(windows, text="", font=("Arial",30,"bold"),fg="gold",bg="black")
result_label.pack(pady=10)

windows.mainloop()
