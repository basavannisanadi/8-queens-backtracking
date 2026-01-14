# 8 Queens Problem using Backtracking
# Author: You
# Description: Places 8 queens on a chessboard so that no two attack each other


def is_safe(board, current_row, column):
    """
    Check if placing a queen at (current_row, column) is safe
    """
    for previous_row in range(current_row):
        # Same column check
        if board[previous_row] == column:
            return False

        # Diagonal check
        if abs(board[previous_row] - column) == abs(previous_row - current_row):
            return False

    return True


def solve_queens(board, row):
    """
    Solve the 8 queens problem using backtracking
    """
    if row == 8:
        return True  # All queens placed successfully

    for col in range(8):
        if is_safe(board, row, col):
            board[row] = col

            if solve_queens(board, row + 1):
                return True

            # Backtrack
            board[row] = -1

    return False


def print_board(board):
    """
    Print the chessboard in a beautiful format
    """
    print("\n   0 1 2 3 4 5 6 7")
    print("  -----------------")
    for row in range(8):
        print(f"{row} |", end=" ")
        for col in range(8):
            if board[row] == col:
                print("♛", end=" ")
            else:
                print("·", end=" ")
        print()


def print_positions(board):
    """
    Print queen positions clearly
    """
    print("\nQueen positions (row → column):")
    for row, col in enumerate(board):
        print(f"Row {row} → Column {col}")


# MAIN EXECUTION
if __name__ == "__main__":
    board = [-1] * 8

    if solve_queens(board, 0):
        print("\n♛ 8 Queens Solution Found!")
        print_board(board)
        print_positions(board)
    else:
        print("No solution found")
