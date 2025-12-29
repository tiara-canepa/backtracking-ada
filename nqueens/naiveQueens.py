import time

def placeQueen(rows: list[int], row: int, col: int) -> bool:
    for i in range(col):
        if (rows[i] == row or abs(rows[i] - row) == abs(i - col)):
            return False
    return True

def recursivePlace(rows: list[int], col: int = 0) -> None:
    if (col == len(rows)):
        global counter
        counter += 1
        return

    for row in range(len(rows)):
        if (placeQueen(rows, row, col)):
            rows[col] = row
            recursivePlace(rows, col + 1)

while True:
    try:
        size = int(input("Tamaño del tablero: "))
    except KeyboardInterrupt:
        print()
        print("Bye!")
        break
    except ValueError:
        print("Número inválido!\n")
        continue

    counter = 0
    rows1 = [-1 for _ in range(size)]
    start = time.time()
    recursivePlace(rows1)
    if counter == 1:
        print(f"Hay {counter} posible solución.")
    else:
        print(f"Hay {counter} posibles soluciones.")
    print(f"Tomó {round(time.time() - start, 2)} segundos.\n")
