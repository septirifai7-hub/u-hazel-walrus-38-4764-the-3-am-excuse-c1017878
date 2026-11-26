"""Entry for "The 3 AM Excuse".

The bounty asks for a single line under 200 characters: the most
creative excuse a hardware wallet gives for refusing to sign a
transaction at 3 AM, in the device's own voice.

The line below gives the wallet a personality — a small, tired device
that guards its sleep the way it guards its keys — and turns the
refusal into a judgement on the hour itself: nothing good is ever
signed at 3 AM, and the wallet would rather be the villain than the
witness to a decision its owner will regret by morning.
"""

ENTRY = (
    "It's 3 AM. I don't sign after midnight \u2014 my seed phrase needs "
    "its beauty sleep, and your 3 AM ideas need a witness, not a wallet."
)


def get_entry():
    """Return the entry line exactly as it should be judged."""
    return ENTRY


def write_entry():
    """Write the entry to the output directory and return its path."""
    import os

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(get_entry())
    return path


def main():
    path = write_entry()
    print(f"Wrote entry to {path}")


if __name__ == "__main__":
    main()
