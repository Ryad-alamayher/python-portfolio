# ip_check.py


def is_valid_part(part):
    """Return True if part has only digits and its value is 255 or less."""
 
    return part.isdecimal() and int(part) <= 255


