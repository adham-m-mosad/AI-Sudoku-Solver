from board import EMPTY, SIZE, is_valid_move 
from DFS_MRV import get_candidates, find_mrv_cell

def forward_check(board):
    for row in range(SIZE):
        for col in range(SIZE):
            if board[row][col] == EMPTY:
                if not get_candidates(board, row, col):
                    return False
    return True 

def solve_dfs_mrv_fc(board):
    best_cell, best_candidates = find_mrv_cell(board)
    if best_cell is None:
        return True 
    if not best_candidates:
        return False         
    row, col = best_cell
    for number in best_candidates:
        board[row][col] = number 
        if forward_check(board) and solve_dfs_mrv_fc(board):
            return True
        board[row][col] = EMPTY
    return False    