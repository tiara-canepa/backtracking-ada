def charToDigit(a: str, characterMap: dict[str, str]) -> str:
    if len(a) == 1:
        return characterMap[a[0]]

    return characterMap[a[0]] + charToDigit(a[1:], characterMap)

def isSolved(a: str, b: str, sum: str, characterMap: dict[str, str]) -> bool:
    x = charToDigit(a, characterMap)
    y = charToDigit(b, characterMap)
    z = charToDigit(sum, characterMap)

    return int(z) == int(x) + int(y)


def cryptarithmeticSolver(keyIndex: int, charKeys: list[str], \
        characterMap: dict[str, str], availableDigits: list[bool], \
        a: str, b: str, sum: str) -> None:

    # Si pasamos por todas las letras vemos si llegamos a una solución
    if keyIndex == len(charKeys):
        if isSolved(a, b, sum, characterMap):
            global solutions
            solutions.append([
                charToDigit(a, characterMap),
                charToDigit(b, characterMap),
                charToDigit(sum, characterMap)
            ])

        return

    char = charKeys[keyIndex]

    # Para el caracter actual, probamos con los números del 0 al 9
    for num in range(10):
        if characterMap[char] == '.' and availableDigits[num]:
            availableDigits[num] = False
            characterMap[char] = str(num)

            # Si la recursión devuelve True es porque llegamos a una solución
            cryptarithmeticSolver(keyIndex + 1, charKeys, characterMap, \
                                     availableDigits, a, b, sum)

            # Backtrack!
            characterMap[char] = '.'
            availableDigits[num] = True


def solvePuzzle(a: str, b: str, sum: str) -> None:
    characterMap = {c : '.' for c in a + b + sum}
    availableDigits = [True for _ in range(10)]

    charKeys = list(characterMap.keys())
    cryptarithmeticSolver(0, charKeys, characterMap, availableDigits, a, b, sum)

solutions = []

def main():
    print("Ctrl+c para salir!\n")
    while True:
        try:
            a = input("Primer string: ")
            b = input("Segundo string: ")
            sum = input("Suma: ")

            print(f"\nResolviendo {a} + {b} = {sum} ...")
            solvePuzzle(a, b, sum)
            print(f"Encontradas {len(solutions)} soluciones!")
            for sol in solutions:
                print(sol)

            print()
            solutions.clear()

        except KeyboardInterrupt:
            print("\nBye!")
            break


if __name__ == "__main__":
    main()
