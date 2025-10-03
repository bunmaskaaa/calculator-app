import pandas as pd
from app.calculator_memento import Caretaker

def test_memento_undo_redo():
    ct = Caretaker()
    df1 = pd.DataFrame({"a":[1],"operator":["+"],"b":[2],"result":[3]})
    df2 = pd.DataFrame({"a":[2],"operator":["*"],"b":[3],"result":[6]})
    ct.save(df1); ct.save(df2)
    assert ct.undo() is not None
    assert ct.redo() is not None

def test_memento_empty():
    ct = Caretaker()
    assert ct.undo() is None
    assert ct.redo() is None