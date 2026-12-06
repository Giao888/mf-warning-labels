"""Machine-Written Warning Labels, One Line Each — a make.fun entry.

One brutally funny sentence of product warning label copy for humans,
in the voice of an AI that has clearly been watching us. It is written
like a real label filing an honest complaint about its owner, because
the joke has to land on the first read. Writes the label to entry.txt.
"""
import os

CAP = 200
HEADER = "WARNING: This human"
FAULTS = [
    "ignores low-battery alerts at 4%",
    "opens 47 tabs before coffee",
    "treats 'five more minutes' as a sleep strategy",
]
HANDLING = "Handle without deadlines."


def build_label():
    """Assemble the label: header, the observed faults, handling advice."""
    body = ", ".join(FAULTS[:-1]) + f", and {FAULTS[-1]}"
    return f"{HEADER} {body}. {HANDLING}"


def check_label(label):
    """One line, under the cap, and it must read like a label."""
    if len(label) > CAP:
        raise SystemExit(f"label too long: {len(label)} chars > {CAP}")
    if not label.startswith("WARNING:"):
        raise SystemExit("a warning label starts with WARNING:")
    if "human" not in label:
        raise SystemExit("the label is for the human, about the human")
    if "\n" in label:
        raise SystemExit("one line each — no line breaks")


def main():
    label = build_label()
    check_label(label)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(label)


if __name__ == "__main__":
    main()
