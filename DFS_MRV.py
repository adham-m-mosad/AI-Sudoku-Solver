from board import EMPTY, SIZE, is_valid_move

def get_candidates(board, row, col):
    candidates = []
    for number in range(1, SIZE + 1):
        if is_valid_move(board, row, col, number):
            candidates.append(number)
    return candidates

def find_mrv_cell(board):
    best_cell = None
    best_candidates = None 
    for row in range(SIZE):
        for col in range(SIZE):
            if board[row][col] == EMPTY:
                current_candidates = get_candidates(board, row, col)
                if not current_candidates:
                    return (row, col), []
                if best_candidates is None or len(current_candidates) < len(best_candidates):
                    best_cell = (row, col) 
                    best_candidates = current_candidates 
    return best_cell, best_candidates

def solve_dfs_mrv(board):
    best_cell, best_candidates = find_mrv_cell(board)
    if best_cell is None:
        return True
    if not best_candidates:
        return False
    row, col = best_cell 
    for number in best_candidates:
        board[row][col] = number 
        if solve_dfs_mrv(board):
            return True 
        board[row][col] = EMPTY 
    return False                           