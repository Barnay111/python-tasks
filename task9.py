from mailbox_core import RegexExtractor, run_task

OCTET = r"(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)"
IPV4 = rf"(?<![\d.]){OCTET}(?:\.{OCTET}){{3}}(?!\.?\d)"

RECEIVED_IPS = RegexExtractor(
    IPV4,
    title="IP-адресов в Received",
    line_filter=lambda line: line.startswith("Received:"),
)

if __name__ == "__main__":
    run_task(RECEIVED_IPS)
