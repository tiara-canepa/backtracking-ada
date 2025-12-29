import time
import streamlit as st

SPEED_FACTOR = 0.004

def naiveSudoku(board: list[list[str]]) -> None:
    if not shouldPrint:
        boardDisplay.table(board)

    missing = listMissingCells(board)

    recursiveSolver(missing, board)

def solveSudoku(board: list[list[str]]) -> None:
    if not shouldPrint:
        boardDisplay.table(board)

    missing: list[tuple[int, tuple[int, int]]] = []
    for i in range(9):
        for j in range(9):
            if board[i][j] == '.':
                m = checkPossibleNums(i, j, board)
                missing.append((len(m), (i, j)))

    missing.sort(reverse=True)

    missingCells = []
    for i in range(len(missing)):
        (_, (j, k)) = missing[i]

        missingCells.append((j, k))

    recursiveSolver(missingCells, board)

def recursiveSolver(missing, board: list[list[str]]) -> None:
    if len(missing) == 0:
        return

    row, col = missing.pop()
    nums = checkPossibleNums(row, col, board)

    for n in nums:
        board[row][col] = n
        if shouldPrint:
            boardDisplay.table(data=board)

        if speed < 100 and shouldPrint:
            time.sleep((100 - speed) * SPEED_FACTOR)
        recursiveSolver(missing, board)

        if len(missing) == 0:
            return

    board[row][col] = '.'
    missing.append((row, col))

    return

def printBoard(board: list[list[str]]) -> str:
    boardStr = ""
    for i in range(9):
        if i % 3 == 0 and i != 0:
            boardStr += "---+---+---\n"

        for j in range(9):
            if j % 3 == 0 and j != 0:
                boardStr += '|'

            boardStr += board[i][j]

        boardStr += '\n'

    return boardStr

def listMissingCells(board: list[list[str]]) -> list[tuple[int, int]]:
    cells: list[tuple[int, int]] = []
    for i in range(9):
        for j in range(9):
            if board[i][j] == '.':
                cells.append((i, j))

    return cells

def checkPossibleNums(row: int, col: int, board: list[list[str]]) -> list[str]:
    nums: list[str] = [str(i) for i in range(1, 10)]

    # Check row
    for c in board[row]:
        if c != '.':
            if c in nums:
                nums.remove(c)
            if len(nums) == 0:
                return nums

    # Check column
    for i in range(9):
        c = board[i][col]
        if c != '.':
            if c in nums:
                nums.remove(c)
            if len(nums) == 0:
                return nums

    # Check box
    baseRow = 3 * (row // 3)
    baseCol = 3 * (col // 3)
    for i in range(baseRow, baseRow + 3):
        for j in range(baseCol, baseCol + 3):
            c = board[i][j]
            if c != '.':
                if c in nums:
                    nums.remove(c)
                if len(nums) == 0:
                    return nums

    return nums

board1 = [
    ["5","3",".",".","7",".",".",".","."],
    ["6",".",".","1","9","5",".",".","."],
    [".","9","8",".",".",".",".","6","."],
    ["8",".",".",".","6",".",".",".","3"],
    ["4",".",".","8",".","3",".",".","1"],
    ["7",".",".",".","2",".",".",".","6"],
    [".","6",".",".",".",".","2","8","."],
    [".",".",".","4","1","9",".",".","5"],
    [".",".",".",".","8",".",".","7","9"]
]


board1Sol = [
    ["5","3","4","6","7","8","9","1","2"],
    ["6","7","2","1","9","5","3","4","8"],
    ["1","9","8","3","4","2","5","6","7"],
    ["8","5","9","7","6","1","4","2","3"],
    ["4","2","6","8","5","3","7","9","1"],
    ["7","1","3","9","2","4","8","5","6"],
    ["9","6","1","5","3","7","2","8","4"],
    ["2","8","7","4","1","9","6","3","5"],
    ["3","4","5","2","8","6","1","7","9"]
]

board2 = [
    [".",".",".",".",".",".",".",".","."],
    [".","9",".",".","1",".",".","3","."],
    [".",".","6",".","2",".","7",".","."],
    [".",".",".","3",".","4",".",".","."],
    ["2","1",".",".",".",".",".","9","8"],
    [".",".",".",".",".",".",".",".","."],
    [".",".","2","5",".","6","4",".","."],
    [".","8",".",".",".",".",".","1","."],
    [".",".",".",".",".",".",".",".","."]
]

assert(checkPossibleNums(0, 2, board1) == ["1", "2", "4"])
assert(checkPossibleNums(4, 4, board1) == ["5"])
assert(checkPossibleNums(8, 6, board1) == ["1", "3", "4", "6"])

if 'board' not in st.session_state:
    st.session_state['board'] = board1

def loadBoard1():
    st.session_state['board'] = board1
    boardDisplay.table(st.session_state['board'])

def loadBoard2():
    st.session_state['board'] = board2
    boardDisplay.table(st.session_state['board'])

titleElements = st.container(horizontal=True, horizontal_alignment="left")
titleElements.title(":rainbow[Sudoku Solver]")
img = titleElements.image("scitwi.png", width=128)
st.subheader("Tableros de ejemplo", divider="violet")

buttons = st.container(horizontal=True)
buttons.button("Tablero 1", key="board1", type="primary", on_click=loadBoard1)
buttons.button("Tablero 2", key="board2", type="primary", on_click=loadBoard2)

boardDisplay = st.empty()
# boardDisplay.table(st.session_state['board'])

sl, mid, sr = st.columns([1,2,1])

sl.space("medium")
with mid:
    boardDisplay = st.table(st.session_state['board'])
sr.space("medium")


col1, col2 = st.columns([1,3])
with col1:
    shouldPrint = st.checkbox("¿Mostrar progreso?", True)

with col2:
    speed = st.slider("Velocidad", 0, 100, 100)

def initSolve(solver):
    print("Solving...")
    img.image("scitwi_thinking.png", width=114)
    print(printBoard(st.session_state['board']))
    start = time.time()
    solver(st.session_state['board'])
    print("Solved!")
    print(f"Took {round(time.time() - start, 4)} seconds\n")
    solveBts.write(f"Tomó {round(time.time() - start, 4)} segundos.")
    print(printBoard(st.session_state['board']))

solveBts = st.container(horizontal=True)

solveBts.button("Comenzar", type="primary", on_click=initSolve, args=[solveSudoku])
solveBts.button("Naive Solver", type="primary", on_click=initSolve, args=[naiveSudoku])
