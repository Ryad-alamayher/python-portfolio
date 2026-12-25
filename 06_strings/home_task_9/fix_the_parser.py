# fix_the_parser.py


LINE = "09:02 FAILED user=Admin ip=192.0.2.7"


def get_time(line):
    """Return the time: the first 5 characters."""

    # semantic: 0:4 only takes 4 chars, changed to 0:5 to get the full time
    return line[0:5]


def get_user(line):
    """Return the user name in lowercase."""

    start = line.find("user=") + 5
    end = line.find(" ", start)
    user = line[start:end]

    # semantic: lower() does not change user, so I saved it back
    user = user.lower()
    return user


def is_failed(line):
    """Return True if the line reports a failed login."""

    # semantic: failed should be uppercase FAILED like in the log
    return "FAILED" in line


def hide_first(user):
    """Return user with its first letter replaced by *."""

    # runtime: cannot change a string directly, so I built a new one
    user = "*" + user[1:]

    return user




print(f"Time: {get_time(LINE)}")
print(f"User: {get_user(LINE)}")
print(f"Failed: {is_failed(LINE)}")
print(f"Hidden: {hide_first('admin')}")
# runtime: len() is a function not a method, changed to len(LINE)
print(f"Length: {len(LINE)}")