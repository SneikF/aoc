Grid = list[list[bool]]
Cell = tuple[int, int]
Diagonal = tuple[Cell, Cell]
Square = tuple[tuple[int, int], int]

def allTreePositions(grid: Grid) -> set[Cell]:
    res = set()
    for row in range(len(grid)):
        for col in range(len(grid)):
            if grid[row][col]:
                res.add((row, col))
    return res

def allDiagonals(treePositions: set[Cell], gridDimension: int) -> set[Diagonal]:
    res = set()
    for row1, col1 in treePositions:
        for row2, col2 in treePositions:
            if row1 < row2 and col1 < col2 and row1 - row2 == col1 - col2:
                res.add(((row1, col1), (row2, col2)))
    return res

def hasSquare(
    diagonal: Diagonal,
    treePositions: set[Cell]
) -> bool:
    start, end = diagonal
    row1, col1 = start
    row2, col2 = end
    return (row1, col2) in treePositions and (row2, col1) in treePositions

def allSquares(grid: Grid) -> set[Square]:
    treePositions = allTreePositions(grid)
    diagonals = allDiagonals(treePositions, len(grid))
    res = set()
    for diagonal in diagonals:
        if hasSquare(diagonal, treePositions):
            start, end = diagonal
            row1, col1 = start
            row2, col2 = end
            square = (start, row2 - row1)
            res.add(square)
    return res

if __name__ == '__main__':
    with open('03.in', 'r') as f:
        grid = list(map(
            lambda line: list(map(
                lambda c: c == '#',
                line,
            )),
            f.read().splitlines(),
        ))
    squares = allSquares(grid)
    print(len(squares))
