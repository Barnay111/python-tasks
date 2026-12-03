from mailbox_core import RegexExtractor, run_task

CONFIDENCES = RegexExtractor(r"^X-DSPAM-Confidence:\s*(\d+\.\d+)", title="Значений X-DSPAM-Confidence")

if __name__ == "__main__":
    run_task(CONFIDENCES)
