from engine import Board


def split_input(raw):
    parts = raw.split()
    if len(parts) != 4:
        return None
    try:
        return tuple(int(p) for p in parts)
    except ValueError:
        return None


def main():
    board = Board()

    while True:
        board.print_ascii()
        command = input().strip()

        if command.lower() in {"q", "quit", "exit"}:
            break

        coords = split_input(command)
        if coords is None:
            print("Format invalid. Format corect: 'sr, sc, er, ec'.")
            continue

        sr, sc, er, ec = coords
        if board.move_piece(sr, sc, er, ec):
            print(f"Mutare valida: ({sr}, {sc}) -> ({er}, {ec})\n")
        else:
            valid = board.get_valid_moves(sr, sc)
            print(f"Mutare invalida. Mutari valide: {valid}\n")


if __name__ == "__main__":
    main()