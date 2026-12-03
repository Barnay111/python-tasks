from mailbox_core import RegexExtractor, run_task

SENDER_DOMAINS = RegexExtractor(r"^From: \S+?@([\w.-]+)", title="Доменов отправителей")

if __name__ == "__main__":
    run_task(SENDER_DOMAINS)
