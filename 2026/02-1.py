order = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5,
}

def pathLength(program: str) -> int:
    length = 0
    currentPosition = 'r'
    for step in program:
        delta = order[step] - order[currentPosition]
        if delta <= 0:
            delta += 6
        length += delta
        currentPosition = step
    return length

if __name__ == '__main__':
    with open('02.in', 'r') as f:
        program = f.read()
    print(pathLength(program))
