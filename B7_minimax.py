
# Assignment 7: Game Playing Agent - Minimax Algorithm

def minimax(board, is_max):
    if "X" in board and board.count("X") == 3:
        return 1

    if "O" in board and board.count("O") == 3:
        return -1

    if " " not in board:
        return 0

    if is_max:
        best = float('-inf')

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                best = max(best, minimax(board, False))
                board[i] = " "

        return best

    else:
        best = float('inf')

        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                best = min(best, minimax(board, True))
                board[i] = " "

        return best


def print_board(board):
    for i in range(0, 9, 3):
        print(board[i:i+3])


board = [" "] * 9

while True:
    print_board(board)

    pos = int(input("Enter your position (1-9): ")) - 1

    if pos < 0 or pos >= 9 or board[pos] != " ":
        print("Invalid position!")
        continue

    board[pos] = "O"

    if minimax(board, True) == -1:
        print("You Win!")
        break

    if " " not in board:
        print("Draw!")
        break

    best_score = float('-inf')
    best_move = -1

    for i in range(9):
        if board[i] == " ":
            board[i] = "X"
            score = minimax(board, False)
            board[i] = " "

            if score > best_score:
                best_score = score
                best_move = i

    board[best_move] = "X"

    if minimax(board, False) == 1:
        print_board(board)
        print("Computer Wins!")
        break

    if " " not in board:
        print_board(board)
        print("Draw!")
        break
