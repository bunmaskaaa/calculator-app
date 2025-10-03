from app.calculation import Calculation

def test_calculation_power():
    c = Calculation(2, 5, "^")
    assert c.perform() == 32