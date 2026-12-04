import tkinter as tk
from tkinter import messagebox

# Main window
root = tk.Tk()
root.title("Tic Tac Toe")
root.geometry("500x500")
root.resizable(False, False)
root.configure(bg="#f0f0f0")

# Game variables
current_player = "X"
buttons = []
game_over = False

# Check winner
def check_winner():
    winning_combinations = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]

    for a, b, c in winning_combinations:
        if (buttons[a]["text"] == buttons[b]["text"]
                == buttons[c]["text"] != ""):
            buttons[a].config(bg="lightgreen")
            buttons[b].config(bg="lightgreen")
            buttons[c].config(bg="lightgreen")
            return True

    return False


# Handle button click
def button_click(index):
    global current_player, game_over

    if game_over or buttons[index]["text"] != "":
        return

    buttons[index].config(
        text=current_player,
        fg="blue" if current_player == "X" else "red"
    )

    if check_winner():
        game_over = True
        status_label.config(text=f"Player {current_player} wins!")
        messagebox.showinfo("Game Over", f"Player {current_player} wins!")
        return

    # Check draw
    if all(button["text"] != "" for button in buttons):
        game_over = True
        status_label.config(text="It's a Draw!")
        messagebox.showinfo("Game Over", "It's a Draw!")
        return

    # Switch player
    current_player = "O" if current_player == "X" else "X"
    status_label.config(text=f"Player {current_player}'s Turn")


# Restart game
def restart_game():
    global current_player, game_over

    current_player = "X"
    game_over = False

    for button in buttons:
        button.config(text="", bg="white")

    status_label.config(text="Player X's Turn")


# Heading
heading = tk.Label(
    root,
    text="TIC TAC TOE",
    font=("Arial", 22, "bold"),
    bg="#f0f0f0"
)
heading.pack(pady=15)

# Status label
status_label = tk.Label(
    root,
    text="Player X's Turn",
    font=("Arial", 14),
    bg="#f0f0f0"
)
status_label.pack(pady=10)

# Game board
board_frame = tk.Frame(root, bg="#333333")
board_frame.pack(pady=10)

for i in range(9):
    button = tk.Button(
        board_frame,
        text="",
        font=("Arial", 25, "bold"),
        width=4,
        height=2,
        bg="white",
        command=lambda index=i: button_click(index)
    )

    button.grid(
        row=i // 3,
        column=i % 3,
        padx=3,
        pady=3
    )

    buttons.append(button)

# Restart button
restart_button = tk.Button(
    root,
    text="Restart Game",
    font=("Arial", 12, "bold"),
    bg="#4CAF50",
    fg="white",
    command=restart_game
)
restart_button.pack(pady=20)

# Start application
root.mainloop()

