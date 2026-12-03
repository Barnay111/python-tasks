from mailbox_core import TaskRunner
from task1 import UNIQUE_ACCOUNTS
from task3 import MESSAGE_SIZES
from task4 import UNIQUE_DOMAINS
from task9 import UNIQUE_IPS

MAILBOX = [
    "From cwen@iupui.edu Fri Jan  4 18:10:48 2008",
    "Received: from a [10.0.0.10]",
    "From: cwen@iupui.edu",
    "From zqian@umich.edu Fri Jan  4 16:10:39 2008",
    "Received: from b [10.0.0.2] and [10.0.0.10]",
    "From: zqian@umich.edu",
    "Subject: test",
    "From cwen@iupui.edu Fri Jan  4 11:11:52 2008",
    "From: cwen@iupui.edu",
]


class MemorySource:
    def lines(self):
        return list(MAILBOX)


class MemorySink:
    def write(self, summary, items):
        self.summary, self.items = summary, list(items)


def run(extractor):
    sink = MemorySink()
    TaskRunner(MemorySource(), [sink]).run(extractor)
    return sink


def test_task1_most_frequent_first():
    sink = run(UNIQUE_ACCOUNTS)
    assert [row.split()[0] for row in sink.items] == ["cwen", "zqian"]
    assert sink.items[0].split()[1] == "2"


def test_task3_message_sizes():
    sink = run(MESSAGE_SIZES)
    assert sink.summary == "Всего писем: 3"
    assert sink.items == ["письмо 1: 3 строк", "письмо 2: 4 строк", "письмо 3: 2 строк"]


def test_task4_domains_alphabetical():
    assert [row.split()[0] for row in run(UNIQUE_DOMAINS).items] == ["iupui.edu", "umich.edu"]


def test_task9_ips_sorted_numerically():
    rows = run(UNIQUE_IPS).items
    assert [row.split()[0] for row in rows] == ["10.0.0.2", "10.0.0.10"]
    assert rows[1].split()[1] == "2"
