from app.input_validators import validate_inputs
from app.calculation import Calculation
from app.history import History
from app.calculator_memento import Caretaker

class CalculatorFacade:
    def __init__(self, history: History, caretaker: Caretaker):
        self.history = history
        self.caretaker = caretaker

    def evaluate(self, expr: str) -> float:
        tokens = expr.split()
        if len(tokens) != 3:
            raise ValueError("Invalid input. Use: [a] [op] [b]")
        a_s, op, b_s = tokens
        a, b = validate_inputs(a_s, b_s)

        self.caretaker.save(self.history.df)
        result = Calculation(a, b, op).perform()
        self.history.add(a, op, b, result)
        return result

    def cmd_history(self) -> str: return self.history.show_str()
    def cmd_clear(self) -> str:
        self.caretaker.save(self.history.df); self.history.clear(); return "History cleared."
    def cmd_save(self) -> str: self.history.save(); return "Saved."
    def cmd_load(self) -> str: self.history.load(); return "Loaded."
    def cmd_undo(self) -> str:
        state = self.caretaker.undo()
        if state is None: return "Nothing to undo."
        self.history.df = state; return "Undone."
    def cmd_redo(self) -> str:
        state = self.caretaker.redo()
        if state is None: return "Nothing to redo."
        self.history.df = state; return "Redone."