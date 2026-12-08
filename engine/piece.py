from engine.constants import Color


class Piece:
    def __init__(self, color: Color, row: int, col: int, is_king: bool = False):
        self.color = color
        self.row = row
        self.col = col
        self.is_king = is_king

    def move_directions(self):
        """Returneaza directia pe axa randurilor (verticala)"""
        if self.is_king:
            return [-1, 1]
        return [self.color.get_direction()]

    def move_to(self, row: int, col: int) -> None:
        self.row = row
        self.col = col

    def symbol(self):
        """ w/b pentru piese normale, W/B pentru kings."""
        char = "w" if self.color == Color.WHITE else "b"
        if self.is_king:
            char = "W" if self.color == Color.WHITE else "B"
        return char

    def __repr__(self):
        return f"Piece({self.color.value}, ({self.row}, {self.col}))"