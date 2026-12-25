import random
from copy import deepcopy
from board import EMPTY, SIZE, is_valid_move 
from DFS_MRV import find_mrv_cell

def fill_board(board):
    for row in range(SIZE):
        for col in range(SIZE):
            if board[row][col] == EMPTY:
                numbers = list(range(1, SIZE + 1))
                random.shuffle(numbers)
                for number in numbers:
                    if is_valid_move(board, row, col, number):
                        board[row][col] = number
                        if fill_board(board):
                            return True 
                        board[row][col] = EMPTY
                return False
    return True

def create_full_board():
    board = []
    for _ in range(SIZE):
        board.append([EMPTY] * SIZE)
    fill_board(board)
    return board                

def count_solutions(board, limit=2):
    cell, candidates = find_mrv_cell(board)
    if cell is None:
        return 1
    if not candidates:
        return 0
    row, col = cell
    solutions = 0
    for number in candidates:
        board[row][col] = number
        solutions += count_solutions(board, limit)
        board[row][col] = EMPTY
        if solutions >= limit:
            return limit
    return solutions    

def generate_puzzle(difficulty="Medium"):
    target_blanks = {
        "Easy": 35,
        "Medium": 45,
        "Hard": 55
    }
    blank_limit = target_blanks.get(difficulty, 45)
    solution = create_full_board()
    puzzle = deepcopy(solution)
    cells = []
    for row in range(SIZE):
        for col in range(SIZE):
            cells.append((row, col))
    random.shuffle(cells)
    removed_cells = 0
    for row, col in cells:
        if removed_cells >= blank_limit:
            break
        saved_number = puzzle[row][col]
        puzzle[row][col] = EMPTY
        if count_solutions(puzzle) == 1:
            removed_cells += 1
        else:
            puzzle[row][col] = saved_number
    return puzzle