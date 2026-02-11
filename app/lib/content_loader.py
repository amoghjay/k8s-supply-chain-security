from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import markdown
import yaml


@dataclass
class ContentEntry:
    metadata: dict[str, Any]
    body_markdown: str
    body_html: str
    slug: str


class ContentLoader:
    def __init__(self, content_dir: Path):
        self.content_dir = content_dir

    def load_profile(self) -> dict[str, Any]:
        profile_path = self.content_dir / "profile.yaml"
        with profile_path.open("r", encoding="utf-8") as file:
            return yaml.safe_load(file)

    def load_collection(self, collection: str) -> list[ContentEntry]:
        directory = self.content_dir / collection
        entries: list[ContentEntry] = []
        for path in sorted(directory.glob("*.md")):
            entries.append(self._parse_frontmatter_markdown(path))
        return entries

    def _parse_frontmatter_markdown(self, path: Path) -> ContentEntry:
        raw = path.read_text(encoding="utf-8")
        if not raw.startswith("---\n"):
            raise ValueError(f"Missing frontmatter in {path.name}")

        _, frontmatter, markdown_body = raw.split("---\n", 2)
        metadata = yaml.safe_load(frontmatter) or {}
        html = markdown.markdown(markdown_body, extensions=["extra", "tables"])

        return ContentEntry(
            metadata=metadata,
            body_markdown=markdown_body.strip(),
            body_html=html,
            slug=path.stem,
        )

