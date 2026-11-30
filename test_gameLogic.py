import copy
import unittest
import gameLogic as gl
import bestMove as bm

BEFORE = [
    [None, 8, 2, 2],
    [4, 2, None, 2],
    [None, None, None, None],
    [None, None, None, 2],
]
def empty_board():
    return [[None] * gl.BOARD_SIZE for _ in range(gl.BOARD_SIZE)]
def count_tiles(board):
    return sum(cell is not None for row in board for cell in row)

class TestMoves(unittest.TestCase):
    def test_move_left(self):
        self.assertEqual(gl.move_left(copy.deepcopy(BEFORE)), [
            [8, 4, None, None],
            [4, 4, None, None],
            [None, None, None, None],
            [2, None, None, None],])
    def test_move_right(self):
        self.assertEqual(gl.move_right(copy.deepcopy(BEFORE)), [
            [None, None, 8, 4],
            [None, None, 4, 4],
            [None, None, None, None],
            [None, None, None, 2],])

    def test_move_up(self):
        self.assertEqual(gl.move_up(copy.deepcopy(BEFORE)), [
            [4, 8, 2, 4],
            [None, 2, None, 2],
            [None, None, None, None],
            [None, None, None, None],])

    def test_move_down(self):
        self.assertEqual(gl.move_down(copy.deepcopy(BEFORE)), [
            [None, None, None, None],
            [None, None, None, None],
            [None, 8, None, 2],
            [4, 2, 2, 4],])

    def test_row_merges_once_per_pair(self):
        board = empty_board()
        board[0] = [2, 2, 2, 2]
        self.assertEqual(gl.move_left(board)[0], [4, 4, None, None])

    def test_odd_merge_left_and_right(self):
        board = empty_board()
        board[0] = [2, 2, 2, None]
        self.assertEqual(gl.move_left(copy.deepcopy(board))[0], [4, 2, None, None])
        self.assertEqual(gl.move_right(copy.deepcopy(board))[0], [None, None, 2, 4])

    def test_merged_tile_does_not_merge_again(self):
        board = empty_board()
        board[0] = [4, 4, 8, None]
        self.assertEqual(gl.move_left(board)[0], [8, 8, None, None])

    def test_no_change_when_nothing_can_move(self):
        board = empty_board()
        board[0] = [2, 4, 8, 16]
        self.assertEqual(gl.move_left(copy.deepcopy(board)), board)


class TestSpawn(unittest.TestCase):
    def test_spawn_adds_one_tile(self):
        board = copy.deepcopy(BEFORE)
        before = count_tiles(board)
        gl.spawn_tile(board)
        self.assertEqual(count_tiles(board), before + 1)

    def test_spawn_is_2_or_4_in_empty_cell(self):
        for _ in range(100):
            board = copy.deepcopy(BEFORE)
            gl.spawn_tile(board)
            new = [board[i][j] for i in range(4) for j in range(4)
                   if BEFORE[i][j] is None and board[i][j] is not None]
            self.assertEqual(len(new), 1)
            self.assertIn(new[0], (2, 4))

    def test_spawn_on_full_board_does_nothing(self):
        board = [[2, 4, 2, 4], [4, 2, 4, 2], [2, 4, 2, 4], [4, 2, 4, 2]]
        self.assertEqual(gl.spawn_tile(copy.deepcopy(board)), board)

    def test_generate_board(self):
        for _ in range(100):
            board = gl.generate_board()
            self.assertGreater(count_tiles(board), 0)
            for row in board:
                for cell in row:
                    self.assertIn(cell, (None, 2, 4))


class TestEndgame(unittest.TestCase):
    def test_lose(self):
        board = [[2, 4, 2, 4], [4, 2, 4, 2], [2, 4, 2, 4], [4, 2, 4, 2]]
        self.assertTrue(gl.has_lost(board))

    def test_full_board_with_merge_is_not_lost(self):
        board = [[2, 2, 4, 8], [4, 8, 16, 32], [8, 16, 32, 64], [16, 32, 64, 128]]
        self.assertFalse(gl.has_lost(board))

    def test_board_with_empty_cell_is_not_lost(self):
        self.assertFalse(gl.has_lost(copy.deepcopy(BEFORE)))

    def test_win(self):
        board = [[4, None, None, 2], [2048, None, None, None], [4, 2, None, None], [4, None, None, None]]
        self.assertTrue(gl.has_won(board))

    def test_not_won(self):
        self.assertFalse(gl.has_won(copy.deepcopy(BEFORE)))


class TestHint(unittest.TestCase):
    def test_hint_returns_a_valid_move(self):
        board = copy.deepcopy(BEFORE)
        move = bm.hint(board)
        self.assertIn(move, bm.MOVES)
        moved = copy.deepcopy(board)
        bm.MOVES[move](moved)
        self.assertNotEqual(moved, board)

    def test_hint_does_not_modify_board(self):
        board = copy.deepcopy(BEFORE)
        bm.hint(board)
        self.assertEqual(board, BEFORE)

    def test_hint_on_lost_board_is_none(self):
        board = [[2, 4, 2, 4], [4, 2, 4, 2], [2, 4, 2, 4], [4, 2, 4, 2]]
        self.assertIsNone(bm.hint(board))

    def test_hint_takes_winning_merge(self):
        board = empty_board()
        board[3] = [1024, 1024, None, None]
        self.assertIn(bm.hint(board), ("left", "right"))


if __name__ == "__main__":
    unittest.main()
