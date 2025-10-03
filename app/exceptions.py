class CalculatorError(Exception):
    """Base class for calculator-specific errors."""

class InvalidOperationError(CalculatorError):
    """Raised when an unsupported operation is requested."""