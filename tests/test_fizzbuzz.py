import pytest

from fizzbuzz import fizz_buzz
""""

def test_returns_numer_as_text():
    assert fizz_buzz(1) == "1"

def test_returns_number_as_text():
    assert fizz_buzz(2) == "2"

def test_returns_fizz_for_multiple_of_3():
    assert fizz_buzz(3) == "Fizz"

def test_returns_buzz_for_multiple_of_5():
    assert fizz_buzz(5) == "Buzz"

def test_returns_fizzbuzz_for_multiple_of_15():
    assert fizz_buzz(15) == "FizzBuzz"

"""

@pytest.mark.parametrize("number,expected",[
    (1,"1"),(2,"2"),(4,"4"),
    (3,"Fizz"),(5,"Buzz"),(6,"Fizz"),
    (9,"Fizz"),(10,"Buzz"),
    (15,"FizzBuzz"),(30,"FizzBuzz"),


])

def test_fizz_buzz(number,expected):
    assert fizz_buzz(number) == expected