from enum import Enum

BOARD_SIZE = 8

class Color(Enum):
    WHITE = "WHITE"  # randurile 5, 6, 7
    BLACK = "BLACK"  # randurile 0, 1, 2

    def get_direction(self):
        return -1 if self == Color.WHITE else 1

    def get_opponent(self):
        return Color.BLACK if self == Color.WHITE else Color.WHITE