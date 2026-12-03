import pytest
from .puzzle import solve_1, solve_2


@pytest.mark.parametrize("data, expected", [
    ("""#...#
.....
..#.#
.....
#.#.#
     """, 2),
    ("""#.#.#
.....
#.#.#
.....
#.#.#
     """, 5),
    ("""#####
#####
#####
#####
#####
""", 30),
])
def test_solve_1(data, expected):
    assert solve_1(data) == expected


@pytest.mark.parametrize("data, expected", [
    ("rybryb", 32),
    ("vrvbvg", 33),
    ("roygbvroygbvroygbv", 103),
    ("groovyyoyo", 55)  
])
def test_solve_2(data, expected):
    assert solve_2(data) == expected

