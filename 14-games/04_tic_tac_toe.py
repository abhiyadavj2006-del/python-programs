# 04_tic_tac_toe.py
# Topic: Games - tic-tac-toe on a 3x3 board
# This program plays a fixed game of tic-tac-toe: a list of
# moves is played in order, the board is printed, and the winner
# is announced. X wins on the main diagonal.

def print_board(board):
    """Print the 3x3 board with | and --- separators."""
    for i, row in enumerate(board):
        print(" | ".join(cell if cell else " " for cell in row))
        if i < 2:
            print("---------")


def winner(board):
    """Return 'X' or 'O' if either has three in a row, else None."""
    lines = (
        board[0], board[1], board[2],  # rows
        [board[0][0], board[1][0], board[2][0]],  # columns
        [board[0][1], board[1][1], board[2][1]],
        [board[0][2], board[1][2], board[2][2]],
        [board[0][0], board[1][1], board[2][2]],  # diagonals
        [board[0][2], board[1][1], board[2][0]],
    )
    for line in lines:
        if line[0] and line[0] == line[1] == line[2]:
            return line[0]
    return None


board = [["", "", ""], ["", "", ""], ["", "", ""]]
moves = [("X", 0, 0), ("O", 0, 1), ("X", 1, 1), ("O", 0, 2), ("X", 2, 2)]  # change these to try your own game

for player, row, col in moves:
    board[row][col] = player

print("Final board:")
print_board(board)
print("Winner:", winner(board))

# Sample run:
#   $ python3 04_tic_tac_toe.py
#   Output:
#   Final board:
#   X | O | O
#   ---------
#     | X |
#   ---------
#     |   | X
#   Winner: X
