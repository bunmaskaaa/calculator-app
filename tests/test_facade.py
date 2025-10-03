from app.history import History
from app.calculator_memento import Caretaker
from app.facade import CalculatorFacade

def ready():
    return CalculatorFacade(History(), Caretaker())

def test_facade_eval_and_history():
    f = ready()
    r = f.evaluate("5 + 2")
    assert r == 7
    assert "5" in f.cmd_history()

def test_facade_commands():
    f = ready()
    f.evaluate("9 root 2")
    assert f.cmd_undo() in {"Undone.", "Nothing to undo."}
    assert f.cmd_redo() in {"Redone.", "Nothing to redo."}
    assert f.cmd_save() == "Saved."
    assert f.cmd_load() == "Loaded."
    assert f.cmd_clear() == "History cleared."