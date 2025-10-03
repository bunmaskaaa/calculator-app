from abc import ABC, abstractmethod

class Operation(ABC):
    @abstractmethod
    def execute(self, a: float, b: float) -> float:  # pragma: no cover (interface)
        pass

class Add(Operation):
    def execute(self, a, b): return a + b

class Subtract(Operation):
    def execute(self, a, b): return a - b

class Multiply(Operation):
    def execute(self, a, b): return a * b

class Divide(Operation):
    def execute(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Division by zero is not allowed")
        return a / b

class Power(Operation):
    def execute(self, a, b): return a ** b

class Root(Operation):
    def execute(self, a, b):
        if b == 0:
            raise ValueError("Zeroth root is undefined")
        return a ** (1 / b)

class OperationFactory:
    _operations = {
        "+": Add, "-": Subtract, "*": Multiply, "/": Divide, "^": Power, "root": Root,
    }

    @staticmethod
    def get_operation(symbol: str) -> Operation:
        op_cls = OperationFactory._operations.get(symbol)
        if not op_cls:
            raise ValueError(f"Invalid operation: {symbol}")
        return op_cls()