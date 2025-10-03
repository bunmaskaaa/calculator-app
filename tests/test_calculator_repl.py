import pytest
from app.history import History
from app.calculator_memento import Caretaker
from app.facade import CalculatorFacade
from app.calculator_repl import process_command

def mk():
    return CalculatorFacade(History(), Caretaker())

def test_help_and_exit():
    assert "Commands:" in process_command(mk(), "help")
    assert process_command(mk(), "exit") == "__EXIT__"

@pytest.mark.parametrize("expr,expected_part", [
    ("5 + 2","= 7.0"),
    ("6 / 3","= 2.0"),
    ("2 ^ 3","= 8.0"),
])
def test_eval(expr, expected_part):
    out = process_command(mk(), expr)
    assert expected_part in out

def test_history_cycle():
    f = mk()
    process_command(f, "1 + 1")
    assert "1" in process_command(f, "history")
    assert "History cleared." in process_command(f, "clear")

def test_bad_input():
    with pytest.raises(ValueError):
        process_command(mk(), "bad input")