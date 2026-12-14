# The excuse shifts blame with evidence: a 0.3-second snooze reflex.
# Concrete clock detail (7:00, snooze button) keeps it in the clock's voice.
# The closing twist, awake enough to choose, is the quotable punchline.
import os

TEXT = "I rang at 7:00; your thumb found my snooze button in 0.3 seconds, so somebody in that bed was awake enough to make choices."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
