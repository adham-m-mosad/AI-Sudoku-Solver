import tkinter as tk
from tkinter import ttk
from copy import deepcopy
from time import perf_counter

from puzzles import PUZZLE, PUZZLE_2, HARD_PUZZLE
from generator import generate_puzzle
from board import EMPTY
from DFS_only import solve_dfs
from DFS_MRV import solve_dfs_mrv
from DFS_MRV_FC import solve_dfs_mrv_fc

BG = "#182443"
CELL = "#FFF1D6"
TEXT = "#192746"
LINE = "#52658B"
BLUE = "#4F8DF7"
GREEN = "#20B875"

root = tk.Tk()
root.title("Sudoku Game")
root.geometry("760x850")
root.minsize(700, 790)
root.configure(bg=BG)

style = ttk.Style()
style.theme_use("clam")
style.configure(
    "TCombobox",
    fieldbackground=CELL,
    background=CELL,
    foreground=TEXT,
    arrowcolor=TEXT,
    padding=5
)
root.option_add("*TCombobox*Listbox.background", CELL)
root.option_add("*TCombobox*Listbox.foreground", TEXT)
root.option_add("*TCombobox*Listbox.selectBackground", BLUE)

tk.Label(
    root, text="SUDOKU GAME",
    font=("Segoe UI", 27, "bold"), bg=BG, fg=CELL
).pack(pady=(14, 2))

tk.Label(
    root, text="Choose a puzzle, pick an algorithm, and solve it",
    font=("Segoe UI", 11), bg=BG, fg="#CBD5E1"
).pack(pady=(0, 12))

controls = tk.Frame(root, bg=BG)
controls.pack(pady=(0, 8))


def add_choice(row, label, options, default):
    tk.Label(
        controls, text=label, width=12, anchor="e",
        font=("Segoe UI", 10, "bold"), bg=BG, fg=CELL
    ).grid(row=row, column=0, padx=8, pady=4)

    choice = ttk.Combobox(
        controls, values=options, state="readonly", width=28
    )
    choice.set(default)
    choice.grid(row=row, column=1, padx=8, pady=4)
    return choice


algorithm_choice = add_choice(
    0, "Algorithm",
    ["DFS", "DFS + MRV", "DFS + MRV + Forward Checking"],
    "DFS + MRV"
)
puzzle_choice = add_choice(
    1, "Puzzle",
    ["New puzzle", "Ready puzzle 1", "Ready puzzle 2", "Hard puzzle"],
    "Ready puzzle 1"
)
difficulty_choice = add_choice(
    2, "Difficulty", ["Easy", "Medium", "Hard"], "Medium"
)

board_frame = tk.Frame(root, bg=LINE, padx=5, pady=5)
board_frame.pack(pady=8)

for i in range(9):
    board_frame.grid_rowconfigure(i, minsize=42, uniform="cells")
    board_frame.grid_columnconfigure(i, minsize=42, uniform="cells")

cells = []

for row in range(9):
    row_cells = []

    for col in range(9):
        cell = tk.Entry(
            board_frame, width=2, justify="center",
            font=("Segoe UI", 15, "bold"),
            bg=CELL, fg=TEXT,
            disabledbackground=CELL, disabledforeground=TEXT,
            insertbackground=TEXT, relief="flat", borderwidth=0
        )

        gap_x = 6 if col in (2, 5) else 2
        gap_y = 6 if row in (2, 5) else 2
        cell.grid(
            row=row, column=col, sticky="nsew",
            padx=(2, gap_x), pady=(2, gap_y), ipady=4
        )
        row_cells.append(cell)

    cells.append(row_cells)


status = tk.Label(root, text="", font=("Segoe UI", 10), bg=BG, fg="#CBD5E1")
status.pack(pady=2)


def display_board(board):
    for row in range(9):
        for col in range(9):
            cell = cells[row][col]
            cell.config(state="normal")
            cell.delete(0, tk.END)
            if board[row][col] != EMPTY:
                cell.insert(0, str(board[row][col]))
                cell.config(state="disabled")

current_puzzle = None

def load_puzzle(event=None):
    global current_puzzle
    selected = puzzle_choice.get()
    if selected == "Ready puzzle 1":
        board = deepcopy(PUZZLE)
    elif selected == "Ready puzzle 2":
        board = deepcopy(PUZZLE_2)
    elif selected == "Hard puzzle":
        board = deepcopy(HARD_PUZZLE)
    else:
        board = generate_puzzle(difficulty_choice.get())
    current_puzzle = deepcopy(board)
    display_board(board)
    status.config(text="", fg="#CBD5E1")


def new_puzzle():
    puzzle_choice.set("New puzzle")
    load_puzzle()

def reset_puzzle():
    if current_puzzle is not None:
        display_board(deepcopy(current_puzzle))
        status.config(text="", fg="#CBD5E1")

def solve_puzzle():
    board = []
    for row in range(9):
        values = []
        for col in range(9):
            value = cells[row][col].get().strip()
            if value and (not value.isdigit() or not 1 <= int(value) <= 9):
                status.config(text="Enter numbers from 1 to 9.", fg="#C2414B")
                return
            values.append(int(value) if value else EMPTY)
        board.append(values)
    solvers = {
        "DFS": solve_dfs,
        "DFS + MRV": solve_dfs_mrv,
        "DFS + MRV + Forward Checking": solve_dfs_mrv_fc
    }
    start = perf_counter()
    solved = solvers[algorithm_choice.get()](board)
    elapsed = perf_counter() - start
    if solved:
        display_board(board)
        status.config(text=f"Solved in {elapsed:.4f} seconds", fg="#48D597")
    else:
        status.config(text="This puzzle could not be solved.", fg="#F08080")

buttons = tk.Frame(root, bg=BG)
buttons.pack(pady=8)

tk.Button(
    buttons, text="New Puzzle", command=new_puzzle,
    font=("Segoe UI", 11, "bold"),
    bg=BLUE, fg="white", activebackground="#3B78DC",
    activeforeground="white", relief="flat",
    padx=18, pady=9, cursor="hand2"
).pack(side="left", padx=6)

tk.Button(
    buttons, text="Reset", command=reset_puzzle,
    font=("Segoe UI", 11, "bold"),
    bg=LINE, fg="white", activebackground="#43557A",
    activeforeground="white", relief="flat",
    padx=18, pady=9, cursor="hand2"
).pack(side="left", padx=6)

tk.Button(
    buttons, text="Solve", command=solve_puzzle,
    font=("Segoe UI", 11, "bold"),
    bg=GREEN, fg="white", activebackground="#15945D",
    activeforeground="white", relief="flat",
    padx=24, pady=9, cursor="hand2"
).pack(side="left", padx=6)


puzzle_choice.bind("<<ComboboxSelected>>", load_puzzle)
load_puzzle()
root.mainloop()