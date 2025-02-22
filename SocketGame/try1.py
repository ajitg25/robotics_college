board=[["O","O",""],["X","O","X"],["","O",""]]
flag_X=0
flag_O=0

# checking row
for i in range(len(board)):
    count_X=0
    count_O=0
    for j in range(len(board[0])):
        if(board[i][j]=="X"):
            count_X=count_X+1
        elif(board[i][j]=="O"):
            count_O=count_O+1
        
    if(count_X==3):
        flag_X=1
    if(count_O==3):
        flag_O=1

# checking column

for i in range(len(board)):
    count_X=0
    count_O=0
    for j in range(len(board[0])):
        if(board[j][i]=="X"):
            count_X=count_X+1
        elif(board[j][i]=="O"):
            count_O=count_O+1
    if(count_X==3):
        flag_X=1
    if(count_O==3):
        flag_O=1

# checking diagonal1
count_X=0
count_O=0
for i in range(3):
    if(board[i][i]=="X"):
        count_X=count_X+1
    elif(board[i][i]=="O"):
        count_O=count_O+1
    if(count_X==3):
        flag_X=1
    if(count_O==3):
        flag_O=1

# checking diagonal2
count_X=0
count_O=0
j=2
for i in range(3):
    if(board[i][j]=="X"):
        count_X=count_X+1
    elif(board[i][j]=="O"):
        count_O=count_O+1
    if(count_X==3):
        flag_X=1
    if(count_O==3):
        flag_O=1
    j=j-1


if (flag_X):
    print("X has WON")
elif (flag_O):
    print("O has WON")
else:
    print("Draw")


def checkb():
    flag_X=0
    flag_O=0

    # checking row
    for i in range(len(board)):
        count_X=0
        count_O=0
        for j in range(len(board[0])):
            if(board[i][j]=="X"):
                count_X=count_X+1
            elif(board[i][j]=="O"):
                count_O=count_O+1
            
        if(count_X==3):
            flag_X=1
        if(count_O==3):
            flag_O=1

    # checking column

    for i in range(len(board)):
        count_X=0
        count_O=0
        for j in range(len(board[0])):
            if(board[j][i]=="X"):
                count_X=count_X+1
            elif(board[j][i]=="O"):
                count_O=count_O+1
        if(count_X==3):
            flag_X=1
        if(count_O==3):
            flag_O=1

    # checking diagonal1
    count_X=0
    count_O=0
    for i in range(3):
        if(board[i][i]=="X"):
            count_X=count_X+1
        elif(board[i][i]=="O"):
            count_O=count_O+1
        if(count_X==3):
            flag_X=1
        if(count_O==3):
            flag_O=1

    # checking diagonal2
    count_X=0
    count_O=0
    j=2
    for i in range(3):
        if(board[i][j]=="X"):
            count_X=count_X+1
        elif(board[i][j]=="O"):
            count_O=count_O+1
        if(count_X==3):
            flag_X=1
        if(count_O==3):
            flag_O=1
        j=j-1


    if (flag_X):
        print("X has WON")
    elif (flag_O):
        print("O has WON")
    else:
        print("Draw")
