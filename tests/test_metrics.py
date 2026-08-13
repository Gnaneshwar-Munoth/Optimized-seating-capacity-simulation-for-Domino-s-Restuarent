from src.metrics import percentage_improvement

def test_percentage_improvement():
    assert percentage_improvement(18, 30) == 66.66666666666666
