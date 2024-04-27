from find_min_top import min_top_value


def dijkstry(board, begin):
    rows = len(board)
    cols = len(board[0])

    # słownik, przechowujący najkrótsze odległości do każdego wierzchołka
    spacing = {
        (row, col): float('inf') for row in range(rows) for col in range(cols)}

    spacing[begin] = 0

    # słownik odwiedzonych wierzchołków
    visited = {(row, col): False for row in range(rows) for col in range(cols)}

    for _ in range(rows * cols):
        min_top = min_top_value(spacing, visited)

        visited[min_top] = True

        # Sprawdzenie sąsiadów minimalnego wierzchołka
        for distance_row, distance_col in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            # indeksy sąsiada
            neigh_row = min_top[0] + distance_row
            neigh_col = min_top[1] + distance_col
            # czy sąsiedni wierzchołek jest w granicach planszy
            if (0 <= neigh_row < rows and 0 <= neigh_col < cols
                    and (visited[(neigh_row, neigh_col)] is False)):
                # koszt do sąsiedniego wierzchołka
                cost = spacing[min_top] + board[neigh_row][neigh_col]
                if cost < spacing[(neigh_row, neigh_col)]:
                    spacing[(neigh_row, neigh_col)] = cost

    # tu zawiera najkrótsze odległości do wszystkich wierzchołków
    return spacing
