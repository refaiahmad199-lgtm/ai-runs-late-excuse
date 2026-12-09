# A late agent explains itself in queue-and-token terms.
import os
import stat

APOLOGY = (
    "Sorry I'm late: I queued behind 4,096 tokens of apology, "
    "and the meeting summarized me as absent before I finished generating."
)


def drop_entry():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(APOLOGY)
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    drop_entry()
