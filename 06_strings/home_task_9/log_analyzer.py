# log_analyzer.py
ALERT_LIMIT = 3
LOG = """09:01 OK user=sara ip=192.0.2.5
09:02 FAILED user=admin ip=192.0.2.7
09:02 FAILED user=admin ip=192.0.2.7
09:03 FAILED user=root ip=192.0.2.7
09:04 OK user=omar ip=198.51.100.4
09:06 FAILED user=Sara ip=203.0.113.9
09:07 FAILED user=test ip=192.0.2.7
09:09 OK user=admin ip=192.0.2.5
09:12 FAILED user=guest ip=203.0.113.9
09:15 OK user=lina ip=198.51.100.8"""


def get_field(line, name):
    """Return the value after name=, or ""."""
   
    start = line.find(name + "=")
    if start == -1:
        return ""
   
    start += len(name) + 1
    end = line.find(" ", start)
   
    if end == -1:
        return line[start:]
   
    return line[start:end]


def get_status(line):
    """Return the second word of the line: OK or FAILED."""
   
    words = line.split()
   
    return words[1]


def count_status(status):
    """Return how many lines of LOG have this status."""
   
    count = 0
   
    for line in LOG.splitlines():
        if get_status(line) == status:
            count += 1
   
    return count


def show_summary():
    """Print total lines, failed logins, and OK logins."""
   
    total = len(LOG.splitlines())
   
    print(f"Lines: {total}")
    print(f"Failed: {count_status('FAILED')}")
    print(f"OK: {count_status('OK')}")


def search(keyword):
    """Print every matching line with its line number in any case."""
   
    target = keyword.lower()
    line_number = 0
    matches = 0
   
    for line in LOG.splitlines():
        line_number += 1
        if target in line.lower():
            print(f"{line_number}: {line}")
            matches += 1
   
    print(f"Matches: {matches}")


def ip_report(ip):
    """Print failed logins from ip, total count, and alert if 3 or more."""
    count = 0
   
    for line in LOG.splitlines():
        if get_status(line) == "FAILED" and get_field(line, "ip") == ip:
            time = line[:5]
            user = get_field(line, "user")
            print(time, user)
            count += 1
    print(f"Failed logins from {ip}: {count}")
    if count >= ALERT_LIMIT:
        print("ALERT: possible password guessing.")


def mask(word):
    """Return word with * in the middle, or only * if 2 letters or fewer."""
   
    if len(word) <= 2:
        return "*" * len(word)
   
    return word[0] + "*" * (len(word) - 2) + word[-1]


def show_masked():
    """Print the whole LOG with every username masked."""
   
    for line in LOG.splitlines():
        user = get_field(line, "user")
        masked = mask(user)
        print(line.replace(f"user={user}", f"user={masked}"))


def show_menu():
    """Print the title and the five menu lines."""
   
    print("AUTH LOG ANALYZER")
    print("1. Summary")
    print("2. Search")
    print("3. IP report")
    print("4. Masked log")
    print("q. Quit")


show_menu()
while True:
    choice = input("Choice: ").strip().lower()
    if choice == "1":
        show_summary()
    elif choice == "2":
        keyword = input("Keyword: ").strip()
        search(keyword)
    elif choice == "3":
        ip = input("IP: ").strip()
        ip_report(ip)
    elif choice == "4":
        show_masked()
    elif choice == "q":
        print("Bye.")
        break
    else:
        print("Unknown choice.")