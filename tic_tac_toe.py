def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 9)

def check_winner(board, player):
    # Проверка строк, столбцов и диагоналей
    for i in range(3):
        if all(board[i][j] == player for j in range(3)) or all(board[j][i] == player for j in range(3)):
            return True
    if all(board[i][i] == player for i in range(3)) or all(board[i][2 - i] == player for i in range(3)):
        return True
    return False

def is_board_full(board):
    return all(cell != " " for row in board for cell in row)

def main():
    board = [[" " for _ in range(3)] for _ in range(3)]
    players = ["X", "O"]
    current_player = 0

    print("Игра Крестики-Нолики")
    print("Введите координаты хода (строка и столбец, например: 1 1):")

    while True:
        print_board(board)
        player = players[current_player]
        try:
            row, col = map(int, input(f"Ход игрока {player} (строка столбец): ").split())
            row -= 1  # Преобразование в индексы 0-2
            col -= 1

            if row < 0 or row > 2 or col < 0 or col > 2 or board[row][col] != " ":
                print("Неверный ход! Попробуйте снова.")
                continue

            board[row][col] = player

            if check_winner(board, player):
                print_board(board)
                print(f"Игрок {player} победил!")
                break
            if is_board_full(board):
                print_board(board)
                print("Ничья!")
                break

            current_player = (current_player + 1) % 2
        except (ValueError, IndexError):
            print("Введите два числа от 1 до 3, разделенные пробелом.")
            continue

if __name__ == "__main__":
    main()
