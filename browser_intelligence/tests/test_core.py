import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from hisn_browser_intelligence.registry import (
    browsers, engines, validate, search, by_engine, by_platform
)
from hisn_browser_intelligence.analyzer import detect_user_agent

class TestBrowserIntelligence(unittest.TestCase):

    def test_catalog_validation(self):
        self.assertTrue(validate())

    def test_browser_count(self):
        self.assertEqual(len(browsers()), 12)

    def test_unique_ids(self):
        ids = [x["id"] for x in browsers()]
        self.assertEqual(len(ids), len(set(ids)))

    def test_engine_references(self):
        known = {x["id"] for x in engines()}
        self.assertTrue(all(x["engine"] in known for x in browsers()))

    def test_search_firefox(self):
        self.assertTrue(search("Firefox"))

    def test_empty_search(self):
        self.assertEqual(search(""), [])

    def test_blink(self):
        self.assertTrue(by_engine("blink"))

    def test_gecko(self):
        self.assertTrue(by_engine("gecko"))

    def test_android(self):
        self.assertTrue(by_platform("Android"))

    def test_unknown_platform(self):
        self.assertEqual(by_platform("UnknownOS"), [])

    def test_firefox_user_agent(self):
        result = detect_user_agent("Mozilla/5.0 Firefox/120.0")
        self.assertEqual(result["browser"], "Firefox")
        self.assertEqual(result["confidence"], "HEURISTIC")

    def test_edge_user_agent(self):
        result = detect_user_agent("Mozilla/5.0 Edg/120.0")
        self.assertEqual(result["browser"], "Microsoft Edge")

    def test_unknown_user_agent(self):
        result = detect_user_agent("unknown-agent")
        self.assertEqual(result["browser"], "UNKNOWN")

    def test_empty_user_agent(self):
        result = detect_user_agent("")
        self.assertEqual(result["confidence"], "NONE")

    def test_no_security_claim(self):
        result = detect_user_agent("Mozilla/5.0 Chrome/120.0")
        self.assertEqual(result["security_verdict"], "NOT_ASSESSED")

if __name__ == "__main__":
    unittest.main(verbosity=2)
