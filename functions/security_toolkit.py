#security_toolkit.py


MIN_LENGTH = 8


def border(width):
    """Print the top or bottom border of the box."""
    print("+" + "-" * (width + 2) + "+")


def show_box(text):
    """Print the given text inside a box."""
    width = len(text)
    border(width)
    print("| " + text + " |")
    border(width)



def show_menu():
    """Display the main menu."""
    print("SECURITY TOOLKIT")
    print("1. Check a port")
    print("2. Check a password")
    print("3. PIN guessing time")
    print("q. Quit")
