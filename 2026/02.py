from collections import defaultdict
from typing import Iterable, TypeVar

T = TypeVar('T')

def histogram(numbers: Iterable[T]) -> dict[T, int]:
    counts = defaultdict(int)
    for number in numbers:
        counts[number] += 1
    return counts

order = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5,
}

def longestNextStep(currentStep: str, availableSteps: dict[str, int]) -> str | None:
    return max(
        filter(
            lambda step: availableSteps[step] > 0,
            availableSteps,
        ),
        key=lambda step: stepLength(currentStep, step),
    )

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
    availableSteps = histogram(program)
    res = []
    currentPosition = 'r'
    for _ in range(len(program)):
        step = longestNextStep(currentPosition, availableSteps)
        res.append(step)
        currentPosition = step
        availableSteps[step] -= 1
    return ''.join(res)

if __name__ == '__main__':
    with open('02.in', 'r') as f:
        program = f.read()
    print(pathLength(program))
    print(pathLength(longestPath(program)))
