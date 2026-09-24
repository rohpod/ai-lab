import random

board = ['_']*9
lines = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def show():
    for r in range(0,9,3): 
        print(*board[r:r+3])

def won(p):
    return any(board[a]==board[b]==board[c]==p for a,b,c in lines)

def empty():
    return [i for i in range(9) if board[i]=='_']

def computer_move():
    for i in empty():                      # try to win
        board[i]='O'
        if won('O'): return
        board[i]='_'
    for i in empty():                      # else block human
        board[i]='X'
        if won('X'):
            board[i]='O'; return
        board[i]='_'
    board[random.choice(empty())]='O'      # else random

turn = 'X'
for _ in range(9):
    show()
    if turn == 'X':
        pos = int(input("X's move (0-8): "))
        while board[pos] != '_':
            pos = int(input("Cell taken. Choose again (0-8): "))
        board[pos] = 'X'
    else:
        computer_move()
    if won(turn):
        show(); print(turn, "wins!"); break
    turn = 'O' if turn=='X' else 'X'
else:
    print("Draw!")
