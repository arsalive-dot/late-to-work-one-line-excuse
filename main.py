import os

ENTRY = (
    "Late Again? is the excuse generator that turns a chaotic morning into a calm, "
    "boss-ready message in seconds. Choose what really happened — a cancelled train, "
    "a sick toddler, a burst pipe — pick apologetic, funny or deadpan, and get a "
    "polished one-liner tailored to your manager, start "
    "time and commute. Save proven favourites, set a send reminder, and copy to "
    "email, Slack or WhatsApp in one tap. Download Late Again? and walk in late "
    "sounding prepared."
)


def main():
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
