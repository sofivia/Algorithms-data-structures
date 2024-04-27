def shortest_path(spacing, begin, end):
    path = []
    current = end
    while current != begin:
        path.append(current)
        neighbors = [(current[0] + di, current[1] + dj)
                     for di, dj in [(0, 1), (0, -1), (1, 0), (-1, 0)]]
        current = min((n for n in neighbors if n in spacing), key=lambda x: spacing[x])
    path.append(begin)
    path.reverse()
    return path


def print_path(board, path):
    rows = len(board)
    cols = len(board[0])

    print_board = [[' ' for _ in range(cols)] for _ in range(rows)]

    for i, j in path:
        print_board[i][j] = str(board[i][j])

    for row in print_board:
        print(''.join(row))
