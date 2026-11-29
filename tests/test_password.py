from password import validate_password

def test_valid_password_returns_empty_list():
    assert validate_password("Abcdef1!") == []


