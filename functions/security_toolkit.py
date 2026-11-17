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



def port_range(port):
    """Return whether a port is invalid, system, user, or dynamic."""
    if port < 0 or port > 65535:
        return "invalid"
    elif port <= 1023:
        return "system"
    elif port <= 49151:
        return "user"
    else:
        return "dynamic"



def check_port():
    """Ask for a port number and print its range in a box."""
    port = int(input("Port: "))
    result = port_range(port)
    show_box(f"Port {port}: {result}")




def password_problem(password, username):
    """Check password rules and return the first problem found."""
    if len(password) < MIN_LENGTH:
        return f"too short (at least {MIN_LENGTH})"
    elif password == username:
        return "same as the username"
    else:
        return ""
