import pytest
from main import max_sum_digits

@pytest.mark.parametrize("input_list, expected", [
    (["c6h2lo3"], 11),
    (["urquh4r7"], 11),
    (["p3jdhs9xds"], 12),
    (["4w3s0m3"], 10),
    (["h3110world"], 5),
    (["abc12three"], 3),
    (["jfhfdj49d"], 13),
])

def test_max_sum_digits(input_list, expected):
    assert max_sum_digits(input_list) == expected