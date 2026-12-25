# username_policy.py



MIN_LENGTH = 3
MAX_LENGTH = 12


def clean(username):
    """Return username stripped of outer spaces and in lowercase."""

    return username.strip().lower()


def bad_character(username):
    """Return the first character that is not a letter, digit, or _, or ""."""
    
    for ch in username:
        if not ch.isalnum() and ch != "_":
            return ch
    
    return ""