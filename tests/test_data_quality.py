def test_values_positive():
    vals = [10, 20, 30]
    assert all(v > 0 for v in vals)
