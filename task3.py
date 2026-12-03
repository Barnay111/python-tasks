import re

from mailbox_core import CountMatching, run_task

MESSAGE_START = re.compile(r"^From \S+@\S+")
COUNT_MESSAGES = CountMatching(lambda line: bool(MESSAGE_START.match(line)), title="Писем в архиве")

if __name__ == "__main__":
    run_task(COUNT_MESSAGES)
