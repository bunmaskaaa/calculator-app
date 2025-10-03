import pytest
from app.input_validators import is_number, validate_inputs

def test_is_number():
    assert is_number("3.14")
    assert not is_number("abc")
    assert not is_number(None)

def test_validate_inputs_ok():
    a,b = validate_inputs("5","2")
    assert a==5 and b==2

def test_validate_inputs_bad():
    with pytest.raises(ValueError):
        validate_inputs("x","2")