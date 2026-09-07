from datetime import date
from pathlib import Path

from agent_brain_triage.models import TodoItem
from agent_brain_triage.output import render_todo_markdown, write_todo_note


def test_render_empty_list_says_nothing_urgent():
    rendered = render_todo_markdown([], date(2026, 1, 1))
    assert "Nothing scored as urgent today." in rendered


def test_render_includes_items_and_source_links():
    items = [
        TodoItem(
            title="Review: important thing",
            priority="high",
            source_subject="important thing",
            source_link="https://example.com/msg",
        )
    ]
    rendered = render_todo_markdown(items, date(2026, 1, 1))
    assert "Review: important thing" in rendered
    assert "https://example.com/msg" in rendered
    assert "high" in rendered


def test_write_todo_note_creates_file_in_vault_project_folder(tmp_path: Path):
    vault_dir = tmp_path / "vault"
    items = [
        TodoItem(
            title="Review: x",
            priority="low",
            source_subject="x",
            source_link="",
        )
    ]
    note_path = write_todo_note(items, vault_dir, generated_on=date(2026, 1, 1))
    assert note_path == vault_dir / "07-Projects" / "Inbox-Triage" / "TODO-2026-01-01.md"
    assert note_path.exists()
    assert "Review: x" in note_path.read_text(encoding="utf-8")
