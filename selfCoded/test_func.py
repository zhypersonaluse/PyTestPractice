import pytest
from func import calculator


def test_calculator():
    assert calculator(1, 2, "+") == 3
    assert calculator(2, 1, "-") == 1
    assert calculator(3, 5, "*") == 15
    assert calculator(4, 2, "/") == 2
    with pytest.raises(ValueError, match="Could not be divided by Zero"):
        assert calculator(3, 0, "/")