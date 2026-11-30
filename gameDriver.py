import readchar
from rich.console import Console, Group
from rich.live import Live
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

import gameLogic as gl
import bestMove as bm

console = Console()

TILE_STYLES = {
    None: ("dim", "."),
    2: ("bold white on grey15", "2"),
    4: ("bold white on grey30", "4"),
    8: ("bold white on grey37", "8"),
    16: ("bold black on wheat1", "16"),
    32: ("bold white on dark_orange", "32"),
    64: ("bold white on orange_red1", "64"),
    128: ("bold white on dodger_blue2", "128"),
    256: ("bold white on purple3", "256"),
    512: ("bold white on magenta2", "512"),
    1024: ("bold black on gold1", "1024"),
    2048: ("bold black on bright_cyan", "2048"),
}


def render_board(board, status=None):
    table = Table(show_header=False, box=None, padding=(0, 1))
    for _ in range(gl.BOARD_SIZE):
        table.add_column(justify="center", width=7)

    for row in board:
        cells = []
        for val in row:
            style, label = TILE_STYLES.get(val, ("bold white on purple", str(val)))
            cells.append(Text(f"\n{label}\n", style=style))
        table.add_row(*cells)

    return Group(
        Text(status if status else " "),
        Panel(table, title="2048", expand=False),
        Text("WASD/Arrows: Move"),
        Text("H: AI Suggestion | R: Reset | Q: Quit"),
    )


def main():
    board = gl.generate_board()
    status = None

    with Live(render_board(board, status=status), console=console, auto_refresh=False) as live:
        while True:
            live.update(render_board(board, status=status), refresh=True)
            status = None

            if gl.has_won(board):
                console.print("[bold green]Congrats![/bold green]")
                break
            if gl.has_lost(board):
                console.print("[bold red]Unlucky... no moves left.[/bold red]")
                break

            key = readchar.readkey()
            if key in ("q", "Q"):
                break
            if key in ("r", "R"):
                board = gl.generate_board()
                status = "board reset"
                continue
            if key in ("h", "H"):
                suggested_move = bm.hint(board)
                bm.MOVES[suggested_move](board)
                gl.spawn_tile(board)
                status = f"moved {suggested_move.lower()}"   
                continue

            move_fn = None
            if key in (readchar.key.UP, "w", "W"):
                move_fn = gl.move_up
            elif key in (readchar.key.LEFT, "a", "A"):
                move_fn = gl.move_left
            elif key in (readchar.key.DOWN, "s", "S"):
                move_fn = gl.move_down
            elif key in (readchar.key.RIGHT, "d", "D"):
                move_fn = gl.move_right

            if move_fn is None:
                status = "Invalid key — use Arrows or WASD"
                continue
            before = [row[:] for row in board]
            move_fn(board)
            if board != before:
                gl.spawn_tile(board)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass