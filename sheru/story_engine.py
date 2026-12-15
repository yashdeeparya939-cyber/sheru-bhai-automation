"""Create a daily Sheru Bhai story without paid APIs."""
from __future__ import annotations

import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STORIES_PATH = ROOT / "stories" / "story_bank.json"


def load_stories() -> list[dict[str, str]]:
    with STORIES_PATH.open(encoding="utf-8") as file:
        stories = json.load(file)
    if not stories:
        raise ValueError("The story bank is empty.")
    return stories


def select_story(day: date, stories: list[dict[str, str]]) -> dict[str, str]:
    """Pick one story per date; the same date always gets the same story."""
    index = day.toordinal() % len(stories)
    return stories[index]


def render_story(story: dict[str, str], day: date) -> str:
    required = ("title", "hook", "scene", "twist", "ending")
    missing = [key for key in required if not story.get(key)]
    if missing:
        raise ValueError(f"Story is missing fields: {', '.join(missing)}")

    return (
        f"# {story['title']}\n\n"
        f"**Date:** {day.isoformat()}\n\n"
        f"**Hook:** {story['hook']}\n\n"
        f"**Story:** {story['scene']}\n\n"
        f"**Twist:** {story['twist']}\n\n"
        f"**Ending:** {story['ending']}\n"
    )


def main() -> None:
    today = date.today()
    story = select_story(today, load_stories())
    output_dir = ROOT / "output"
    output_dir.mkdir(exist_ok=True)
    output_path = output_dir / f"story-{today.isoformat()}.md"
    output_path.write_text(render_story(story, today), encoding="utf-8")
    print(f"Created {output_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
