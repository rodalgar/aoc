# Day 1: Dusty Shed
import functools
import operator
from collections import Counter
from typing import Callable


def parse_input(raw_data: list[str]) -> list[int]:
    return [int(x) for x in raw_data]


def counter_p1(counter: Counter[int], window_size: int) -> list[int]:
    return [d[0] for d in counter.most_common(window_size)]


def counter_p2(counter: Counter[int], window_size: int) -> list[int]:
    return [d[0] for d in counter.most_common()[:-window_size - 1:-1]]


def generic_counting(data: list[int], window_size: int, count_func: Callable[[Counter[int], int], list[int]]) -> int:
    counter = Counter(data)
    selected_items = count_func(counter, window_size)

    return functools.reduce(operator.mul, selected_items, 1)


if __name__ == '__main__':
    with open('data/aoc2026-input-day01.txt', 'r') as f:
        sol_raw_data = [line.strip('\n') for line in f.readlines()]

    sol_data = parse_input(sol_raw_data)

    print('PART 1')
    print('>>>>SOLUTION: ', generic_counting(sol_data, 3, counter_p1))

    print('PART 2')
    print('>>>>SOLUTION: ', generic_counting(sol_data, 3, counter_p2))
