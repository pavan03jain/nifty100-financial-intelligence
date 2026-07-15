import pytest
from src.etl.normaliser import normalize_year, normalize_ticker

# 20 Edge Cases for normalize_year
@pytest.mark.parametrize("input_year, expected", [
    ("FY23", 2023),
    ("2022-23", 2023),
    ("Mar-23", 2023),
    ("23", 2023),
    ("2023", 2023),
    (2023, 2023),
    ("FY2024", 2024),
    ("March 2022", 2022),
    ("Q4-21", 2021),
    (" 2025 ", 2025),
    ("FY 20", 2020),
    ("2019-2020", 2020),
    ("18-19", 2019),
    ("Yr22", 2022),
    ("Year ending Mar 23", 2023),
    ("2021/22", 2022),
    (2018.0, 2018), 
    ("Invalid", None),
    (None, None),
    ("", None)
])
def test_normalize_year(input_year, expected):
    assert normalize_year(input_year) == expected

# 15 Edge Cases for normalize_ticker
@pytest.mark.parametrize("input_ticker, expected", [
    (" RELIANCE ", "RELIANCE"),
    ("tcs", "TCS"),
    ("HDFC BANK LTD.", "HDFCBANK"),
    ("INFY LIMITED", "INFY"),
    ("BAJAJ-FIN", "BAJAJFIN"),
    ("TATAMOTORS", "TATAMOTORS"),
    (" ITC Ltd", "ITC"),
    ("WIPRO.", "WIPRO"),
    ("L&T", "LT"), # Testing special character removal
    ("M&M", "MM"),
    (" ICICI BANK ", "ICICIBANK"),
    ("ADANIPORTS ", "ADANIPORTS"),
    (1234, "1234"), # Edge case: numeric ticker passed as int
    (None, ""),
    ("", "")
])
def test_normalize_ticker(input_ticker, expected):
    assert normalize_ticker(input_ticker) == expected