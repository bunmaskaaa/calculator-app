def is_number(value: str) -> bool:
    try:
        float(value)
        return True
    except (ValueError, TypeError):
        return False

def validate_inputs(a_str: str, b_str: str):
    if not is_number(a_str) or not is_number(b_str):
        raise ValueError("Inputs must be valid numbers.")
    try:
        return float(a_str), float(b_str)
    except Exception as e:  # pragma: no cover
        raise ValueError("Failed to parse numbers.") from e