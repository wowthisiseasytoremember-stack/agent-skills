import contextlib
import io
import unittest

from humanizer_scorer import phrase_counts, score_humanity, print_report


class EditorialSignalsTests(unittest.TestCase):
    def test_longest_nonoverlapping_phrase(self):
        self.assertEqual(phrase_counts("Delve into details", ["delve", "delve into"]), [("delve into", 1)])
        result = score_humanity("Delve into details.")
        self.assertEqual(result["sections"]["ai_vocabulary"]["ai_word_hits"], 1)

    def test_word_boundaries(self):
        self.assertEqual(phrase_counts("revitalize landscapes ensure", ["vital", "landscape", "ensure"]), [("ensure", 1)])
        self.assertEqual(score_humanity("revitalize landscapes")["sections"]["ai_vocabulary"]["ai_word_hits"], 0)

    def test_case_and_repetitions(self):
        self.assertEqual(phrase_counts("Robust robust ROBUST", ["robust"]), [("robust", 3)])

    def test_empty_phrase_list(self):
        self.assertEqual(phrase_counts("anything", []), [])

    def test_duplicate_phrase_list(self):
        self.assertEqual(phrase_counts("robust", ["robust", "robust"]), [("robust", 1)])

    def test_report_is_not_an_authorship_verdict(self):
        for sample in ("", "A short note.", "It is important to note that uncertainty remains."):
            result = score_humanity(sample)
            self.assertEqual(result["label"], "Editorial review signals only")
            self.assertEqual(result["score_version"], "legacy-heuristic-v2")
            self.assertIn("humanity_score", result)  # deprecated compatibility field
            self.assertIn("Not an authorship probability", result["interpretation"])
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                print_report(result)
            self.assertIn("Not an authorship probability", output.getvalue())
            self.assertNotIn("HUMANITY SCORE", output.getvalue())
            self.assertNotIn("full rewrite", output.getvalue())


if __name__ == "__main__":
    unittest.main()
