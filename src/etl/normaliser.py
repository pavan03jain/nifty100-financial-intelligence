import re
import math

def normalize_year(year_input) -> int:
    """
    Normalizes various financial year formats to a standard integer (e.g., 2023).
    Handles: 'FY23', '2022-23', '23', 'Mar-23', 2023, 2018.0, etc.
    """
    if not year_input or (isinstance(year_input, float) and math.isnan(year_input)):
        return None
        
    # If Excel passes a float like 2018.0, cast it to an int first
    if isinstance(year_input, float):
        year_input = int(year_input)
        
    year_str = str(year_input).strip().upper()
    
    # Extract the last two digits or full 4 digits
    match = re.search(r'(\d{4}|\d{2})$', year_str)
    if match:
        val = match.group(1)
        if len(val) == 2:
            return 2000 + int(val)
        elif len(val) == 4:
            return int(val)
            
    return None

def normalize_ticker(ticker_input) -> str:
    """
    Cleans and normalizes ticker symbols to a standard format without spaces.
    Handles: ' RELIANCE ', 'tcs', 'HDFC BANK LTD.', 'BAJAJ-FIN', etc.
    """
    if not ticker_input:
        return ""
        
    ticker = str(ticker_input).strip().upper()
    
    # Strip common corporate suffixes that pollute the primary ticker name
    suffixes_to_remove = [' LTD.', ' LTD', ' LIMITED']
    for suffix in suffixes_to_remove:
        if ticker.endswith(suffix):
            ticker = ticker[:-len(suffix)].strip()
            
    # Remove all spaces and non-alphanumeric characters (e.g., hyphens)
    # This ensures "HDFC BANK" and "HDFC-BANK" both become "HDFCBANK"
    ticker = re.sub(r'[^A-Z0-9]', '', ticker)
    
    return ticker