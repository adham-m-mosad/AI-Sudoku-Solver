# 🧩 AI Sudoku Solver

An interactive Sudoku solver and generator built with Python and Streamlit. The project compares three Artificial Intelligence search strategies and shows how heuristics affect solving time.

## 🌐 Live Demo

Try the app here: https://ai-sudoku-solver-adham.streamlit.app

## ✨ Features

- Solve ready-made Sudoku puzzles.
- Generate new puzzles with Easy, Medium, and Hard difficulty levels.
- Compare DFS, DFS + MRV, and DFS + MRV + Forward Checking.
- View the puzzle and its solution side by side.
- Switch between dark and light modes.
- Explore and download the complete project code from the app.

## 🧠 Algorithms

- **DFS with Backtracking:** tries values one by one and backtracks when a conflict appears.
- **DFS + MRV:** chooses the empty cell with the fewest possible values first.
- **DFS + MRV + Forward Checking:** also checks that every remaining empty cell still has at least one possible value.

## 🛠️ Technologies

- Python
- Streamlit
- Pandas
- Tkinter

## ▶️ Run Locally

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the Streamlit app:

```bash
streamlit run app.py
```

Run the original desktop interface:

```bash
python gui.py
```

📁 Project Files

app.py — Streamlit web application.

gui.py — Original Tkinter desktop interface.

board.py — Sudoku board rules and validation.

puzzles.py — Ready-made puzzles.

generator.py — Puzzle generation with a unique solution.

DFS_only.py — DFS with Backtracking.

DFS_MRV.py — DFS with the MRV heuristic.

DFS_MRV_FC.py — DFS with MRV and Forward Checking.

main.py — Terminal tests and algorithm comparison.
