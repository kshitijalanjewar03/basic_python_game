def printBoard(xState, zState):
    positions = []

    for i in range(9):
        if xState[i]:
            positions.append('X')
        elif zState[i]:
            positions.append('0')
        else:
            positions.append(str(i))

    print(f"{positions[0]} | {positions[1]} | {positions[2]}")
    print("--|---|--")
    print(f"{positions[3]} | {positions[4]} | {positions[5]}")
    print("--|---|--")
    print(f"{positions[6]} | {positions[7]} | {positions[8]}")


def checkwin(xState, zState):
    wins = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6]
    ]

    for win in wins:
        if sum([xState[i] for i in win]) == 3:
            print("X won the match!")
            return 1

        if sum([zState[i] for i in win]) == 3:
            print("0 won the match!")
            return 0

    return -1


if __name__ == "__main__":
    xState = [0, 0, 0, 0, 0, 0, 0, 0, 0]
    zState = [0, 0, 0, 0, 0, 0, 0, 0, 0]

    turn = 1
    moves = 0

    print("Welcome to Tic Tac Toe!")

    while True:
        printBoard(xState, zState)

        if turn == 1:
            print("X's chance")
        else:
            print("0's chance")

        try:
            value = int(input("Please enter a position (0-8): "))
        except ValueError:
            print("Please enter a valid number!")
            continue

        if value < 0 or value > 8:
            print("Invalid position! Choose between 0 and 8.")
            continue

        if xState[value] == 1 or zState[value] == 1:
            print("Position already occupied! Try again.")
            continue

        if turn == 1:
            xState[value] = 1
        else:
            zState[value] = 1

        moves += 1

        cwin = checkwin(xState, zState)

        if cwin != -1:
            printBoard(xState, zState)
            print("Match over!")
            break

        if moves == 9:
            printBoard(xState, zState)
            print("Match Draw!")
            break

        turn = 1 - turn
