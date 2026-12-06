import os

LINE = (
    "My codebase gives off a haunted group-project vibe: it passes the demo, "
    "nobody owns the cron job, and every TODO is addressed to someone who "
    "graduated in 2019."
)


def main():
    assert 1 <= len(LINE) <= 199
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
