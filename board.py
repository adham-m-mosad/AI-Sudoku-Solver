SIZE = 9
BOX_SIZE = 3 
EMPTY = 0 

def print_board(board):
    for row_index, row in enumerate(board):
        if row_index > 0 and row_index % BOX_SIZE == 0:
            print("------*------*------")
        for col_index, number in enumerate(row):
                if number == EMPTY:
                    print(".", end=" ")
                else:
                    print(number, end=" ")   
                if col_index < SIZE - 1 and (col_index + 1) % BOX_SIZE == 0:
                     print("|", end=" ")    
        print()             

def is_valid_move(board, row, col, number):
     if row < 0 or row >= SIZE or col < 0 or col >= SIZE:
          return False
     if number < 1 or number > SIZE:
          return False 
     if number in board[row]:
          return False
     if board[row][col] != EMPTY:
          return False
     for row_index in range(SIZE):
          if board[row_index][col] == number:
               return False
     box_start_row = (row // BOX_SIZE) * BOX_SIZE
     box_start_col = (col // BOX_SIZE) * BOX_SIZE    
     for box_row in range(box_start_row, box_start_row + BOX_SIZE):
          for box_col in range(box_start_col, box_start_col + BOX_SIZE):
               if board[box_row][box_col] == number:
                    return False
     return True