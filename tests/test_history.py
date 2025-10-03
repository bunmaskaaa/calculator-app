import os
import pandas as pd
from app.history import History

def test_history_add_and_show(tmp_path, monkeypatch):
    file = tmp_path/"h.csv"
    monkeypatch.setenv("HISTORY_FILE", str(file))
    monkeypatch.setenv("AUTO_SAVE", "False")
    h = History()
    assert "(empty history)" in h.show_str()
    h.add(1,"+",2,3)
    assert "1" in h.show_str()
    h.save()
    assert os.path.exists(file)
    h2 = History()
    assert isinstance(h2.df, pd.DataFrame)

def test_history_clear(tmp_path, monkeypatch):
    file = tmp_path/"h.csv"
    monkeypatch.setenv("HISTORY_FILE", str(file))
    monkeypatch.setenv("AUTO_SAVE", "False")
    h = History()
    h.add(1,"+",2,3); h.save()
    h.clear()
    assert "(empty history)" in h.show_str()