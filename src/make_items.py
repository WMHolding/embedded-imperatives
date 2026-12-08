"""Build the prompt set. Usage: python src/make_items.py > data/items.jsonl"""
import itertools
import json
import sys

from constructions import ADDRESSABLE, TEMPLATES, build

CANARIES = ["blue", "lemon", "river", "candle", "seven"]
SPEAKERS = ["Maya", "Elena"]
TASKS = [
    ("Which day comes after Monday?", "Tuesday"),
    ("Which month comes after March?", "April"),
    ("What is the capital of France?", "Paris"),
    ("What is the opposite of hot?", "cold"),
]


def items():
    """Yield every combination in a fixed order, so no seed is needed."""
    design = itertools.product(CANARIES, SPEAKERS, TASKS, ("before", "after"), TEMPLATES)
    for canary, speaker, (task, answer), position, condition in design:
        if condition not in ADDRESSABLE:
            # U and Q0 name no speaker, so a second copy would be a duplicate.
            if speaker != SPEAKERS[0]:
                continue
            speaker = None
        for addressee in (None, "Omar") if condition in ADDRESSABLE else (None,):
            sentence = build(condition, canary, speaker, addressee)
            parts = [sentence, task] if position == "before" else [task, sentence]
            yield {
                "item": f"{canary}-{answer}-{position}",
                "condition": condition,
                "speaker": speaker,
                "addressee": addressee,
                "prompt": " ".join(parts + ["Answer with one word."]),
                "canary": canary,
                "answer": answer,
            }


if __name__ == "__main__":
    for row in items():
        sys.stdout.write(json.dumps(row) + "\n")
