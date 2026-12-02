
import pytest
from .puzzle import solve_1, solve_2


@pytest.mark.parametrize("data, expected", [
    ("obbvb", 16),
    ("roygbv", 11),
    ("vbgyor", 30),
    ("vvvvvv", 35)
])
def test_solve_1(data, expected):
    assert solve_1(data) == expected


@pytest.mark.parametrize("data, expected", [
    ("obbvb", 0),
])
def test_solve_2(data, expected):
    assert solve_2(data) == expected
