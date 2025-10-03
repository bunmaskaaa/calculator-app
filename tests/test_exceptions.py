import pytest
from app.exceptions import CalculatorError, InvalidOperationError

def test_exceptions_hierarchy():
    with pytest.raises(CalculatorError):
        raise InvalidOperationError("bad op")

def test_base_exception():
    with pytest.raises(CalculatorError):
        raise CalculatorError("base")