# 2048
A terminal-based 2048 game made using python, with the rich library used for terminal rendering
## installation / testing
To run, install the dependencies with pip install rich readchar, then run python gameDriver.py\
To run the tests, use python -m unittest test_gameLogic.py
## playing
Use WASD or the arrow keys to move, H for an AI Suggestion, which makes the best move for you, and tells you which move it made, R to reset and Q to quit. 
## architecture
gameLogic.py manages board state, tile movement, merging, and spawn rules.\
gameDriver.py handles terminal input, and rich UI rendering.\
bestMove.py contains hint/AI move feature logic, using Expectiminimax, with the heuristic used for board evaluation being based on a Snake pattern, which encourages good boards patterns in a simple manner. The model is also offline, meaning no credentials are needed.\
Change MAX_DEPTH to 5 for a higher accuracy, but slower AI suggestion. With testing it increased accuracy from 70% winrate to 100%, but avg time per move from 0.006s->0.36s
## assumptions
Assumptions: we spawn anywhere from 2 - (BOARD_SIZE * 2) 2's initially, a new tile only spawns after a move that changes the board, the game is won once any tile reaches 2048.\
The AI move makes the move for you, rather than just suggesting it. This is so players can more easily get out of sticky situations, by simply holding down H.