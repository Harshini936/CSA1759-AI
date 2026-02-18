# Tic Tac Toe

b = [" "]*9

def show():
    print(b[0],"|",b[1],"|",b[2])
    print("--+--+--")
    print(b[3],"|",b[4],"|",b[5])
    print("--+--+--")
    print(b[6],"|",b[7],"|",b[8])

def win(p):
    w = [(0,1,2),(3,4,5),(6,7,8),
         (0,3,6),(1,4,7),(2,5,8),
         (0,4,8),(2,4,6)]
    return any(b[x]==b[y]==b[z]==p for x,y,z in w)

p = "X"
for i in range(9):
    show()
    m = int(input("Enter position (1-9): ")) - 1
    if b[m] == " ":
        b[m] = p
        if win(p):
            show()
            print("Player",p,"wins")
            break
        p = "O" if p=="X" else "X"
    else:
        print("Invalid move")
else:
    show()
    print("Draw")
