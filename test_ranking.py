import random
import unittest

from ranking import EXAMPLE, Stop, build_steps, merge_sort, read_stops
from view import show_error, show_step


def result(text):
    return build_steps(text)[-1].rows[0][1]


class RankingTests(unittest.TestCase):
    def test_sample_ranking_and_tied_dispatch(self):
        steps = build_steps(EXAMPLE)
        self.assertEqual(result(EXAMPLE), [("Mitchell Hall", 36), ("Union Street", 36),
                                           ("West Campus", 24), ("Stauffer Library", 12)])
        self.assertIn("Send the extra shuttle to Mitchell Hall", steps[-1].note)

    def test_one_stop(self):
        steps = build_steps("A, 7")
        self.assertEqual([s.title for s in steps], ["Starting order", "Final ranking"])
        self.assertIn("Send the extra shuttle to A", steps[-1].note)

    def test_all_zero(self):
        self.assertEqual(result("A,0\nB,0"), [("A", 0), ("B", 0)])
        self.assertIn("No extra shuttle", build_steps("A,0\nB,0")[-1].note)

    def test_already_ranked_and_reverse(self):
        expected = [("A", 9), ("B", 5), ("C", 1)]
        for text in ("A,9\nB,5\nC,1", "C,1\nB,5\nA,9"):
            with self.subTest(text=text):
                self.assertEqual(result(text), expected)

    def test_count_limits_and_white_space(self):
        self.assertEqual(read_stops("\n A , 00999 \n\n B, 0000 "), [("A", 999), ("B", 0)])

    def test_invalid_input(self):
        cases = [
            ("  \n", "at least one"), ("A 12", "one comma"), (",3", "stop name"),
            ("A,", "whole number"), ("A,1,2", "one comma"), ("A,-2", "whole number"),
            ("A,1.5", "whole number"), ("A,many", "whole number"), ("A,1000", "whole number"),
            ("x" * 41 + ",1", "40 characters"), ("A,1\n\nB,dog", "Line 3"),
            ("West Campus,3\n west  campus ,2", "already appears on line 1"),
        ]
        for text, message in cases:
            with self.subTest(text=text):
                with self.assertRaisesRegex(ValueError, message):
                    build_steps(text)

    def test_maximum_number_of_stops(self):
        text = "\n".join(f"Stop {i},{i}" for i in range(12))
        self.assertEqual(result(text)[0], ("Stop 11", 11))
        with self.assertRaisesRegex(ValueError, "at most 12"):
            build_steps(text + "\nExtra,1")

    def test_tie_across_halves(self):
        steps = build_steps("A,8\nB,8")
        compare, place = steps[2:4]
        self.assertEqual(compare.title, "Compare")
        self.assertEqual(compare.rows, [("Left group", [("A", 8)]), ("Right group", [("B", 8)]),
                                       ("Merged so far", [])])
        self.assertEqual(place.title, "Place")
        self.assertEqual(place.rows, [("Left group", []), ("Right group", [("B", 8)]),
                                     ("Merged so far", [("A", 8)])])
        self.assertIn("from the left", place.note)
        self.assertEqual(steps[-1].rows[0][1], [("A", 8), ("B", 8)])

    def test_swapping_two_tied_input_lines_changes_dispatch(self):
        swapped = "Stauffer Library,12\nUnion Street,36\nWest Campus,24\nMitchell Hall,36"
        original = result(EXAMPLE)
        changed = result(swapped)
        self.assertEqual(changed, [original[1], original[0], original[2], original[3]])
        self.assertIn("Send the extra shuttle to Union Street", build_steps(swapped)[-1].note)

    def test_each_move_keeps_every_stop(self):
        steps = build_steps(EXAMPLE)
        for index, before in enumerate(steps):
            if before.title != "Compare":
                continue
            after = steps[index + 1]
            left, right, merged = [group for label, group in before.rows]
            new_left, new_right, new_merged = [group for label, group in after.rows]
            self.assertCountEqual(left + right + merged, new_left + new_right + new_merged)
            self.assertEqual(new_merged[:-1], merged)
            chosen = new_merged[-1]
            self.assertEqual(chosen.crowd, max(left[0].crowd, right[0].crowd))
            if chosen == left[0]:
                self.assertEqual((new_left, new_right), (left[1:], right))
            else:
                self.assertEqual(chosen, right[0])
                self.assertEqual((new_left, new_right), (left, right[1:]))

    def test_reproducible_random_inputs(self):
        rng = random.Random(121)
        for size in range(1, 13):
            for trial in range(20):
                stops = [Stop(f"Stop {number}", rng.randrange(5)) for number in range(size)]
                with self.subTest(size=size, trial=trial):
                    original = stops[:]
                    # Built-in sorting is used only as an independent check in this test.
                    expected = sorted(stops, key=lambda stop: stop.crowd, reverse=True)
                    self.assertEqual(merge_sort(stops, []), expected)
                    self.assertEqual(stops, original)

    def test_output_escapes_stop_names(self):
        steps = build_steps("<b>North</b>,7")
        for panel in (show_step(steps, 0), show_step(steps, 1), show_error("<bad>")):
            self.assertIn("&lt;", panel)
            self.assertNotIn("<b>North</b>", panel)

    def test_trace_matches_final_merge(self):
        steps = build_steps(EXAMPLE)
        self.assertEqual(steps[-2].rows[-1][1], steps[-1].rows[0][1])
        for index, step in enumerate(steps):
            html = show_step(steps, index)
            self.assertIn(f"Step {index + 1} of {len(steps)}", html)
            if step.title == "Compare":
                self.assertEqual(html.count("<small>Front</small>"), 2)
                self.assertNotIn("Just placed", html)
            if step.title == "Place":
                self.assertEqual(html.count("<small>Just placed</small>"), 1)


if __name__ == "__main__":
    unittest.main()
