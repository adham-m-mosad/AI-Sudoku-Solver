import time
from copy import deepcopy

from board import print_board
from DFS_MRV import solve_dfs_mrv
from DFS_MRV_FC import solve_dfs_mrv_fc
from DFS_only import solve_dfs
from generator import count_solutions, generate_puzzle
from puzzles import HARD_PUZZLE, PUZZLE_2

SOLVERS = [
    ("DFS", solve_dfs),
    ("DFS + MRV", solve_dfs_mrv),
    ("DFS + MRV + Forward Checking", solve_dfs_mrv_fc),
]

# Run a solver several times and return the average solving time 

def measure_average_time(solver, puzzle, runs=5):
    total_time = 0
    for _ in range(runs):
        trial_board = deepcopy(puzzle)
        start_time = time.perf_counter()
        solver(trial_board)
        total_time += time.perf_counter() - start_time

    return total_time / runs

# Compare the three algorithms on the same puzzle

def compare_algorithms():
    print("=== Algorithm comparison on Ready puzzle 2 ===")
    for name, solver in SOLVERS:
        average_time = measure_average_time(solver, PUZZLE_2)
        print(f"{name}: average time = {average_time:.6f} seconds")

# Generate a puzzle, check its number of solutions, and solve it

def test_generated_puzzle():
    print("\n=== Generated puzzle test ===")

    puzzle = generate_puzzle()
    print("Generated puzzle:")
    print_board(puzzle)
    print("Number of solutions:", count_solutions(puzzle))

    solved_board = deepcopy(puzzle)
    solved = solve_dfs_mrv(solved_board)
    print("Solved:", solved)
    print_board(solved_board)        

# Check and solve the hard puzzle

def test_hard_puzzle():
    print("\n=== Hard puzzle test ===")

    hard_board = deepcopy(HARD_PUZZLE)
    print("Hard puzzle:")
    print_board(hard_board)
    print("Number of solutions:", count_solutions(hard_board))

    solved = solve_dfs_mrv(hard_board)
    print("Solved:", solved)
    print_board(hard_board)

compare_algorithms()
test_generated_puzzle()
test_hard_puzzle()