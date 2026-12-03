import ipaddress

from mailbox_core import RegexExtractor, UniqueCounted, run_task

OCTET = r"(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)"
IPV4 = rf"(?<![\d.]){OCTET}(?:\.{OCTET}){{3}}(?!\.?\d)"

UNIQUE_IPS = UniqueCounted(
    RegexExtractor(IPV4, title="IP", line_filter=lambda line: line.startswith("Received:")),
    title="Уникальных IP-адресов",
    sort_key=ipaddress.IPv4Address,
)

if __name__ == "__main__":
    run_task(UNIQUE_IPS)
