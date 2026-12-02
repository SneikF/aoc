from math import prod

def keys(numbers: list[int]) -> int:
    sortedByFrequency = sorted(set(numbers), key=lambda num: numbers.count(num), reverse=True)
    first_key = prod(sortedByFrequency[:3])
    second_key = prod(sortedByFrequency[-3:])
    return first_key, second_key

if __name__ == '__main__':
    with open('01.in', 'r') as f:
        numbers = list(map(int, f.read().splitlines()))
    
    print(*keys(numbers))
