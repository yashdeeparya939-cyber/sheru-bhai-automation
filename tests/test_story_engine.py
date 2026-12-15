import sys
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from sheru.story_engine import load_stories, render_story, select_story


class StoryEngineTests(unittest.TestCase):
    def test_story_bank_has_valid_stories(self):
        stories = load_stories()
        self.assertGreaterEqual(len(stories), 1)
        for story in stories:
            rendered = render_story(story, date(2026, 12, 15))
            self.assertIn("**Hook:**", rendered)
            self.assertIn("**Ending:**", rendered)

    def test_same_date_selects_same_story(self):
        stories = load_stories()
        day = date(2026, 12, 15)
        self.assertEqual(select_story(day, stories), select_story(day, stories))


if __name__ == "__main__":
    unittest.main()
