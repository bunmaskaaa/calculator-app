from app.history import History
from app.observers import PrintObserver, AutoSaveObserver
from app.calculator_memento import Caretaker
from app.facade import CalculatorFacade

def process_command(facade: CalculatorFacade, cmd: str) -> str:
    c = cmd.strip()
    if c in {"exit", "quit"}:
        return "__EXIT__"
    if c == "help":
        return (
            "Commands:\n"
            "  [a] [op] [b]   e.g., 5 + 2 | 9 root 2 | 2 ^ 8\n"
            "  help           Show this help\n"
            "  history        Show calculation history\n"
            "  clear          Clear history\n"
            "  undo, redo     Undo/Redo history\n"
            "  save, load     Save/Load CSV history\n"
            "  exit           Exit program"
        )
    if c == "history": return facade.cmd_history()
    if c == "clear":   return facade.cmd_clear()
    if c == "save":    return facade.cmd_save()
    if c == "load":    return facade.cmd_load()
    if c == "undo":    return facade.cmd_undo()
    if c == "redo":    return facade.cmd_redo()

    result = facade.evaluate(c)
    return f"= {result}"

def main():  # pragma: no cover (interactive loop)
    history = History()
    caretaker = Caretaker()
    history.attach(PrintObserver())
    history.attach(AutoSaveObserver(history))
    facade = CalculatorFacade(history, caretaker)

    print("Welcome to Arithmo! Type 'help' for commands. 'exit' to quit.")
    while True:
        try:
            cmd = input("calc > ")
            out = process_command(facade, cmd)
            if out == "__EXIT__":
                print("bye!"); break
            print(out)
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":  # pragma: no cover
    main()