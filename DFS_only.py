from board import EMPTY, SIZE, is_valid_move

def solve_dfs(board):
    for row in range(SIZE):
        for col in range(SIZE):
            if board[row][col] == EMPTY:
                for number in range(1, SIZE + 1):
                    if is_valid_move(board, row, col, number):
                        board[row][col] = number 
                        if solve_dfs(board):
                            return True 
                        board[row][col] = EMPTY
                return False
    return True                