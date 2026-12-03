Grid = list[list[bool]]
Diagonal = tuple[tuple[int, int], tuple[int, int]]

def allTreePositions(grid: list[list[bool]]) -> set[tuple[int, int]]:
    res = set()
    for row in range(len(grid)):
        for col in range(len(grid)):
            if grid[row][col]:
                res.add((row, col))
    return res

def allDiagonals(treePositions: set[tuple[int, int]], gridDimension: int) -> set:
    res = set()
    for row1, col1 in treePositions:
        for row2, col2 in treePositions:
            if row1 < row2 and col1 < col2 and row1 - row2 == col1 - col2:
                res.add(((row1, col1), (row2, col2)))
    return res

def hasSquare(
    diagonal: tuple[tuple[int, int], tuple[int, int]],
    treePositions: set[tuple[int, int]]
):
    start, end = diagonal
    row1, col1 = start
    row2, col2 = end
    return (row1, col2) in treePositions and (row2, col1) in treePositions

def allSquares(grid: list[list[bool]]) -> set[tuple[int, int], int]:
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
    print(squares)
    print(len(squares))
