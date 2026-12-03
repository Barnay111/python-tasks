from typing import Sequence

from mailbox_core import Extractor, run_task


class MessageSizes(Extractor):
    title = "Всего писем"

    def extract(self, lines: Sequence[str]) -> list[str]:
        starts = [index for index, line in enumerate(lines) if line.startswith("From ")]
        bounds = starts + [len(lines)]
        sizes = [end - begin for begin, end in zip(bounds, bounds[1:])]
        return [f"письмо {number}: {size} строк" for number, size in enumerate(sizes, start=1)]


MESSAGE_SIZES = MessageSizes()

if __name__ == "__main__":
    run_task(MESSAGE_SIZES)
