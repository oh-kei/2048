import copy
from gameLogic import (
    BOARD_SIZE,
    has_lost,
    has_won,
    move_down,
    move_left,
    move_right,
    move_up,
)
MOVES = {
    "up": move_up,
    "down": move_down,
    "left": move_left,
    "right": move_right,
}

MAX_DEPTH = 4
IDEAL_BOARD = [[1,2,4,8],
               [128,64,32,16],
               [256,512,1024,2048],
               [32768,16384,8192,4096]]
#used to calculate how good our current board state is
#this is only a heuristic, but tries to encourage good 'game patterns'
#we prioritise a snake pattern, as this allows for the largest tile to be in a corner, 
# and the rest of the board to be filled in a way that allows for easy merges
def evaluate(board):
    score =0
    empty_tiles=0
    for i in range(BOARD_SIZE):
        for j in range(BOARD_SIZE):
            val=board[i][j]
            if val is None:
                empty_tiles +=1
                continue
            score += val * IDEAL_BOARD[i][j]
    #we also add a small bonus for empty tiles.
    score += empty_tiles * 5000
    return score

#we search through all game trees(ie places where 2/4 can appear), calculate the heuristic score 
#for each and use the weighted average to find our best move
def expectiMiniMax(board,depth,is_player_turn):
    if has_won(board):
        return 10_000_000_000.0 + depth * 100_000_000.0
    if has_lost(board):
        return -10_000_000_000.0
    if depth == 0:
        return evaluate(board)
    if is_player_turn:
        best_score = float("-inf")
        #loop through l/r/u/d
        for move_fn in MOVES.values():
            next_board = copy.deepcopy(board)
            move_fn(next_board)
            #so long as we changed something
            if next_board != board:
                #evaluate at the next depth, changing from player->chance node
                val = expectiMiniMax(next_board, depth - 1, False)
                #choose the best score
                if val > best_score:
                    best_score = val
        return best_score if best_score != float("-inf") else -10_000_000_000.0
    empty_cells = [(i, j)
        for i in range(BOARD_SIZE)
        for j in range(BOARD_SIZE)
        if board[i][j] is None
    ]
    #no empty cells means no new tile can spawn
    if not empty_cells:
        return expectiMiniMax(board, depth - 1, True)
    expected_score = 0.0
    cell_prob = 1.0 / len(empty_cells) 
    #loops through all empty spots, and possible tiles - 2/4 with 0.9/0.1 prob
    for i, j in empty_cells:
        for tile_val, tile_prob in ((2, 0.9), (4, 0.1)):
            next_board = copy.deepcopy(board)
            #new board created with 2/4 added
            next_board[i][j] = tile_val
            #weighted average using probability of cell and tile * score
            expected_score += cell_prob * tile_prob * expectiMiniMax(next_board, depth - 1, True)

    return expected_score

def hint(board):
    best_move = None
    best_score = float("-inf")
    for direction, move_fn in MOVES.items():
        candidate = copy.deepcopy(board)
        move_fn(candidate)
        if candidate == board:
            continue

        score = expectiMiniMax(candidate, MAX_DEPTH - 1, False)
        if score > best_score:
            best_score = score
            best_move = direction

    return best_move