import pytest
from app.operations import OperationFactory, Divide, Root

@pytest.mark.parametrize("a,op,b,expected", [
    (3, "+", 2, 5),
    (3, "-", 2, 1),
    (3, "*", 2, 6),
    (6, "/", 2, 3),
    (2, "^", 3, 8),
    (9, "root", 2, 3),
])
def test_operations(a, op, b, expected):
    op_inst = OperationFactory.get_operation(op)
    assert op_inst.execute(a, b) == pytest.approx(expected)

def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        Divide().execute(1, 0)

def test_root_zero_index():
    with pytest.raises(ValueError):
        Root().execute(9, 0)

def test_invalid_operation():
    with pytest.raises(ValueError):
        OperationFactory.get_operation("%")