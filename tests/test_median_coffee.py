import pytest
from reports.median_coffee import median_coffee


def test_median_coffee_basic():
    data = [
        {"student": "A", "coffee_spent": "100"},
        {"student": "A", "coffee_spent": "300"},
        {"student": "B", "coffee_spent": "200"},
    ]

    result = median_coffee(data)

    assert ("A", 200) in result
    assert ("B", 200) in result


def test_sorting():
    data = [
        {"student": "A", "coffee_spent": "100"},
        {"student": "A", "coffee_spent": "100"},
        {"student": "B", "coffee_spent": "300"},
        {"student": "B", "coffee_spent": "300"},
    ]

    result = median_coffee(data)

    assert result[0][0] == "B"
