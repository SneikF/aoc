order = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5,
}

def stepLength(start: str, end: str) -> int:
    delta = order[end] - order[start]
    if delta <= 0:
        delta += 6
    return delta

def pathLength(program: str) -> int:
    length = 0
    currentPosition = 'r'
    for step in program:
        length += stepLength(currentPosition, step)
        currentPosition = step
    return length

def longestPath(program: str) -> str:
    return ''.join(
        sorted(
            program,
            key=lambda step: stepLength('r', step),
            reverse=True
        )
    )

if __name__ == '__main__':
    with open('02.in', 'r') as f:
        program = f.read()
    print(pathLength(program))
    print(pathLength(longestPath(program)))
