import numpy as np
board=[["","",""],["","",""],["","",""]] 



def upd(data,pos,board):
    b = np.array(board)
    b = b.reshape(1,9)
    if(b[0][pos] != ""):
        print("Illegal Move")
        
    else:
         b[0][pos] = data
    b = b.reshape(3,3)
    board = b
    return board




while True:

    x = int(input("Enter: "))
    board = upd("X",x-1,board)
    print(board)

 