from collections import Counter

import pytest

from Main import parse_input, counter_p1, counter_p2, generic_counting

test_raw_data = [
    '57', '57', '55',
    '57', '76', '78',
    '57', '45', '43',
    '78', '43', '76',
    '43', '78', '57',
    '45', '57', '76',
    '43', '43', '76'
]


def get_test_data():
    return [57, 57, 55,
            57, 76, 78,
            57, 45, 43,
            78, 43, 76,
            43, 78, 57,
            45, 57, 76,
            43, 43, 76]


def test_parse_input():
    data = parse_input(test_raw_data)
    assert data == get_test_data()


@pytest.mark.parametrize("window_size, expected", [
    (3, [57, 43, 76]),
    (0, [])
])
def test_counter_p1(window_size, expected):
    counter = Counter(get_test_data())
    result = counter_p1(counter, window_size)
    assert result == expected


@pytest.mark.parametrize("window_size, expected", [
    (3, [55, 45, 78]),
    (0, [])
])
def test_counter_p2(window_size, expected):
    counter = Counter(get_test_data())
    result = counter_p2(counter, window_size)
    assert result == expected


@pytest.mark.parametrize("count_func, expected", [
    (counter_p1, 186276),
    (counter_p2, 193050),
])
def test_generic_counting(count_func, expected):
    result = generic_counting(get_test_data(), 3, count_func)
    assert result == expected
