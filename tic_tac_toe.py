board = [" "] * 9

def show():
    print(board[0], board[1], board[2])
    print(board[3], board[4], board[5])
    print(board[6], board[7], board[8])

def win(p):
    wins = [[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]]
    return any(board[a] == board[b] == board[c] == p for a, b, c in wins)

def ai():
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            if win("O"):
                return
            board[i] = " "
    for i in range(9):
        if board[i] == " ":
            board[i] = "X"
            if win("X"):
                board[i] = "O"
                return
            board[i] = " "
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            return

while True:
    show()
    m = int(input("Enter 1-9: ")) - 1
    if board[m] == " ":
        board[m] = "X"

    if win("X"):
        show()
        print("You win")
        break

    if " " not in board:
        show()
        print("Draw")
        break

    ai()

    if win("O"):
        show()
        print("Computer wins")
        break

    if " " not in board:
        show()
        print("Draw")
        break