def load_board(file_name):
    board = []
    with open(file_name, 'r') as f:
        for line in f:
            row = [int(elem) for elem in line.strip()]
            board.append(row)
    return board
