import os
import pandas as pd
from typing import List
from app.calculator_config import get_config

class History:
    def __init__(self):
        self.config = get_config()
        self.file = self.config["HISTORY_FILE"]
        if os.path.exists(self.file):
            self.df = pd.read_csv(self.file)
        else:
            self.df = pd.DataFrame(columns=["a", "operator", "b", "result"])
        self._observers: List = []

    # observers
    def attach(self, observer): self._observers.append(observer)
    def detach(self, observer): self._observers.remove(observer)
    def _notify(self, event: str, payload: dict):
        for ob in list(self._observers):
            ob.update(event, payload)

    # API
    def add(self, a, operator, b, result):
        self.df.loc[len(self.df)] = [a, operator, b, result]
        self._notify("calculation_performed", {"a": a, "operator": operator, "b": b, "result": result})

    def save(self):
        self.df.to_csv(self.file, index=False)
        self._notify("history_changed", {"action": "save", "file": self.file})

    def load(self):
        if os.path.exists(self.file):
            self.df = pd.read_csv(self.file)
            self._notify("history_changed", {"action": "load", "file": self.file})

    def clear(self):
        self.df = self.df.iloc[0:0].copy()
        self._notify("history_changed", {"action": "clear"})

    def show_str(self) -> str:
        if self.df.empty:
            return "(empty history)"
        return self.df.to_string(index=False)