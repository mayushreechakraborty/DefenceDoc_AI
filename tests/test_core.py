import unittest
from core import expand_acronyms, replace_acronyms, summarize_extractive

class TestDefenceDoc(unittest.TestCase):
    def test_aon_context(self):
        r = expand_acronyms("The procurement case received AoN after review.")
        self.assertEqual(r[0]["status"], "expanded")
        self.assertEqual(r[0]["expansion"], "Acceptance of Necessity")
    def test_unknown_context_abstains(self):
        r = expand_acronyms("The QR code is printed on the page.")
        self.assertEqual(r[0]["status"], "needs_context")
    def test_replacement(self):
        self.assertIn("GSQR (General Staff Qualitative Requirements)",
                      replace_acronyms("The equipment GSQR defines the qualitative requirement."))
    def test_summary_is_verbatim(self):
        source = "The committee met. The procurement case was reviewed. The vendor submitted a bid."
        result = summarize_extractive(source, 2)
        for sentence in result["selected_sentences"]:
            self.assertIn(sentence, source)
    def test_empty_summary(self):
        self.assertEqual(summarize_extractive(" ")["summary"], "")

if __name__ == "__main__":
    unittest.main()
