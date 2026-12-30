import tempfile
import unittest
from pathlib import Path

from docs_quality import audit, references


SVG = '<svg xmlns="http://www.w3.org/2000/svg"><title>Case</title><desc>Example</desc></svg>'


class QualityCheckTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.write("README.md", "[ES](README.es.md)\n\n## Overview\n")
        self.write("README.es.md", "[EN](README.md)\n\n## Visión general\n")
        self.write("media/example.en.svg", SVG)
        self.write("media/example.es.svg", SVG)

    def write(self, name, content):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def test_valid_pairs_fragments_and_responsive_sources(self):
        self.write("README.md", "[ES](README.es.md#visi%C3%B3n-general)\n"
                   '<source srcset="media/example.en.svg 1x, media/example.es.svg 2x">\n'
                   '[Source](https://example.invalid/no-network)')
        stats, errors = audit(self.root)
        self.assertEqual(errors, [])
        self.assertEqual(stats, {"Markdown files": 2, "local references": 4,
                                 "reciprocal language pairs": 1, "SVG files": 2})

    def test_missing_and_case_mismatch_links(self):
        self.write("README.md", "[ES](README.es.md)\n[No](missing.md)\n[Bad case](media/Example.en.svg)")
        _, errors = audit(self.root)
        self.assertEqual(len(errors), 2)
        self.assertTrue(all("missing or case-mismatched" in error for error in errors))

    def test_wrong_fragment_and_missing_language_backlink(self):
        self.write("README.md", "[ES](README.es.md#nonexistent)")
        self.write("README.es.md", "# Visión general")
        _, errors = audit(self.root)
        self.assertEqual(len(errors), 2)
        self.assertTrue(any("missing Markdown anchor" in error for error in errors))
        self.assertTrue(any("missing reciprocal language link" in error for error in errors))

    def test_outside_repository_rejected(self):
        self.write("README.md", "[ES](README.es.md)\n[Outside](../parent.md)")
        _, errors = audit(self.root)
        self.assertEqual(len(errors), 1)
        self.assertIn("outside repository", errors[0])

    def test_invalid_svg_and_missing_variant(self):
        self.write("media/example.en.svg", "<svg><bad")
        (self.root / "media/example.es.svg").unlink()
        _, errors = audit(self.root)
        self.assertTrue(any("invalid SVG XML" in error for error in errors))
        self.write("media/example.en.svg", SVG)
        _, errors = audit(self.root)
        self.assertTrue(any("missing language SVG" in error for error in errors))

    def test_svg_missing_accessible_description(self):
        self.write("media/example.en.svg", '<svg xmlns="http://www.w3.org/2000/svg"><title>Case</title></svg>')
        _, errors = audit(self.root)
        self.assertTrue(any("SVG missing nonempty desc" in error for error in errors))

    def test_draft_marker_in_practical_case_comment(self):
        self.write("guides/practical-cases.en.md", "[ES](practical-cases.es.md)\n<!-- TODO: fill later -->")
        self.write("guides/practical-cases.es.md", "[EN](practical-cases.en.md)\nTodo es ficticio.")
        _, errors = audit(self.root)
        self.assertEqual(len(errors), 1)
        self.assertIn("unresolved draft marker", errors[0])

    def test_fenced_examples_not_mistaken_for_links(self):
        markdown = "[Actual](README.md)\n```md\n[Example](not-real.md)\n```\n"
        self.assertEqual(references(markdown), ["README.md"])

    def test_explicit_practical_lab_links_match_reader_language(self):
        lab = "experiments/practical-cases/"
        self.write(lab + "README.md", "[ES](README.es.md)\n")
        self.write(lab + "README.es.md", "[EN](README.md)\n")
        self.write("README.md", "[ES](README.es.md)\n[Lab](" + lab + "README.es.md)")
        self.write("README.es.md", "[EN](README.md)\n[Lab](" + lab + "README.md)")
        _, errors = audit(self.root)
        self.assertEqual(len(errors), 2)
        self.assertTrue(all("wrong-language practical lab link" in error for error in errors))
        self.write("README.md", "[ES](README.es.md)\n[Lab](" + lab + "README.md)")
        self.write("README.es.md", "[EN](README.md)\n[Lab](" + lab + "README.es.md)")
        _, errors = audit(self.root)
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
