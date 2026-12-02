# Changelog

All notable changes to Kate++ are listed here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/).

## [Unreleased]

### Changed

- AUR package: 1.2.1.

## [1.2.1] — 2026-12-02

### Changed

- **README redesign:** sharper, smoother animations (animated WebP from real Kate windows at
  1.5×, captions sized to their text), a highlights section with one picture per idea, and a
  tidier layout. `tools/make-animations.py` replaces the two GIF scripts; `tools/README.md`
  explains the media tools.
- The snippet pack lives in Kate's **Snippets panel** (one click to insert) and is no longer
  ticked for typing completion. Tick it in the panel to get its snippets while typing, as
  `kpp:date`, `kpp:todo`, …; Kate++ leaves that choice alone.

### Fixed

- Writing ordinary text no longer pops up snippet suggestions or leaves a stray snippet
  preview on screen: Kate's completion offered the pack after any three letters and could
  leave its preview stuck. `apply` unticks the pack once for existing installs (a file at that
  path you had ticked before installing Kate++ stays ticked: untick it in the Snippets panel
  if you'd rather not have the pop-ups). Your edited pack is kept as it is; reset it by
  deleting it and running `kate-plusplus apply`.

## [1.2.0] — 2026-11-30

### Added

- **Prettify button** on the toolbar, next to Undo / Redo (same as Ctrl+Alt+Shift+B). Kate++
  adds it to the Format plugin's toolbar section once Kate has written that plugin's GUI
  file (first start); `[features] prettify-button = false` turns it off. `doctor` checks it.

### Changed

- Side-panel buttons show **icons only** again: the text labels 1.1.0 added were hard to read.
  `apply` puts back what you had before 1.1.0 (or keeps a value you changed since).
- The Language menu opens with <kbd>Alt</kbd>+<kbd>N</kbd>: <kbd>Alt</kbd>+<kbd>L</kbd> already belongs to
  *LSP Client*.
- Font install hints are complete commands (Maple Mono: `yay -S maplemono-nf`, from the AUR).
- `ligatures` and `smart-highlighting` warn about a typo and keep their default, like the other
  switches, instead of quietly turning the feature off.
- AUR package: it suggests the main Prettify formatters (jq, prettier, ruff, shfmt) as
  optional dependencies.

### Fixed

- Uninstall also removes the empty shortcut section Kate++ added to an existing Kate GUI
  file, so the file comes back exactly as it was.
- AUR package (1.1.0-2): it now includes the snippet pack, so `kate-plusplus install` from
  the package no longer stops at the snippets step. CI checks that the package ships every
  folder the code uses.
- Uninstall only deletes the snippet pack when it is provably Kate++'s own and unedited;
  anything else (e.g. edits after an interrupted install) is kept in the backups folder. A
  snippet file Kate++ never installed or replaced stays where it is (unless it is an exact
  copy of Kate++'s own pack, which uninstall removes like the pack itself).
- `ligatures = false` is recognised even after Kate rewrites the font features in another
  order or spacing, so turning ligatures back on and uninstalling still clean it up.
- A snippet folder whose path contains a comma no longer breaks Kate's list of enabled
  snippet repositories; uninstall also re-ticks a snippet file of yours that was enabled
  before Kate++ replaced it.
- Uninstall removes a folder Kate++ created once *all* files in it are restored (one shared
  by two settings files was left behind empty).
- Picking a theme keeps a symlinked `config.ini` (dotfiles) a symlink when it saves the choice.
- The theme picker keeps working when the preview tool for Kate's own themes fails or hangs.
- `doctor` no longer reports a Qt style as missing when its plugin file has a different name
  (Kvantum's `kvantum-dark` lives in `libkvantum.so`).
- Kate settings are read and written line by line exactly as Kate does it: a value holding an
  unusual Unicode line break (U+2028 and similar) is no longer cut short or split.

## [1.1.0] — 2026-11-20

### Added

- **Language menu** on the menu bar, like Notepad++: A–Z submenus (hover **J** for Java,
  JavaScript, JSON, …) with every language Kate knows, and Kate's grouped list as *All
  Languages* at the bottom. Works for any tab, including unsaved drafts. The list comes from
  Kate's syntax library (`ksyntaxhighlighter6`), so languages a Kate update adds appear
  automatically; without that tool the menu is Kate's grouped list. If a Kate update rebuilds
  its menus, the background job re-adds it within 10 minutes (systemd); otherwise run
  `kate-plusplus apply`. The languages also appear under *Tools → Scripts → Language*.
- **Matching window colours:** picking a theme now colours Kate's whole window (menus, tabs,
  sidebars, status bar) to match. `window-colors = match | system`; a scheme you pick in
  Kate after installing is never overwritten, and uninstall restores your previous one.
- <kbd>Ctrl</kbd>+<kbd>T</kbd> opens a new tab (Ctrl+N still works). Transpose Characters
  moves off Ctrl+T and stays available in the command bar.
- **Theme picker:** `kate-plusplus theme --pick` (also in the menu) browses every theme with
  a live, real-colour code preview in the terminal; Enter applies it, window colours included.
- **Ten popular themes** Kate doesn't ship, built from their official palettes and lifted to
  WCAG AA contrast: Rosé Pine (Main, Moon, Dawn), Kanagawa (Wave, Dragon, Lotus),
  Everforest (Dark, Light), Night Owl and Synthwave '84.
- `source` in `config.ini` accepts **any theme by name**, including every theme that ships
  with Kate (`Catppuccin Mocha`, `Dracula`, `Nord`, …). Family names (`rose-pine`,
  `kanagawa`, `everforest`) follow your system's light/dark preference.
- **Smarter highlighting:** with a language server installed, Kate++ enables semantic
  highlighting, inlay hints, hover docs, signature help and diagnostics
  (`[editor] smart-highlighting = true`). `doctor` lists installed language servers with
  install hints for missing popular ones.
- **Auto-save (opt-in):** `[editor] auto-save = off | focus | <seconds>` saves tabs that
  have a local file path when the editor loses focus (also when moving to another part of
  Kate) and, with a number, N seconds (5–3600) after your last edit. Untitled tabs stay
  stashed; a path opened before it existed is created on the first auto-save. `off`
  (default) leaves Kate's own setting alone.
- **Font shortcuts:** `font = jetbrains-mono | cascadia | fira | iosevka | maple` (or any
  installed family); a missing font is reported with its package and falls back to `auto`.
- **Ligatures switch:** `ligatures = false` shows `=>`, `!=`, `->` as plain characters.
- **Snippet pack:** `date`, `datetime`, `todo`, `fixme`, `shebang-bash`, `shebang-python`,
  `lorem`, `md-table` (Kate's Snippets plugin is enabled for it). Edits you make to it in Kate are kept;
  uninstall saves an edited pack to the backups folder.
- `doctor` warns when the **qtengine** platform theme (used by Caelestia) asks for a Qt style
  that isn't installed, e.g. Darkly, and says how to install it. Other platform themes such
  as qt6ct aren't checked.
- **Prettify:** <kbd>Ctrl</kbd>+<kbd>Alt</kbd>+<kbd>Shift</kbd>+<kbd>B</kbd> (Kate 24.08+; on older Kate use
  the command bar → *Format Document*) formats the file through Kate's Format plugin
  (prettier, ruff, jq, clang-format, shfmt, …). On Kate 24.08, clang-format only reformats
  lines changed since the last Git commit; newer Kate formats the whole file. `doctor` lists
  installed formatters with install hints.
- **Breadcrumbs:** a slim bar above the text shows folder › file and, when a language server
  provides symbols, the innermost function or class at the cursor; click a crumb to jump
  (Kate's navigation bar with the current symbol). `[editor] breadcrumbs = true | false`.
- `apply` adds options introduced by newer Kate++ versions to an existing `config.ini`
  (with their comments), so new settings show up in `kate-plusplus config`.

### Changed

- README: new screenshots and animations (stock → Kate++, a theme tour, the A–Z Language
  menu and Prettify), shot with real, sandboxed Kate windows by `tools/readme-media.py`.
- Kate's format-on-save (on by default in Kate) is turned off unless you set
  `[editor] format-on-save = true`; uninstall restores your previous setting exactly. If the
  Format plugin's `configPath` is a relative path (Kate doesn't expand `~` there either),
  Kate++ warns and leaves the setting alone, so formatting may still run on save.

### Fixed

- **Plugins Kate++ promises now really load:** Function list, Folder browser, Markdown preview,
  Snippets, Macros, Bookmarks, colour swatches, rainbow brackets and the Format plugin. Kate
  reads which plugins are on from each *session* file, not from `katerc`, so they never
  loaded. Kate++ now switches them on in every session once (a plugin you turn off later
  stays off) and uninstall puts back what was there. The side-panel buttons show their names.
  The 10-minute background job is now always installed, because it also switches the plugins
  on in sessions you create later (snapshots and the Language menu still follow their options).
- The opt-in pop-up notepad no longer overwrites a `org.kde.kate.desktop` launcher override
  you made yourself (uninstall used to delete it afterwards).
- Uninstall now restores **exactly** the value each Kate setting had before Kate++, even
  when you skip restoring the full settings backup (previously those keys were deleted).
- Uninstall keeps shortcuts you added in Kate after installing Kate++ (shortcuts Kate++ itself
  set go back to their earlier values).

## [1.0.1] — 2026-11-19

### Fixed

- **Backspace, Delete, arrows and other keys stopped working** after install. 1.0.0 used a
  KDE shortcut *scheme*, which replaces every shortcut with the few it lists. Kate++ now
  merges its Notepad++ shortcuts into Kate's own shortcut files, so only those keys change
  and your own shortcut customisations are kept. Upgrading cleans up the old scheme.
- Kate++ no longer tries to hide the menu bar and toolbar (Kate 26 ignores that at startup;
  Notepad++ has both anyway).
- Theme: a token colour that would clash with your accent now moves to the most open hue
  instead of colliding with another token (types and strings could match on gold wallpapers).

### Changed

- The pop-up notepad hotkey is now **opt-in** (`kate-plusplus install --overlay`).
- Redesigned FAQ.

### Added

- Regression test that starts a real Kate and verifies its live shortcuts.

## [1.0.0] — 2026-11-19

First release.

### Added

- **Session memory**: Kate opens straight into your "Notepad" session; unsaved
  tabs and edits are stashed on close, no save prompts.
- **Notepad++ shortcut scheme**: duplicate line, replace, comment, delete line,
  case, macros; switchable back to Kate's defaults at any time.
- **Notepad++ Tools**: format/minify JSON, Base64 and URL encode/decode, insert
  date/time, remove empty/duplicate lines, trim trailing spaces.
- **Harmonised themes**: Kate++ Caelestia (follows the wallpaper), Kate++ Plasma
  (follows KDE colours), Kate++ Dark and Light; accent/background overrides and
  soft/balanced/vivid syntax colours, all contrast-checked.
- **Pop-up notepad** on Super+J for Caelestia + Hyprland.
- **Safety snapshots** every 10 minutes with `kate-plusplus restore`.
- Kate as default editor for text, Markdown, JSON, YAML, logs and config files.
- `kate-plusplus` CLI and menu: install, apply, config, theme, backup, restore,
  doctor, update, uninstall.
- Native and Flatpak Kate support; one-line installer; AUR package.

[Unreleased]: https://github.com/AlexD1508/kate-plusplus/compare/v1.2.1...HEAD
[1.2.1]: https://github.com/AlexD1508/kate-plusplus/releases/tag/v1.2.1
[1.2.0]: https://github.com/AlexD1508/kate-plusplus/releases/tag/v1.2.0
[1.1.0]: https://github.com/AlexD1508/kate-plusplus/releases/tag/v1.1.0
[1.0.1]: https://github.com/AlexD1508/kate-plusplus/releases/tag/v1.0.1
[1.0.0]: https://github.com/AlexD1508/kate-plusplus/releases/tag/v1.0.0
