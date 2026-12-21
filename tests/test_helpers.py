
import pytest

from src.data_helpers.helpers import (
    clean_text,
    remove_duplicates,
    calculate_average
)


# Test 1: Clean text
def test_clean_text():
    assert clean_text("  HELLO   WORLD  ") == "hello world"


# Test 2: Remove duplicates
def test_remove_duplicates():
    assert remove_duplicates([1, 2, 2, 3, 1]) == [1, 2, 3]


# Test 3: Calculate average
def test_calculate_average():
    assert calculate_average([10, 20, 30]) == 20


# Test 4: Empty list exception
def test_calculate_average_empty_list():
    with pytest.raises(ValueError):
        calculate_average([])


# Test 5: Empty text
def test_clean_empty_text():
    assert clean_text("   ") == ""
