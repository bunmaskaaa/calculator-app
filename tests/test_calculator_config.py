from app.calculator_config import get_config

def test_config_defaults(monkeypatch):
    monkeypatch.delenv("HISTORY_FILE", raising=False)
    monkeypatch.setenv("AUTO_SAVE","False")
    cfg = get_config()
    assert cfg["HISTORY_FILE"] == "history.csv"
    assert cfg["AUTO_SAVE"] is False

def test_config_env(monkeypatch):
    monkeypatch.setenv("HISTORY_FILE","myhist.csv")
    monkeypatch.setenv("AUTO_SAVE","True")
    cfg = get_config()
    assert cfg["HISTORY_FILE"] == "myhist.csv"
    assert cfg["AUTO_SAVE"] is True