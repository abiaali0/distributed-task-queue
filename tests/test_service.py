from app.service import calculate_statistics


def test_calculate_statistics() -> None:
    result = calculate_statistics([10, 20, 30, 40])

    assert result == {
        "count": 4,
        "sum": 100,
        "average": 25,
        "minimum": 10,
        "maximum": 40,
    }
