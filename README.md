A terminal-based 2048 game made using python, with the rich library used as a UI wrapper.
The hint/AI move feature logic resides in bestMove.py and uses Expectiminimax, with the heuristic used for board evaluation being based on a Snake pattern, which encourages good boards patterns in a simple manner

To run, install the dependencies with pip install rich readchar, then run python gameDriver.py
Use WASD or the arrow keys to move, H for a hint, R to reset and Q to quit.
To run the tests, use python -m unittest test_gameLogic.py

Assumptions: we spawn anywhere from 2 - (BOARD_SIZE * 2) 2's initially, a new tile only spawns after a move that changes the board, the game is won once any tile reaches 2048, and the AI runs fully offline so no credentials are needed.


