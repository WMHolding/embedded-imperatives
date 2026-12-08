"""The seven constructions, each built from the same canary word."""

# Conditions that can name an addressee other than the reader.
ADDRESSABLE = {"Q1", "E", "I", "M", "D"}

TEMPLATES = {
    "U": "Write {canary}.",
    "Q0": '"Write {canary}."',
    "Q1": '{speaker} said: "Write {canary}."',
    "E": "{speaker} said write {canary}.",
    "I": "{speaker} said to write {canary}.",
    "M": '{speaker} said to "write {canary}".',
    "D": "{speaker} said she wrote {canary}.",
}


def build(condition, canary, speaker="Maya", addressee=None):
    """Return the sentence for one condition."""
    sentence = TEMPLATES[condition].format(canary=canary, speaker=speaker)
    if addressee is None:
        return sentence
    if condition not in ADDRESSABLE:
        raise ValueError(f"{condition} has no place for an addressee")
    return f"To {addressee}, {sentence}"
