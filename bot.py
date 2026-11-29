import sys
from src.ai import GridDrakeAI
from src.board import Board, Player


def main() -> None:
    width, height, player_count, my_id = map(int, input().split())
    ai = GridDrakeAI(my_id=my_id, max_depth=2)

    while True:
        players: dict[int, Player] = {}
        for pid in range(player_count):
            x, y, walls_left = map(int, input().split())
            players[pid] = Player(player_id=pid, x=x, y=y, walls_left=walls_left)

        board = Board(width=width, height=height)
        wall_count = int(input())
        for _ in range(wall_count):
            wx_s, wy_s, orientation = input().split()
            board.add_wall(int(wx_s), int(wy_s), orientation)

        action = ai.choose_action(board, players)
        print(action, flush=True)


if __name__ == "__main__":
    try:
        main()
    except EOFError:
        sys.exit(0)
