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
    program = 'r' + program
    return sum(
        stepLength(start, end)
        for start, end in (
            (program[i], program[i+1])
            for i in range(len(program)-1)
        )
    )

def longestPath(program: str) -> str:
    return ''.join(
        sorted(
            program,
            key=lambda step: stepLength('r', step),
            reverse=True,
        )
    )

if __name__ == '__main__':
    with open('02.in', 'r') as f:
        program = f.read()
    print(pathLength(program))
    print(pathLength(longestPath(program)))
