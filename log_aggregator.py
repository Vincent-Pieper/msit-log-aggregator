LOG_FILE_CONTENT = """
*.amazon.co.uk    89
*.doubleclick.net    139
*.fbcdn.net    212
*.in-addr.arpa    384
*.l.google.com    317
1.client-channel.google.com    110
6.client-channel.google.com    45
a.root-servers.net    1059
apis.google.com    43
clients4.google.com    71
clients6.google.com    81
connect.facebook.net    68
edge-mqtt.facebook.com    56
graph.facebook.com    150
mail.google.com    128
mqtt-mini.facebook.com    47
ssl.google-analytics.com    398
star-mini.c10r.facebook.com    46
staticxx.facebook.com    48
www.facebook.com    178
www.google.com    162
www.google-analytics.com    127
www.googleapis.com    87
"""


def separate_entries() -> list[str]:
    """Split the log content into individual entries."""
    return LOG_FILE_CONTENT.split("\n")


def clean_entries(entries: list[str]) -> dict[str, int]:
    """Clean all log entries and return aggregated domain access counts."""
    domain_dict = {}
    for entry in entries:
        if entry == "":
            continue
        clean_entry(entry, domain_dict)
    return domain_dict


def clean_entry(entry: str, domain_dict: dict[str, int]) -> None:
    """Clean one log entry and add its access count to the domain dictionary."""
    domain_name, domain_access_str = entry.split()
    domain_access = int(domain_access_str)
    cleaned_domain = clean_domain_name(domain_name)
    add_domain_to_dict(cleaned_domain, domain_access, domain_dict)


def clean_domain_name(domain_name: str) -> str:
    """
    Return the main domain name using the assignment-specific rules.

    Domains normally use the last two levels. Domains ending in
    .co.xx or .com.xx use the last three levels.
    """
    domain_parts = domain_name.split(".")

    if domain_parts[-2] in ("co", "com"):
        return ".".join(domain_parts[-3:])

    return ".".join(domain_parts[-2:])


def add_domain_to_dict(
    cleaned_domain: str,
    domain_access: int,
    domain_dict: dict[str, int]
) -> None:
    """Add a domain access count to the aggregated domain dictionary."""
    if cleaned_domain in domain_dict:
        domain_dict[cleaned_domain] += domain_access
    else:
        domain_dict[cleaned_domain] = domain_access


def get_user_filter() -> int:
    """Ask the user for the minimum number of accesses to display."""
    while True:
        try:
            user_input = input("Please provide the minimum requirement for each domain: ")
            return int(user_input)
        except ValueError:
            if user_input == "":
                return 0
            print("please provide a number")
            continue


def show_domains(domain_dict: dict[str, int], user_input: int) -> str:
    """Return the filtered and sorted domains as a formatted string."""
    final_domains = sorted(
        [(domain, calls) for domain, calls in domain_dict.items() if calls >= user_input ],
        key=lambda x: (-x[1], x[0]))
    final_string = ""
    for domain, calls in final_domains:
        final_string += (f"{domain} ({calls})\n")
    return final_string


def main():
    """Run the log aggregation program."""
    entries = separate_entries()
    domain_dict = clean_entries(entries)
    user_input = get_user_filter()
    final_string = show_domains(domain_dict, user_input)
    print(final_string)


if __name__ == "__main__":
    main()