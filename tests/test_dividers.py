from __future__ import annotations

import io
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from rich.console import Console

from td import db, terminal, tui


class DividerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.original_config_path = os.environ.get("TD_CONFIG_PATH")
        os.environ["TD_CONFIG_PATH"] = str(Path(self.temp_dir.name) / "config.toml")
        self.original_path = db.DB_PATH
        self.original_key = db.ENCRYPTION_KEY
        self.original_list_keys = db.LIST_ENCRYPTION_KEYS.copy()
        db.DB_PATH = Path(self.temp_dir.name) / "td.db"
        db.ENCRYPTION_KEY = None
        db.LIST_ENCRYPTION_KEYS.clear()

    def tearDown(self) -> None:
        db.DB_PATH = self.original_path
        db.ENCRYPTION_KEY = self.original_key
        db.LIST_ENCRYPTION_KEYS.clear()
        db.LIST_ENCRYPTION_KEYS.update(self.original_list_keys)
        if self.original_config_path is None:
            os.environ.pop("TD_CONFIG_PATH", None)
        else:
            os.environ["TD_CONFIG_PATH"] = self.original_config_path
        self.temp_dir.cleanup()

    def test_capital_d_adds_divider_and_lowercase_d_deletes_it(self) -> None:
        db.add_task("First task", "main")
        keys = iter([
            "D",
            " ",
            "s",
            "e",
            terminal.KEY_ENTER,
            "d",
            terminal.KEY_ENTER,
            "q",
        ])
        output = io.StringIO()
        test_console = Console(file=output, width=80, height=20, force_terminal=False)

        with (
            patch.object(tui, "console", test_console),
            patch.object(terminal, "read_key", side_effect=lambda: next(keys)),
            patch.object(terminal, "reset_cursor"),
            patch.object(terminal, "clear_screen"),
            patch.object(tui.sys.stdout, "write"),
            patch.object(tui.sys.stdout, "flush"),
        ):
            tui._run_main_loop("main", lock_list=True)

        items = db.get_active_tasks("main")
        self.assertEqual([item["text"] for item in items], ["First task"])
        rendered = output.getvalue()
        self.assertIn("Delete divider?", rendered)

    def test_divider_renders_without_checkbox_and_excludes_open_count(self) -> None:
        db.add_task("Alpha", "main")
        db.add_divider("main")
        tasks = db.get_active_tasks("main")
        output = io.StringIO()
        test_console = Console(file=output, width=80, height=20, force_terminal=False)

        with patch.object(tui, "console", test_console):
            tui._render_main(tasks, hover=1, list_name="main", lock_list=True)

        rendered = output.getvalue()
        self.assertIn("1 open", rendered)
        divider_lines = [line for line in rendered.splitlines() if "▸ " in line]
        self.assertEqual(len(divider_lines), 1)
        self.assertIn("───", divider_lines[0])
        self.assertNotIn("○", divider_lines[0])
        self.assertNotIn("✓", divider_lines[0])
        self.assertNotIn("★", divider_lines[0])

    def test_divider_reorder_archive_encryption_and_backup_round_trip(self) -> None:
        first = db.add_task("Done task", "main")
        divider = db.add_divider("main")
        second = db.add_task("Open task", "main")
        assert first is not None and divider is not None and second is not None

        db.toggle_done(first["id"])
        db.archive_done("main")
        db.move_task(divider["id"], 1)

        items = db.get_active_tasks("main")
        self.assertEqual([item["status"] for item in items], ["active", "divider"])

        db.enable_encryption("secret-pass")
        self.assertEqual(
            [item["status"] for item in db.get_active_tasks("main")],
            ["active", "divider"],
        )
        self.assertTrue(db.disable_encryption("secret-pass"))

        payload = db.export_to_json()
        db.DB_PATH = Path(self.temp_dir.name) / "imported.db"
        db.import_from_json(payload)
        imported = db.get_active_tasks("main")
        self.assertEqual([item["status"] for item in imported], ["active", "divider"])
        self.assertEqual(json.loads(payload)["tasks"][1]["status"], "divider")


if __name__ == "__main__":
    unittest.main()
