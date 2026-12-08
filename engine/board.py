from engine.constants import BOARD_SIZE, Color
from engine.piece import Piece


class Board:
    def __init__(self):
        self.grid = [[None for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]
        self.setup_initial_pieces()

    @staticmethod
    def is_within_bounds(row: int, col: int):
        return 0 <= row < BOARD_SIZE and 0 <= col < BOARD_SIZE

    @staticmethod
    def is_dark_square(row: int, col: int):
        return (row + col) % 2 == 1

    def setup_initial_pieces(self) -> None:
        """Aseaza 12 piese negre pe randurile 0-2 si 12 albe pe randurile 5-7"""
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                if not self.is_dark_square(row, col):
                    continue
                if row < 3:
                    self.grid[row][col] = Piece(Color.BLACK, row, col)
                elif row > 4:
                    self.grid[row][col] = Piece(Color.WHITE, row, col)

    def get_piece(self, row: int, col: int):
        if not self.is_within_bounds(row, col):
            return None
        return self.grid[row][col]

    def get_valid_moves(self, row: int, col: int) -> list[tuple[int, int]]:
        """Returneaza mutarile fara captura valide pentru piesa de la (row, col)"""
        piece = self.get_piece(row, col)
        if piece is None:
            return []

        valid_moves = []
        for dr in piece.move_directions():
            for dc in (-1, 1):
                target_row = row + dr
                target_col = col + dc

                if self.is_within_bounds(target_row, target_col) and self.is_dark_square(target_row, target_col) and self.grid[target_row][target_col] is None:
                    valid_moves.append((target_row, target_col))

        return valid_moves

    def move_piece(self, start_row: int, start_col: int, end_row: int, end_col: int):
        """Muta piesa daca este o mutare valida. returneaza True la succes"""
        piece = self.get_piece(start_row, start_col)
        if piece is None:
            return False

        if (end_row, end_col) not in self.get_valid_moves(start_row, start_col):
            return False

        self.grid[start_row][start_col] = None
        self.grid[end_row][end_col] = piece
        piece.move_to(end_row, end_col)
        return True

    def print_ascii(self):
        """Genereaza reprezntare ASCII"""

        for row in range(BOARD_SIZE):
            row_cells = ""
            for col in range(BOARD_SIZE):
                piece = self.grid[row][col]
                if piece is not None:
                    row_cells += piece.symbol()
                elif self.is_dark_square(row, col):
                    row_cells += "\u2591"
                else:
                    row_cells += "\u2588"

            print(row_cells)
