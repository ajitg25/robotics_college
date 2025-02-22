def updateUsingMath(x):      #Karthik

    row = (int(x)-1) // 3
    column = (int(x)-1) % 3

    print(row, column)
    
    # if(board[int(x) == ""]):
    #     board[row][column] = "O"
    # else:
    #     msg = "The position is reserved. Select a different position"
    #     print(msg)
    #     x = input("Enter your position [1 to 9] : ")


while True:
    x = input("Enter: ")
    updateUsingMath(x)
    