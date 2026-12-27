"""Invented provider response fragments. No API key or network required."""
import unittest
from unittest.mock import patch, MagicMock
from urllib.error import HTTPError

from engine.fixtures import FixtureError
from engine.free_coverage import inspect_coverage, request_once, URL


def example():
    return {"errors": [], "response": [{"league": {"id": 140},
            "seasons": [{"year": 2024, "coverage": {
                "fixtures": {"lineups": True, "statistics_players": True,
                             "statistics_fixtures": False},
                "players": True}}]}]}


class CoverageTest(unittest.TestCase):
    def test_evidence_status_not_sample_validated(self):
        a = inspect_coverage(example())
        self.assertTrue(a["fixtures"]["statistics_players"])
        self.assertFalse(a["fixtures"]["statistics_fixtures"])
        self.assertIsNone(a["fixtures"]["events"])
        self.assertFalse(a["player_match_aggregate_sample_validated"])

    def test_missing_season_not_coverage_denial(self):
        self.assertEqual(inspect_coverage({"response": []})["status"], "season_not_returned")

    def test_errors_do_not_leak_body(self):
        with self.assertRaises(FixtureError) as e:
            inspect_coverage({"errors": {"key": "sensitive-value"}})
        self.assertNotIn("sensitive-value", str(e.exception))

    def test_malformed_flag(self):
        d = example()
        d["response"][0]["seasons"][0]["coverage"]["fixtures"]["lineups"] = 1
        with self.assertRaises(FixtureError):
            inspect_coverage(d)

    def test_invalid_season_list(self):
        d = example()
        d["response"][0]["seasons"] = None
        with self.assertRaises(FixtureError):
            inspect_coverage(d)

    def test_duplicate_season_denied(self):
        d = example()
        d["response"] *= 2
        with self.assertRaises(FixtureError):
            inspect_coverage(d)

    def test_one_call_only_and_no_secret_in_url(self):
        import json
        res = MagicMock()
        res.__enter__.return_value = res
        res.geturl.return_value = URL
        res.read.return_value = json.dumps(example()).encode()
        with patch("engine.free_coverage.build_opener") as construct:
            opener = construct.return_value
            opener.open.return_value = res
            a = request_once("mock-secret")
            self.assertEqual(opener.open.call_count, 1)
            req = opener.open.call_args.args[0]
            self.assertEqual(req.full_url, URL)
            self.assertNotIn("mock-secret", req.full_url)
            self.assertTrue(a["fixtures"]["statistics_players"])

    def test_403_stops_without_retry(self):
        with patch("engine.free_coverage.build_opener") as construct:
            opener = construct.return_value
            opener.open.side_effect = HTTPError(URL, 403, "Forbidden", {}, None)
            with self.assertRaisesRegex(FixtureError, "403"):
                request_once("mock-secret")
            self.assertEqual(opener.open.call_count, 1)


if __name__ == "__main__":
    unittest.main()
