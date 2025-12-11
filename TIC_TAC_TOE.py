# projekt_2_tictactoe.py - druhý projekt do Engeto Online Python Akademie
# autor: Petr Svet
# email: petr.svet@gmail.com

def print_board(board):
    print("-------------")
    for row in board:
        print("| " + " | ".join(row) + " |")
        print("-------------")

def check(board, symbol):
    # řádky
    for row in board:
        if all(cell == symbol for cell in row):
            return True
    # sloupce
    for c in range(3):
        if all(board[r][c] == symbol for r in range(3)):
            return True
    # diagonály
    if board[0][0] == board[1][1] == board[2][2] == symbol:
        return True
    if board[0][2] == board[1][1] == board[2][0] == symbol:
        return True
    return False

def main():
    print("Welcome to Tic Tac Toe")
    print("====================================================")
    print("GAME RULES:")
    print("Each player can place one mark (X or O)")
    print("per turn on the 3x3 grid. The WINNER is")
    print("one in placing three of their marks in:")
    print("- horizontal row")
    print("- vertical row")
    print("- diagonal row")
    print("====================================================")
    print("Let's start the game")
    print("====================================================")

    board = [[" "]*3 for _ in range(3)]
    current = "X"
    moves = 0

    while True:
        print_board(board)

        move = input(f"Player {current} | Please enter your move number: ")

        if not move.isdigit() or not (1 <= int(move) <= 9):
            print("Invalid position! Enter 1–9.")
            continue

        pos = int(move)-1
        r, c = pos//3, pos%3

        if board[r][c] != " ":
            print("This position is already taken!")
            continue

        board[r][c] = current
        moves += 1

        if check(board, current):
            print_board(board)
            print(f"Congratulations, the player {current} WON!")
            break

        if moves == 9:
            print_board(board)
            print("It's a DRAW!")
            break

        current = "O" if current == "X" else "X"

if __name__ == "__main__":
    main()