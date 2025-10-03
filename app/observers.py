from abc import ABC, abstractmethod

class Observer(ABC):
    @abstractmethod
    def update(self, event: str, payload: dict):  # pragma: no cover (interface)
        pass

class PrintObserver(Observer):
    def __init__(self, sink=print): self._sink = sink
    def update(self, event: str, payload: dict):
        self._sink(f"[observer] {event}: {payload}")

class AutoSaveObserver(Observer):
    def __init__(self, history):
        self._history = history
        self._in_progress = False  # guard against re-entrancy

    def update(self, event: str, payload: dict):
        # Only autosave when a calculation was performed, not when history changes,
        # otherwise save() -> notify("history_changed") -> update() -> save() ... infinite loop.
        if event == "calculation_performed" and self._history.config["AUTO_SAVE"] and not self._in_progress:
            self._in_progress = True
            try:
                self._history.save()
            finally:
                self._in_progress = False