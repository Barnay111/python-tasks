from mailbox_core import TaskRunner
from task1 import SENDER_ACCOUNTS
from task3 import COUNT_MESSAGES
from task4 import SENDER_DOMAINS
from task5 import CONFIDENCES
from task9 import RECEIVED_IPS

MAILBOX = [
    "From wagnermr@iupui.edu Fri Jan  4 18:10:48 2008",
    "Received: from murder (mail.umich.edu [141.211.14.90])",
    "Received: from x ([999.1.1.1]) by y [127.0.0.1]",
    "	by host [10.0.0.1]",
    "From: wagnermr@iupui.edu",
    "X-DSPAM-Confidence: 0.7558",
    "From zqian@umich.edu Fri Jan  4 16:10:39 2008",
    "From: zqian@umich.edu",
    "X-DSPAM-Confidence: 0.6178",
]


class MemorySource:
    def lines(self):
        return list(MAILBOX)


class MemorySink:
    items = None

    def write(self, summary, items):
        self.items = list(items)


def run(extractor):
    sink = MemorySink()
    TaskRunner(MemorySource(), [sink]).run(extractor)
    return sink.items


def test_task1_accounts():
    assert run(SENDER_ACCOUNTS) == ["wagnermr", "zqian"]


def test_task3_message_count():
    assert run(COUNT_MESSAGES) == ["2"]


def test_task4_domains():
    assert run(SENDER_DOMAINS) == ["iupui.edu", "umich.edu"]


def test_task5_confidences():
    assert run(CONFIDENCES) == ["0.7558", "0.6178"]


def test_task9_only_valid_ips_from_received_lines():
    assert run(RECEIVED_IPS) == ["141.211.14.90", "127.0.0.1"]
