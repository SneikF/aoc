def keys(numbers: list[int]) -> int:
    sortedByFrequency = sorted(set(numbers), key=lambda num: numbers.count(num), reverse=True)
    first_key = sortedByFrequency[0] * sortedByFrequency[1] * sortedByFrequency[2]
    second_key = sortedByFrequency[-1] * sortedByFrequency[-2] * sortedByFrequency[-3]
    return first_key, second_key

if __name__ == '__main__':
    with open('01.in', 'r') as f:
        numbers = list(map(int, f.read().splitlines()))
    
    print(*keys(numbers))
