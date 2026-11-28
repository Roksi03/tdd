from fizzbuzz import fizz_buzz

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