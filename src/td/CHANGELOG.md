# Changelog

## [0.2.10] - 2026-12-05
- Add divider items on the list page with `D` (rendered without a checkbox, deletable with `d`, and reorderable like regular items).

## [0.2.9] - 2026-11-30
- Add `td rm <id>`, `td edit <id> <text>`, `td star <id>`.
- Add `td note <id>` to display task note content.
- Add `td append <id> <text>` to add to task notes.
- Add `td find <query>` to search all lists.
- Improve CLI help with comprehensive command documentation.

## [0.2.8] - 2026-11-30
- Add `td tick <task_id>` CLI command to toggle task completion.
- Add `td lists` and `td tasks` CLI commands.
- Make `td -l <listname>` list tasks and notes directly in the CLI.

## [0.2.7] - 2026-11-10
- Raise default max tasks per list from 15 to 100, and the max tasks setting range to 3–100.

## [0.2.6] - 2026-11-04
- Back up and restore data through private GitHub repositories using the gh CLI.
- Encrypt backups by default, with optional plain JSON storage.
- Add configurable auto-sync that skips unchanged data and supports macOS Keychain passwords.
- Add Sync settings, backup progress screens, and a link to open the GitHub repository.
- Support backups to new and existing empty repositories.

## [0.2.5] - 2026-11-04
- Redraw automatically when terminal dimensions change, without waiting for a keypress.
- Preserve selection, unsaved edits, note cursor, and confirmations while resizing.
- Fit frames to smaller windows and reflow note content when the terminal grows.
- Scroll help with arrow keys and PageUp/PageDown.

## [0.2.4] - 2026-08-05
- Add live, case-insensitive note-title filtering with `f` in the current list.

## [0.2.3] - 2026-08-05
- Scroll large task lists inside a fixed header and footer viewport.
- Buffer complete TUI frames to prevent flicker and partial header rendering.
- Prevent a trailing frame newline from scrolling the header off-screen.
- Add PageUp/PageDown navigation across lists, archives, settings, and the note editor.

## [0.2.2] - 2026-08-05
- Fix `td update` silently reporting "already up-to-date" on installs made from a local checkout.
- Pull the source checkout with `git pull --ff-only` and force a rebuild before upgrading such installs.
- Abort the update instead of rebuilding stale code when the pull fails.

## [0.2.1] - 2026-08-04
- Soft-wrap long note lines to terminal width without changing stored Markdown.
- Keep Markdown preview styling across wrapped rows and scroll with the active cursor.

## [0.2.0] - 2026-08-03
- Add task-backed Markdown notes with a full-screen editor and live line preview.
- Add `A` to create notes, `e`/`Enter` to edit note bodies, and `E` to rename notes.
- Include notes in encryption, JSON backup and restore, list ordering, and task lifecycle actions.
- Add line movement, line clearing, word navigation, word deletion, and indentation controls to the note editor.
- Add restorable list archiving with preserved tasks, notes, settings, and JSON backup state.
- Auto-indent and continue Markdown bullets; exit empty continuation with Enter or Backspace.
- Add independent password encryption per list with portable encrypted backups and lazy unlock prompts.
- Add agent-friendly notes CLI with CRUD actions, JSON output, and file or stdin bodies.

## [0.1.5]
- Fix Windows keyboard input: arrow keys, Home/End, Delete, and Ctrl/Alt+arrow now work by decoding the native Windows scancode protocol instead of assuming ANSI escape sequences.
- Fix clipboard copy (`y`) on Windows by using the `clip` command.
- Gracefully degrade if a console cannot enable virtual terminal mode, instead of crashing on startup.

## [0.1.4]
- Fix list-scoped max tasks limit not being respected when adding or duplicating tasks in the TUI.


## [0.1.3]
- Add vertical Lists Menu screen to view and manage lists vertically with smooth screen transitions.
- Support inline list creation, list renaming, deletion, and position reordering in the Lists Menu view.
- Add list-scoped max tasks limits that can be edited in settings.
- Polish task editing colors: preserve yellow for starred tasks and bold cyan/blue for normal tasks.
- Add JSON database backup export and import utilities directly in the TUI preference settings menu.
- Enforce explicit list name validation on CLI commands (`list`, `add`, `archive`) via `-l` / `--list`.
- Default to "main" list on clean installation / first usage.
- Add "l:view lists" and "q:quit" hints, allowing immediate exit on Esc/q.

## [0.1.2]
- Add support for `-h` / `--help` CLI help menus using Rich formatting.
- Add command aliases allowing prefix hyphens (e.g. `td -add`, `td -list`).
- Add Up/Down arrow key controls to easily increment/decrement the "max tasks" setting.
- Enforce strict bounds (3 to 15) for the "max tasks" preference.
- Display "already up-to-date." in update status when no updates are found.

## [0.1.1]
- Minimal TUI todo app launch.
