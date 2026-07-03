import random

print("Welcome to Tic Tac Toe!")

board = [" " for _ in range(9)]


def print_board():
    print(f"[{board[0]}|{board[1]}|{board[2]}]")
    print("_|_|_")
    print(f"[{board[3]}|{board[4]}|{board[5]}]")
    print("_|_|_")
    print(f"[{board[6]}|{board[7]}|{board[8]}]")



def winorlose(board, player):

    x = [
        [0,1,2],
        [3,4,5],
        [6,7,8],
        [0,4,8],
        [2,4,6],
        [0,3,6],
        [1,4,7],
        [2,5,8]
    ]

    for i,j,k in x:
        if board[i] == board[j] == board[k] == player:
            return True

    if " " not in board:
        return "draw"

    return False





def minimax(board, depth, maximizing, alpha):


    if winorlose(board,"O"):
        return 1


    if winorlose(board,"X"):
        return -1


    if winorlose(board,"draw"):
        return 0



    if maximizing:

        
        best_score = -999


        for i in range(9):

            if board[i] == " ":

                board[i] = "O"


                score = minimax(
                    board,
                    depth+1,
                    False,
                    alpha
                )


                board[i] = " "


                best_score = max(best_score, score)


                
                alpha = max(alpha, best_score)


                
                if alpha >= 1:
                    break



        return best_score



    else:

        
        best_score = 999


        for i in range(9):

            if board[i] == " ":

                board[i] = "X"


                score = minimax(
                    board,
                    depth+1,
                    True,
                    alpha
                )


                board[i] = " "


                best_score = min(best_score, score)


                
                alpha = min(alpha, best_score)


                
                if alpha <= -1:
                    break



        return best_score




def computermove(board):

    best_score = -999
    move = None


    for i in range(9):

        if board[i] == " ":

            board[i] = "O"


            score = minimax(
                board,
                0,
                False,
                -999
            )


            board[i] = " "


            if score > best_score:

                best_score = score
                move = i


    board[move] = "O"




def tictactoe(board):

    player = "X"
    computer = "O"


    while True:

        print_board()


        move = int(input("Enter position (0-8): "))


        if move < 0 or move > 8 or board[move] != " ":

            print("Invalid move")
            continue



        board[move] = player



        if winorlose(board,player):

            print_board()
            print("You win!")
            break


        if winorlose(board,"draw"):

            print_board()
            print("Draw!")
            break



        print("Computer thinking...")

        computermove(board)



        if winorlose(board,computer):

            print_board()
            print("Computer wins!")
            break


        if winorlose(board,"draw"):

            print_board()
            print("Draw!")
            break




tictactoe(board)