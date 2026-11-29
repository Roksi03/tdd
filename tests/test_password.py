from password import validate_password

def test_valid_password_returns_empty_list():
    assert validate_password("Abcdef1!") == []

def test_password_too_short():
    assert validate_password("aDd1!") == ["too short"]

def test_password_no_digits():
    assert validate_password("aBcdaaasdr") == ["no digits"]

def test_password_contains_no_uppercase_letters():
    assert validate_password("abcdeawdd12") == ["no uppercase letters"]
