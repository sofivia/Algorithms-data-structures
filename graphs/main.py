import sys
from read_board_from_file import load_board
from dijkstry import dijkstry
from print_shortest_path import shortest_path, print_path


if __name__ == "__main__":
    file_name = input("Name of file: ")
    if len(sys.argv) != 2:
        print("Usage: python main.py graph.txt")
    else:
        filename = sys.argv[1]
        board = load_board(file_name)
        start = None
        end = None
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == 0:
                    if start is None:
                        start = (i, j)
                    else:
                        end = (i, j)
        distances = dijkstry(board, start)
        path = shortest_path(distances, start, end)
        print_path(board, path)
