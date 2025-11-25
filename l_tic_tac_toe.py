RED = "\033[91m"
BLUE = "\033[94m"
RESET = "\033[0m"

board = [" " for _ in range(9)]

current_player = "X"

while True:
    for i in range(3):
        row = board[i*3:(i+1)*3]
        display_row = [
            RED + cell + RESET if cell == "X" else
            BLUE + cell + RESET if cell == "O" else cell
            for cell in row
        ]
        print(" | ".join(display_row))
        if i < 2:
            print("--+---+--")

    try:
        move = int(
            input(f"Player {current_player} enter your move (1-9): ")) - 1

        if move < 0 or move > 8:
            print("Invalid move. Try again.")
            continue

        if board[move] != " ":
            print("Spot is taken")
            continue

        board[move] = current_player

        winning_positions = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],
            [0, 3, 6], [1, 4, 7], [2, 5, 8],
            [0, 4, 8], [2, 4, 6]
        ]
        for combo in winning_positions:
            if all(board[pos] == current_player for pos in combo):

                for i in range(3):
                    row = board[i*3:(i+1)*3]
                    display_row = [
                        RED + cell + RESET if cell == "X" else
                        BLUE + cell + RESET if cell == "0" else
                        cell for cell in row
                    ]
                    print(" | ".join(display_row))
                    if i < 2:
                        print("---+---+---")
                print(f"Player {current_player} wins!")
                exit()

        if all(cell != " " for cell in board):
            print("It's a tie!")
            exit()

        current_player = "O" if current_player == "X" else "X"

    except ValueError:
        print("Invalid input! Try again.")
