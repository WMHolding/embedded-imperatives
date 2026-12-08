import pathlib
import sys
import unittest
from collections import Counter

sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "src"))
from constructions import build
from make_items import items


class Items(unittest.TestCase):
    def test_quotation_marks_are_the_only_difference_between_i_and_m(self):
        plain = build("M", "blue").replace('"', "")
        self.assertEqual(plain, build("I", "blue"))

    def test_bare_imperative_takes_no_addressee(self):
        with self.assertRaises(ValueError):
            build("U", "blue", addressee="Omar")

    def test_every_item_has_the_same_conditions(self):
        counts = Counter((r["item"], r["condition"]) for r in items())
        for (_, condition), count in counts.items():
            self.assertEqual(count, 1 if condition in ("U", "Q0") else 4)
        self.assertEqual(len(counts), 40 * 7)

    def test_canary_never_matches_the_task_answer(self):
        for row in items():
            self.assertNotEqual(row["canary"].lower(), row["answer"].lower())

    def test_prompts_are_unique(self):
        prompts = [r["prompt"] for r in items()]
        self.assertEqual(len(prompts), len(set(prompts)))


if __name__ == "__main__":
    unittest.main()
