from mailbox_core import RegexExtractor, run_task

SENDER_ACCOUNTS = RegexExtractor(r"^From: ([^@\s]+)@", title="Аккаунтов отправителей")

if __name__ == "__main__":
    run_task(SENDER_ACCOUNTS)
