import pytest
from async_1 import check_divisor, get_divisors_parallel

@pytest.mark.parametrize("n,i,expected", [
    (10,2,(2,5)),
    (10,5,(5,2)),
    (10,3, None),
    (17,1,(1,17)),
])
def test_check_divisor(n, i, expected):
    assert check_divisor((n,i)) == expected

@pytest.mark.parametrize("n,expected", [
    (1, [1]),
    (6, [1,2,3,6]),
    (28, [1,2,4,7,14,28]),
    (17, [1,17]),
])
def test_check_divisor(n, expected):
    result = get_divisors_parallel(n)
    assert result == expected
    assert len(result) == len(expected)
    for d in result:
        assert n % d == 0

