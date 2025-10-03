from app.operations import OperationFactory

class Calculation:
    def __init__(self, a: float, b: float, operator: str):
        self.a = a
        self.b = b
        self.operator = operator
        self._op = OperationFactory.get_operation(operator)

    def perform(self) -> float:
        return self._op.execute(self.a, self.b)