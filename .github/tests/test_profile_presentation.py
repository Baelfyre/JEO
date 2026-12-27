"""Checks for public profile grouping and presentation."""
import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".github/scripts"))
import update_profile as profile


class TestProfilePresentation(unittest.TestCase):
    def setUp(self):
        self.status = json.loads((ROOT / "profile-status.json").read_text(encoding="utf-8"))

    def test_markdown_is_grouped_and_uses_public_names(self):
        featured = profile._render_featured_projects(self.status)
        status = profile._render_status_sections(self.status)
        for category in profile.CATEGORIES:
            self.assertIn(f"### {category}", featured)
            self.assertIn(f"### {category}", status)
        self.assertIn("[Kontrolled Kaos](https://github.com/Baelfyre/Kaos)", featured)
        self.assertIn("Kaos Compliance Registry", status)
        self.assertNotIn("[Orchestra](", featured)
        self.assertNotIn("| Project |", status)

    def test_refresh_accepts_only_listed_rename(self):
        by_repo = {p["repository"]: dict(p["fallback"]) for p in self.status["projects"]}
        by_repo["Baelfyre/Kaos"]["project"] = "Kontrolled Kaos"
        with patch.object(profile, "PRIVATE_TOKEN", "test"), patch.object(
            profile, "_fetch_repo_json", side_effect=lambda repo, path, token="": by_repo[repo]
        ):
            profile._refresh_projects(self.status)
        kaos = next(p for p in self.status["projects"] if p["id"] == "orchestra")
        self.assertEqual(kaos["fallback"]["project"], "Kontrolled Kaos")

    def test_invalid_presentation_and_category_fail_closed(self):
        project = self.status["projects"][0]
        project["presentation"] = {"url": "http://example.com"}
        with self.assertRaises(ValueError):
            profile._render_featured_projects(self.status)
        project["presentation"] = {}
        project["category"] = "Unknown"
        with self.assertRaises(ValueError):
            profile._render_featured_projects(self.status)


if __name__ == "__main__":
    unittest.main()
