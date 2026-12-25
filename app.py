import time
from copy import deepcopy
from pathlib import Path

import pandas as pd
import streamlit as st

from puzzles import PUZZLE, PUZZLE_2, HARD_PUZZLE
from generator import generate_puzzle
from DFS_only import solve_dfs
from DFS_MRV import solve_dfs_mrv
from DFS_MRV_FC import solve_dfs_mrv_fc

st.set_page_config(page_title="AI Sudoku Solver", page_icon="🧩", layout="wide")

st.title("🧩 AI Sudoku Solver")
st.write("Solve and generate Sudoku puzzles using Artificial Intelligence search algorithms.")
with st.sidebar:
    dark_mode = st.toggle("🌙 Dark Mode", value=True)

if dark_mode:
    background = "#182443"
    sidebar = "#111a33"
    text = "#fff1d6"
else:
    background = "#f3e5c3"
    sidebar = "#e7d7b8"
    text = "#192746"

empty_cell = "#fff1d6"
given_cell = "#fff1d6"
solved_cell = "#fff1d6"
given_text = "#192746"
solved_text = "#15945d"

st.markdown(
    f"""
    <style>
    .stApp {{
        background-color: {background};
        color: {text};
    }}
    [data-testid="stSidebar"] {{
        background-color: {sidebar};
    }}
    h1, h2, h3, p, label {{
        color: {text} !important;
    }}
    [data-testid="stMetricValue"] {{
        color: #15945d !important;
    }}
    [data-testid="stAlert"] p {{
    color: inherit !important;
}}
    </style>
    """,
    unsafe_allow_html=True,
)

tab1, tab2, tab3, tab4 = st.tabs([
    "🧩 Solve Puzzle",
    "🎲 Generate Puzzle",
    "📊 Compare Algorithms",
    "💻 Project Code",
])

puzzles = {
    "Ready Puzzle 1": PUZZLE,
    "Ready Puzzle 2": PUZZLE_2,
    "Hard Puzzle": HARD_PUZZLE,
}

solvers = {
    "DFS": solve_dfs,
    "DFS + MRV": solve_dfs_mrv,
    "DFS + MRV + Forward Checking": solve_dfs_mrv_fc,
}


def show_board(board, original=None):
    html = '<table style="border-collapse:collapse;margin:auto;text-align:center;font-size:22px">'

    for r, row in enumerate(board):
        html += "<tr>"

        for c, cell in enumerate(row):
            right = "3px" if c in (2, 5) else "1px"
            bottom = "3px" if r in (2, 5) else "1px"

            if cell == 0:
                background = empty_cell
                color = "#12213f"
                value = ""
            elif original is not None and original[r][c] == 0:
                background = solved_cell
                color = solved_text
                value = cell
            else:
                background = given_cell
                color = given_text
                value = cell

            html += (
                f'<td style="width:54px;height:54px;'
                f'border:1px solid #b8c2d6;'
                f'border-right:{right} solid #52658b;'
                f'border-bottom:{bottom} solid #52658b;'
                f'background:{background};color:{color};'
                f'font-weight:bold">{value}</td>'
            )

        html += "</tr>"

    html += "</table>"
    st.markdown(html, unsafe_allow_html=True)

with tab1:
    st.header("Solve a Sudoku Puzzle")

    col1, col2 = st.columns(2)

    with col1:
        puzzle_name = st.selectbox("Puzzle", list(puzzles))

    with col2:
        algorithm_name = st.selectbox("Algorithm", list(solvers), index=1)

    puzzle = puzzles[puzzle_name]

    if st.button("Solve Puzzle", type="primary"):
        board = deepcopy(puzzle)

        start = time.perf_counter()
        solved = solvers[algorithm_name](board)
        elapsed = time.perf_counter() - start

        st.session_state.solution = board if solved else None
        st.session_state.solution_puzzle = puzzle_name
        st.session_state.solving_time = elapsed

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Current Puzzle")
        show_board(puzzle)

    with col2:
        st.subheader("Solution")

        if (
            st.session_state.get("solution") is not None
            and st.session_state.get("solution_puzzle") == puzzle_name
        ):
            show_board(st.session_state.solution, original=puzzle)
            st.success("🎉 Puzzle Solved!")
            st.metric(
                "Solving Time",
                f"{st.session_state.solving_time:.4f} seconds",
            )
        else:
            st.info("Press Solve Puzzle to see the solution here.")

with tab2:
    st.header("Generate a New Puzzle")

    difficulty = st.selectbox("Difficulty", ["Easy", "Medium", "Hard"], index=1)

    if st.button("Generate Puzzle", type="primary"):
        with st.spinner("Generating puzzle..."):
            st.session_state.generated_puzzle = generate_puzzle(difficulty)
            st.session_state.generated_solution = None

    if "generated_puzzle" in st.session_state:
        generated = st.session_state.generated_puzzle

        generated_algorithm = st.selectbox(
            "Solving Algorithm",
            list(solvers),
            index=1,
            key="generated_algorithm",
        )

        if st.button("Solve Generated Puzzle", type="primary"):
            board = deepcopy(generated)

            start = time.perf_counter()
            solved = solvers[generated_algorithm](board)
            elapsed = time.perf_counter() - start

            st.session_state.generated_solution = board if solved else None
            st.session_state.generated_time = elapsed

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Generated Puzzle")
            show_board(generated)

        with col2:
            st.subheader("Solution")

            if st.session_state.get("generated_solution") is not None:
                show_board(
                    st.session_state.generated_solution,
                    original=generated,
                )
                st.success("🎉 Generated Puzzle Solved!")
                st.success(
                    f"⏱️ Solving Time: "
                    f"{st.session_state.generated_time:.4f} seconds"
                )
            else:
                st.info("Press Solve Generated Puzzle to see the solution here.")

with tab3:
    st.header("Compare Algorithms")
    st.write("Run all algorithms on the same puzzle and compare their solving time.")

    compare_puzzles = dict(puzzles)

    if "generated_puzzle" in st.session_state:
        compare_puzzles["Generated Puzzle"] = st.session_state.generated_puzzle
        compare_puzzle_name = st.selectbox(
        "Comparison Puzzle",
        list(compare_puzzles),
        index=1,
        key="compare_puzzle",
)

    if st.button("Compare Algorithms", type="primary"):
        results = []

        for name, solver in solvers.items():
            board = deepcopy(compare_puzzles[compare_puzzle_name])

            start = time.perf_counter()
            solved = solver(board)
            elapsed = time.perf_counter() - start

            results.append({
                "Algorithm": name,
                "Time (seconds)": elapsed,
                "Solved": "Yes" if solved else "No",
            })

        results_df = pd.DataFrame(results).sort_values("Time (seconds)")

        st.success(f"🏆 Fastest: {results_df.iloc[0]['Algorithm']}")
        st.dataframe(results_df, hide_index=True, width="stretch")
        st.bar_chart(results_df.set_index("Algorithm")["Time (seconds)"])                

with tab4:
    st.header("Project Code")
    st.write("Explore all files used in the project.")

    files = [
        "app.py",
        "board.py",
        "puzzles.py",
        "DFS_only.py",
        "DFS_MRV.py",
        "DFS_MRV_FC.py",
        "generator.py",
        "gui.py",
        "main.py",
    ]

    selected_file = st.selectbox("Choose a file", files)
    code = Path(selected_file).read_text(encoding="utf-8")

    st.code(code, language="python", line_numbers=True)

    st.download_button(
        f"Download {selected_file}",
        code,
        file_name=selected_file,
        mime="text/x-python",
    )
