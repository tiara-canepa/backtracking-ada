import time

def placeQueen(rows: list[int], row: int, col: int) -> bool:
    for i in range(col):
        if (rows[i] == row or abs(rows[i] - row) == abs(i - col)):
            return False
    return True

def recursivePlace(rows: list[bool],\
        leftDiagonals: list[bool],  \
        rightDiagonals: list[bool], \
        col: int = 0) -> None:

    if (col == len(rows)):
        global counter
        counter += 1
        return

    for row in range(len(rows)):
        ld = row - col + len(rows) - 1
        rd = row + col
        if rows[row] and leftDiagonals[ld] and rightDiagonals[rd]:
            rows[row] = False
            leftDiagonals[ld] = False
            rightDiagonals[rd] = False
            recursivePlace(rows, leftDiagonals, rightDiagonals, col + 1)
            rightDiagonals[rd] = True
            leftDiagonals[ld] = True
            rows[row] = True


while True:
    try:
        size = int(input("Tamaño del tablero: "))
    except KeyboardInterrupt:
        print("\nBye!")
        break
    except ValueError:
        print("Número inválido!\n")
        continue

    counter = 0
    rows = [True for _ in range(size)]
    lds = [True for _ in range(2*size)]
    rds = [True for _ in range(2*size)]
    start = time.time()
    recursivePlace(rows, lds, rds)
    print(f"Hay {counter} posibles soluciones.")
    print(f"Tomó {round(time.time() - start, 2)} segundos.\n")
