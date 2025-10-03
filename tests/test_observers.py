from app.history import History
from app.observers import PrintObserver, AutoSaveObserver

def test_print_observer_capture():
    logs = []
    po = PrintObserver(sink=lambda m: logs.append(m))
    h = History()
    h.attach(po)
    h.add(1,"+",2,3)
    assert any("calculation_performed" in m for m in logs)

def test_autosave_observer(tmp_path, monkeypatch):
    file = tmp_path/"h.csv"
    monkeypatch.setenv("HISTORY_FILE", str(file))
    monkeypatch.setenv("AUTO_SAVE", "True")
    h = History()
    h.attach(AutoSaveObserver(h))
    h.add(1,"+",2,3)
    assert file.exists()