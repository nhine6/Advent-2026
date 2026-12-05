from src.advent_2026.day_4 import problem4

import pytest

@pytest.mark.parametrize(
    "barcode,expected_length",
    [
        ("??b?????", 1),
        ("??bg?v??", 4),
        ("??????", 1),
        ("o??v???y", 5)
    ]
)
def test_acceptance (barcode: str, expected_length: int):
    # Act - Call whatever you're testing
    pattern_length = problem4(barcode)

    # Assert - Check that the returned data is what you expected
    assert pattern_length == expected_length
