import random
BOARD_SIZE=4
TARGET = 2048

def generate_board():
    board = [[None for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]
    cells = [(i, j) for i in range(BOARD_SIZE) for j in range(BOARD_SIZE)]
    for i, j in random.sample(cells, random.randint(2, BOARD_SIZE * 2)):
        board[i][j] = 2
    return board

def display_board(board):
    for i in range(BOARD_SIZE):
        print(board[i])
    print()

def rotate_board(board):
    board[:] = [row[::-1] for row in board[::-1]]
    return board

def transpose(board):
    board[:] = [list(col) for col in zip(*board)]
    return board

def move_left(board):
    for i in range(BOARD_SIZE):
        #first we retrieve non-zero values
        non_zero = [val for val in board[i] if val is not None]
        #next we combine values appropriately
        j=0
        merged = []
        while j <len(non_zero):
            if (j+1 < len(non_zero) and non_zero[j] == non_zero[j+1]):
                merged.append(non_zero[j]*2)
                j+=2
            else:
                merged.append(non_zero[j])
                j+=1
        #we then pad the board with None values
        while (len(merged) != BOARD_SIZE):
            merged.append(None)
        board[i] = merged
    return board

def move_right(board):
    for i in range(BOARD_SIZE):
        #first we retrieve non-zero values
        non_zero = [val for val in board[i] if val is not None]
        #next we combine values appropriately
        j=len(non_zero)-1
        merged = []
        while j >= 0:
            if (j > 0 and non_zero[j] == non_zero[j-1]):
                merged.append(non_zero[j]*2)
                j-=2
            else:
                merged.append(non_zero[j])
                j-=1
        #we then pad the board with None values
        merged.reverse()
        zeroes = [None] * (BOARD_SIZE - len(merged))
        board[i] = (zeroes+merged)
    return board

#rather than rewriting code, we can note that transposing our array and performing a left move
#then transposing again yields the same result, and keeps all logic in the move_left function
def move_up(board):
    board[:] = [list(col) for col in zip(*board)]
    move_left(board)
    board[:] = [list(col) for col in zip(*board)]
    return board

#a similar concept here, we simply flip the board and move down, which is the same as moving up
def move_down(board):
    rotate_board(board)
    move_up(board)
    rotate_board(board)
    return board

#we find out how many free tiles there are, choose a random one and add the 2/4 to it
def spawn_tile(board):
    count = 0
    for i in range(BOARD_SIZE):
            for j in range(BOARD_SIZE):
                if (board[i][j] == None):
                    count +=1
    if (count==0):
        return board
    loc = random.randint(1,count)
    for i in range(BOARD_SIZE):
        for j in range(BOARD_SIZE):
            if (board[i][j] == None):
                loc -=1
                if (loc == 0):
                    #90% chance of a 2, 10% chance of a 4
                    board[i][j] = 2 if random.random() < 0.9 else 4
                    return board
    return board

def has_won(board):
    #the user wins if there is a TARGET somewhere (2048 typically)
    return any(
        cell is not None and cell >= TARGET
        for row in board
        for cell in row)

def has_lost(board):
    for i in range(BOARD_SIZE):
        for j in range(BOARD_SIZE):
            val = board[i][j]
            if (val is None):
                return False
            if (j+1 < BOARD_SIZE and val == board[i][j + 1]):
                return False
            if (i+1 < BOARD_SIZE and val == board[i+ 1][j]):
                return False
    # the user loses if there are no free tiles and no possible up/down/left/right merges
    return True

''' implemented in ui component
def main():
    board=generate_board()
    #while there are valid moves continue
    while not(has_lost(board)):
        display_board(board)
        if has_won(board):
            print("congrats!")
            break
        if has_lost(board):
            print("unlucky!")
            break
        move = input("enter w/a/s/d or use the arrow keys to move up/left/down/right respectively: ")
        before = [row[:] for row in board]
        if (move == "w" or move == "W"):
            move_up(board)
        elif (move == "a" or move == "A"):
            move_left(board)
        elif (move == "s" or move == "S"):
            move_down(board)
        elif (move == "d" or move == "D"):
            move_right(board)
        else:
            print("incorrect input, try again")
        #only if the board changes between iterations do we spawn a random tile
        if (board!=before):
            spawn_tile(board)     
if __name__ == "__main__":
    main()
'''