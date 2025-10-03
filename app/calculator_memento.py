import pandas as pd

class Memento:
    def __init__(self, state_df: pd.DataFrame):
        self._state = state_df.copy()

    def get_saved_state(self) -> pd.DataFrame:
        return self._state.copy()

class Caretaker:
    def __init__(self):
        self._undo_stack: list[Memento] = []
        self._redo_stack: list[Memento] = []

    def save(self, state_df: pd.DataFrame):
        self._undo_stack.append(Memento(state_df))
        self._redo_stack.clear()

    def undo(self):
        if not self._undo_stack:
            return None
        m = self._undo_stack.pop()
        self._redo_stack.append(Memento(m.get_saved_state()))
        return m.get_saved_state()

    def redo(self):
        if not self._redo_stack:
            return None
        m = self._redo_stack.pop()
        self._undo_stack.append(Memento(m.get_saved_state()))
        return m.get_saved_state()