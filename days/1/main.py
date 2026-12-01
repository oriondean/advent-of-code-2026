from math import prod
from collections import Counter

if __name__ == '__main__':
    with open('input.txt') as file:
        input: Counter = Counter([int(x.strip()) for x in file.readlines()])
        output: list[int] = [id for id, count in input.most_common()]

    print('Part one', prod(output[:3]))
    print('Part two', prod(output[-3:]))