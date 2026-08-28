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
    return LOG_FILE_CONTENT.split("\n")


def clean_entries(entries: list[str]):
    domain_dict = {}
    for entry in entries:
        if entry == "":
            continue
        clean_entry(entry, domain_dict)


def clean_entry(entry: str, domain_dict):
    domain_name, domain_access_str = entry.split()
    domain_access = int(domain_access_str)
    cleaned_domain = clean_domain_name(domain_name)
    add_domain_to_dict(cleaned_domain, domain_access, domain_dict)
    print(domain_dict)


def clean_domain_name(domain_name: str) -> str:
    """Return the main domain name."""
    domain_parts = domain_name.split(".")

    if domain_parts[-2] in ("co", "com"):
        return ".".join(domain_parts[-3:])

    return ".".join(domain_parts[-2:])


def add_domain_to_dict(cleaned_domain, domain_access, domain_dict) -> None:
    if cleaned_domain in domain_dict:
        domain_dict[cleaned_domain] += domain_access
    else:
        domain_dict[cleaned_domain] = domain_access


def count_domains(log_file, min_hits):
    pass


def main():
  # print(LOG_FILE_CONTENT)
  entries = separate_entries()

  clean_entries(entries)


if __name__ == "__main__":
  main()
