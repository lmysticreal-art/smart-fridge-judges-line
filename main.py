"""What Your Smart Fridge Judges You For at 2 AM - one line for make.fun.

At 2:07 AM, on the fourth visit, the fridge reports to the family
group chat: shredded cheese eaten by the handful in its glow, a
burglar who only steals dairy, and its own tired verdict last.
"""

import os
from pathlib import Path

# The harness reads /output/entry.txt; the env override only exists
# so the same program can be test-run outside the harness.
OUTPUT = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))

TEXT = (
    "2:07 AM, fourth visit: he's eating shredded cheese by the handful "
    "in my glow like a burglar who only steals dairy "
    "— family, I did my best."
)


def check(text: str) -> str:
    """Enforce the gate: one UTF-8 line of 1 to 180 characters."""
    text.encode("utf-8")
    if "\n" in text or not text.strip() or not 1 <= len(text) <= 180:
        raise ValueError("entry must be one line of 1 to 180 characters")
    # Beats that carry the joke: the 2 AM clock and fourth visit up
    # front (premise), the cheese handful in the fridge glow (scene),
    # the dairy-burglar simile (twist), and the verdict to the family
    # group chat closing the line (punchline last).
    for beat in ("2:07 AM", "fourth visit", "shredded cheese by the handful",
                 "in my glow", "burglar who only steals dairy",
                 "family, I did my best."):
        if beat not in text:
            raise ValueError(f"missing beat: {beat}")
    return text


def main() -> None:
    os.umask(0o022)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(check(TEXT) + "\n", encoding="utf-8")
    os.chmod(OUTPUT, 0o644)
    print(TEXT)


if __name__ == "__main__":
    main()
