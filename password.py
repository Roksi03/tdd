MIN_LENGTH = 8


def validate_password(password):

    errors = []

    if len(password) < MIN_LENGTH:
        errors.append("too short")

    if not any(char.isdigit() for char in password):
        errors.append("no digits")

    if not any(char.isupper() for char in password):
        errors.append("no uppercase letters")

    return errors

def is_valid_password(password):
    pass