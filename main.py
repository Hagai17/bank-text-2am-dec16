"""Write the 2 A.M. bank-text one-liner to /output/entry.txt.

The message is composed from three fixed parts -- the balance alert,
the late-night purchase, and the bank's deadpan congratulations --
so the exact wording stays easy to audit in one place. The output is
fully deterministic: no clock, no network, no randomness.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# The figures behind the joke. DUCK_COUNT is shared by the purchase
# report and the closing remark so the two can never drift apart.
BALANCE = "$9.08"
PURCHASE_AMOUNT = "$41.67"
DUCK_COUNT = 300


def balance_alert() -> str:
    """The bank introduces itself through the remaining balance."""
    return f"Hi, it's your balance: {BALANCE}."


def purchase_report() -> str:
    """The 2:07 A.M. transaction that caused the damage."""
    return (
        f"At 2:07 A.M. you spent {PURCHASE_AMOUNT} "
        f"on {DUCK_COUNT} tiny plastic ducks."
    )


def closing_remark() -> str:
    """The bank's verdict on its new dependents."""
    return f"Congratulations, we now have {DUCK_COUNT} dependents."


def compose_message() -> str:
    """Join the three parts into the single-line bank text."""
    return " ".join((balance_alert(), purchase_report(), closing_remark()))


def write_entry(path: Path = OUTPUT_PATH) -> None:
    """Write the message plus a trailing newline, creating /output."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(compose_message() + "\n", encoding="utf-8")


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
