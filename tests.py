import pytest
from part_1.py import calculate_interest

#VALID CALCULATIONS

def test_zero_deposit():
    assert calculate_interest(0) == "0.00"

def test_tier1_only():
    # 1000 @ 3% = 30
    assert calculate_interest(1000) == "30.00"


def test_tier2_full():
    # 1000 @ 3% = 30
    # 10000 @ 3.5% = 350
    assert calculate_interest(11000) == "380.00"

def test_tier3_full():
    # 1000 @ 3% = 30
    # 10000 @ 3.5% = 350
    # 89000 @ 4% = 3560
    assert calculate_interest(100000) == "3940.00"

def test_tier4():
    # 120000 example
    # +20000 @ 4.5% = 900
    assert calculate_interest(120000) == "4840.00"

def test_float_input():
    result = calculate_interest(5000.75)
    assert isinstance(result, str)
    assert result.count('.') == 1

#BOUNDARY TESTING

@pytest.mark.parametrize("deposit, expected", [
    (1000, "30.00"),
    (1001, "30.04"),      
    (11000, "380.00"),
    (11001, "380.04"),    
    (100000, "3940.00"),
    (100001, "3940.05"),  
])
def test_boundaries(deposit, expected):
    assert calculate_interest(deposit) == expected

#ERROR HANDLING TESTS

def test_string_input():
    with pytest.raises(ValueError, match="Deposit must not be a string."):
        calculate_interest("1000")

def test_boolean_input_true():
    with pytest.raises(ValueError, match="Deposit must not be a Boolean."):
        calculate_interest(True)

def test_boolean_input_false():
    with pytest.raises(ValueError, match="Deposit must not be a Boolean."):
        calculate_interest(False)

def test_negative_input():
    with pytest.raises(ValueError, match="Deposit cannot be negative."):
        calculate_interest(-500)

#TYPE VALIDATION EDGE CASES

@pytest.mark.parametrize("invalid_input", [
    None,
    [1000],
    {"amount": 1000},
    (1000,),
])
def test_invalid_types(invalid_input):
    with pytest.raises(ValueError):
        calculate_interest(invalid_input)

#BEHAVIOUR TEST

def test_interest_increases_with_deposit():
    assert calculate_interest(5000) < float(calculate_interest(6000))

#FORMAT VALIDATION

def test_output_format():
    result = calculate_interest(12345)
    
    # Must be string
    assert isinstance(result, str)
    
    # Must have 2 decimal places
    assert result.split(".")[1].isdigit()
    assert len(result.split(".")[1]) == 2