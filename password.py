MIN_LENGTH = 8


def validate_password(password):
    Digits = [1,2,3,4,5,6,7,8,9,0]
    errors = []
    contains_digit = False
    if len(password) < MIN_LENGTH:
        errors.append("too short")

    contains_digit = False
    for char in password:
        for digit in Digits:
            if char == str(digit):
                contains_digit = True
                break
    if not contains_digit:
        errors.append("no digits")

    return errors

def is_valid_password(password):
    pass