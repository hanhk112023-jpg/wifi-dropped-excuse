"""The Wi-Fi explains, in its own voice, why it dropped the connection.

The router is the speaker: it blinked, counted fourteen devices, the
neighbour's microwave and forty-seven open tabs, and picked the only
reboot that buys it a moment alone. One line, inside the 200-character
limit, with the twist saved for the end.
"""

import os

EXCUSE = (
    "I didn't drop you; I blinked, saw 14 devices, the neighbour's "
    "microwave and your 47 tabs, and picked the one reboot that "
    "buys me a moment alone."
)


def main():
    line = " ".join(EXCUSE.split())
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line
    print(line)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
