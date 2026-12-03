from mailbox_core import RegexExtractor, UniqueCounted, run_task

UNIQUE_DOMAINS = UniqueCounted(
    RegexExtractor(r"^From: \S+?@([\w.-]+)", title="домены"),
    title="Уникальных доменов",
    sort_key=str.lower,
)

if __name__ == "__main__":
    run_task(UNIQUE_DOMAINS)
