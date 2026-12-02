<div align="center">

<img src="assets/icon.svg" width="104" alt="Kate++ icon">

# Kate++

**Notepad++ comfort for Kate, on any Linux desktop.**

Close it without saving and your tabs are still there next week.<br>
The shortcuts your fingers already know. Colours that match your desktop.

[![Release](https://img.shields.io/github/v/release/AlexD1508/kate-plusplus?style=flat-square&color=8b6cff&label=release)](https://github.com/AlexD1508/kate-plusplus/releases)
[![CI](https://img.shields.io/github/actions/workflow/status/AlexD1508/kate-plusplus/ci.yml?style=flat-square&label=checks)](https://github.com/AlexD1508/kate-plusplus/actions)
[![License: MIT](https://img.shields.io/badge/license-MIT-ff86b8?style=flat-square)](LICENSE)
[![Kate](https://img.shields.io/badge/Kate-23.08%2B-1d99f3?style=flat-square&logo=kde&logoColor=white)](https://kate-editor.org)
[![Linux](https://img.shields.io/badge/Linux-any%20distro-e8c27a?style=flat-square&logo=linux&logoColor=black)](#-install)

**[Install](#-install)** &nbsp;·&nbsp; **[Highlights](#-highlights)** &nbsp;·&nbsp; **[Themes](#-themes)** &nbsp;·&nbsp; **[Shortcuts](#%EF%B8%8F-shortcuts)** &nbsp;·&nbsp; **[FAQ](#-faq)**

<br>

<img src="assets/hero.webp" width="100%" alt="Kate++ next to stock Kate: function list, Prettify button, breadcrumbs and matching colours">

</div>

<br>

## ✨ Highlights

### 🧠 Never lose a note

Close Kate with unsaved notes and nothing asks you anything. Open it again next week: every tab, every unsaved line and every cursor is right where you left it, just like Notepad++.

<img src="assets/session.webp" width="100%" alt="A note is typed into a new tab, Kate is closed without a save prompt, and on reopening the note is still there">

<sub>Plus a safety snapshot every 10 minutes and Kate's own recovery files, so a crash or a power cut costs you minutes at most, never the note.</sub>

### 🔤 Every language, A to Z

A **Language** menu right on the menu bar, like Notepad++'s: hover a letter, pick a language. All of Kate's ~400 languages are in there, with the rare ones one click away under *All Languages*. Pick Java for a quick draft, close Kate, and it's still a Java tab weeks later.

<img src="assets/languages.webp" width="100%" alt="The Language menu: J opens Java, JavaScript, JSON and friends">

### 🪄 Tidy code in one click

The **Prettify** button next to Undo and Redo (or <kbd>Ctrl</kbd>+<kbd>Alt</kbd>+<kbd>Shift</kbd>+<kbd>B</kbd>) tidies the whole file with the right tool for the language: prettier, ruff, jq, clang-format, shfmt and [more](#-prettify).

<img src="assets/prettify.webp" width="100%" alt="One long line of JSON becomes neatly indented with one click on Prettify">

### 🎨 Colours that fit your desktop

Kate++ themes follow your **Caelestia wallpaper** or **KDE Plasma** colours live, and the whole window comes along: menus, tabs, panels and status bar. Prefer a classic? Rosé Pine, Kanagawa, Everforest, Night Owl, Synthwave '84 and every theme Kate ships are one line away.

<img src="assets/theme-tour.webp" width="100%" alt="Kate++ switching between Caelestia, Rosé Pine, Kanagawa, Everforest, Night Owl, Synthwave '84 and Kate++ Light">

<br>

## 🎁 And there's more

- ⌨️ **Notepad++ shortcuts.** <kbd>Ctrl</kbd>+<kbd>D</kbd> duplicates a line, <kbd>Ctrl</kbd>+<kbd>H</kbd> replaces, <kbd>Ctrl</kbd>+<kbd>Q</kbd> toggles a comment, and [the rest](#%EF%B8%8F-shortcuts). They're added on top of Kate's own keys, and your changes stay.
- 🧰 **Notepad++ plugin tools, built in.** Format or minify JSON, Base64 and URL encode / decode, insert the date, remove empty or duplicate lines, trim trailing spaces. On the selection or the whole file, one undo step each.
- ✂️ **A snippet pack** in Kate's Snippets panel: `date`, `todo`, `fixme`, shebangs, `lorem`, a Markdown table. One click inserts; nothing pops up while you write.
- 🗺️ **The Notepad++ layout.** Unlimited tabs, a document map, breadcrumbs above the text, and side panels for the function list, your folder, Markdown preview and bookmarks. Plus colour swatches and rainbow brackets.
- 🔬 **Smarter highlighting** with a language server: colours by meaning, inline hints, hover docs and error underlines. [More below](#-smarter-highlighting).
- 💾 **Auto-save, if you want it.** Save whenever you click away from the text (another app, the find bar, the file tree), or a few seconds after you stop typing. [How](#-faq)
- 🪄 **A pop-up notepad** on <kbd>Super</kbd>+<kbd>J</kbd> for Caelestia + Hyprland (opt-in): a floating notepad over whatever you're doing, with its own remembered tabs.

<br>

## 🚀 Install

You need **Kate** (any distro, native or Flatpak) and **Python 3.9+**, which nearly every distro already has.

```bash
curl -fsSL https://raw.githubusercontent.com/AlexD1508/kate-plusplus/main/install.sh | bash
```

That's it. Kate++ figures out your desktop, backs up your current Kate settings, sets everything up and tells you what it did. Re-running it is safe.

<details>
<summary><b>Arch / EndeavourOS (as a pacman package)</b></summary>

The AUR package is ready and will be published once AUR registration reopens. Until then, build the same package straight from this repo:

```bash
git clone https://github.com/AlexD1508/kate-plusplus.git
cd kate-plusplus/packaging/aur
makepkg -si                  # builds and installs kate-plusplus with pacman
kate-plusplus install        # once per user account
```
Remove it any time with `sudo pacman -R kate-plusplus` (run `kate-plusplus uninstall` first to restore your Kate setup).
</details>

<details>
<summary><b>From a git checkout</b></summary>

```bash
git clone https://github.com/AlexD1508/kate-plusplus.git
cd kate-plusplus
./install.sh
```
</details>

<details>
<summary><b>Install options</b></summary>

```bash
# pass options through the one-liner with  bash -s -- …
curl -fsSL https://raw.githubusercontent.com/AlexD1508/kate-plusplus/main/install.sh | bash -s -- --no-default-editor

  --profile auto|caelestia|generic   force a flavour (default: auto-detect)
  --overlay                          turn on the pop-up notepad (Caelestia)
  --hotkey "SUPER + J"               pop-up notepad key
  --no-overlay                       turn the pop-up notepad off
  --no-default-editor                don't make Kate open text files
  --no-backups                       no automatic snapshots
  -y, --yes                          don't ask anything
```
</details>

<br>

## 🧭 Two flavours, picked automatically

|  | **Caelestia · Hyprland** | **Generic** (Plasma, GNOME, anything) |
|---|:---:|:---:|
| Session memory, no save prompts | ✅ | ✅ |
| Notepad++ shortcuts & tools | ✅ | ✅ |
| A–Z Language menu, Prettify button, side panels | ✅ | ✅ |
| Tabs, document map, function list, macros | ✅ | ✅ |
| Safety snapshots & one-command restore | ✅ | ✅ |
| Kate as default text editor | ✅ | ✅ |
| Editor colours | follow your **wallpaper** | follow **KDE Plasma** colours, or Kate++ Dark / Light |
| Window chrome | Caelestia Qt palette | your system theme |
| Pop-up notepad hotkey (opt-in) | ✅ | — |

<br>

## 🎨 Themes

Kate++'s own themes keep every kind of token on its familiar hue (strings green, numbers orange, functions blue), nudge it toward your accent colour and check every colour's contrast, so **no tweak can make code hard to read**. With Caelestia or KDE Plasma they follow your desktop colours live.

<p align="center"><img src="assets/themes.png" width="100%" alt="Kate++ themes"></p>
<p align="center"><sub>Kate++'s own themes, following a Caelestia wallpaper (rose, forest), KDE Plasma, and Kate++ Dark / Light.</sub></p>

Make it yours in `~/.config/kate-plusplus/config.ini`:

```ini
[theme]
source = auto              # auto | caelestia | plasma | dark | light | none | any theme name ↓
accent = #7aa2f7           # any hex colour, or empty to follow the source
background =               # e.g. #1a1b26
syntax-colors = balanced   # soft | balanced | vivid
```

<sub>`accent`, `background` and `syntax-colors` tune the adaptive Kate++ themes (`auto`, `caelestia`, `plasma`, `dark`, `light`). Named themes such as Rosé Pine or Dracula keep their designers' colours.</sub>

<details>
<summary><b>Window colours, in detail</b></summary>

Pick Rosé Pine or Dracula and Kate's menus, tabs, sidebars and status bar take on that theme's colours. For themes bundled with Kate, like Dracula, Kate++ reads their colours with `ksyntaxhighlighter6`; without it those keep your desktop's window colours. With Caelestia or Plasma the window already follows your desktop. Set `window-colors = system` to opt out; a scheme you pick yourself in Kate (*Settings → Window Color Scheme*) after installing is never overwritten. On first install Kate++ replaces Kate's previous window scheme so everything matches; uninstall puts it back.
</details>

<p align="center"><img src="assets/intensity.png" width="100%" alt="soft, balanced and vivid syntax colours"></p>
<p align="center"><sub><code>syntax-colors = soft</code> · <code>balanced</code> · <code>vivid</code></sub></p>

#### 🔍 Try them all, live

```bash
kate-plusplus theme --pick
```

Browse every theme (Kate++'s own, the popular ones, and all of Kate's built-ins) with a real-colour code preview right in your terminal. Previews of Kate's built-in themes use `ksyntaxhighlighter6` (or `kate-syntax-highlighter`); without it you see an install hint instead, and applying them still works. Kate++'s own and the popular themes always preview. Arrow keys or <kbd>j</kbd>/<kbd>k</kbd> to browse, <kbd>Enter</kbd> to apply, <kbd>q</kbd> to cancel. It's also in the `kate-plusplus` menu.

#### 🌈 Popular themes, ready to go

Prefer a classic? Put its name in `source`. Kate++ adds ten favourites that Kate doesn't ship. They're built from each project's official palette and keep its designer's choices, only lifted where needed so every colour meets WCAG AA contrast.

<p align="center"><img src="assets/popular.png" width="100%" alt="Rosé Pine, Kanagawa, Everforest, Night Owl and Synthwave '84 in Kate++"></p>

| `source =` | Variants | Palette by |
|---|---|---|
| `rose-pine` | Rosé Pine · Rosé Pine Moon · Rosé Pine Dawn | [Rosé Pine](https://rosepinetheme.com) |
| `kanagawa` | Kanagawa Wave · Kanagawa Dragon · Kanagawa Lotus | [rebelot](https://github.com/rebelot/kanagawa.nvim) |
| `everforest` | Everforest Dark · Everforest Light | [sainnhe](https://github.com/sainnhe/everforest) |
| `night-owl` | Night Owl | [Sarah Drasner](https://github.com/sdras/night-owl-vscode-theme) |
| `synthwave-84` | Synthwave '84 | [Robb Owen](https://github.com/robb0wen/synthwave-vscode) |

A family name such as `rose-pine` picks the dark or light variant to match your system; a full name such as `Rosé Pine Moon` (or `rose-pine-main`) picks exactly that one. **Every theme that ships with Kate works too**: `Catppuccin Mocha`, `Dracula`, `Nord`, `Tokyo Night`, `gruvbox Dark`, `Atom One Dark`, `Solarized Light`, `Monokai`, `ayu Mirage`, … Capitals and spaces don't matter.

Then `kate-plusplus apply`. With Caelestia or Plasma as the source, the theme regenerates by itself whenever your colours change.

<br>

## ✍️ Writing code

### 🔬 Smarter highlighting

With a language server installed, Kate++ turns on Kate's meaning-aware extras: **semantic highlighting** (parameters, types, constants and functions coloured by what they *are*, not just how they look), **inline hints** (parameter names and inferred types in soft grey), hover docs, signature help and error underlines. Each extra appears only where the server supports it: clangd and rust-analyzer offer all of them, while Kate's default Python server (pylsp) gives completion, hover, signatures and errors but no semantic colours or inline hints. For those in Python, install `basedpyright` and point Kate's *LSP Client → User Server Settings* at it:

```json
{ "servers": { "python": { "command": ["basedpyright-langserver", "--stdio"] } } }
```

`kate-plusplus doctor` checks for the servers Kate starts by default (pylsp, clangd, typescript-language-server, rust-analyzer, …) and gives a one-line install hint for missing popular ones. A server you configured yourself, such as basedpyright, isn't detected there. Setting `smart-highlighting = false` under `[editor]` makes Kate++ stop managing these options; it doesn't switch them back off. To disable them, untick them in Kate's *Settings → Configure Kate → LSP Client* after applying.

<sub>Language servers work on saved files (like in VS Code). Unsaved drafts still get regular highlighting, bracket matching, folding and word completion.</sub>

### ✨ Prettify

The **Prettify** button or <kbd>Ctrl</kbd>+<kbd>Alt</kbd>+<kbd>Shift</kbd>+<kbd>B</kbd> (Kate 24.08+; on older Kate open the command bar with <kbd>Ctrl</kbd>+<kbd>Alt</kbd>+<kbd>I</kbd> and run *Format Document*) tidies the whole file with the right tool for the language, through Kate's built-in Format plugin: **prettier** (JS, TS, CSS, HTML), **ruff** (Python), **jq** (JSON), **clang-format** (C/C++), **shfmt** (shell), **yamlfmt**, **rustfmt**, **gofmt**, **xmllint**. `kate-plusplus doctor` shows which you have and how to get the popular ones. Kate itself reformats on every save by default; Kate++ turns that off (`format-on-save = false` under `[editor]`) so files only change when you ask. Rather not have the toolbar button? Set `prettify-button = false` under `[features]`.

<sub>For a file that's already saved on disk, Prettify **saves your changes first** (Kate formats the file on disk and applies the result), even if no formatter is installed for that language. JSON works everywhere without extra tools via Notepad++ Tools → Format JSON (<kbd>Ctrl</kbd>+<kbd>Alt</kbd>+<kbd>Shift</kbd>+<kbd>M</kbd>). Some formatters (prettier, clang-format) pick their rules from the file name, so they work best on saved files. The formatter list above is for Kate 24.08 and newer. Older Kate differs: Python uses autopep8 until 24.02 (ruff from 24.05), shell formatting (shfmt) arrives in 24.08, and up to 24.08 clang-format reformats only the lines changed since the last Git commit; Kate 24.12 and newer format the whole C/C++ file.</sub>

<br>

## ⌨️ Shortcuts

| Action | Kate++ | Kate default |
|---|---|---|
| Duplicate line | <kbd>Ctrl</kbd>+<kbd>D</kbd> | <kbd>Ctrl</kbd>+<kbd>Alt</kbd>+<kbd>↓</kbd> (still works) |
| Find & replace | <kbd>Ctrl</kbd>+<kbd>H</kbd> | <kbd>Ctrl</kbd>+<kbd>R</kbd> (still works) |
| Comment / uncomment | <kbd>Ctrl</kbd>+<kbd>K</kbd> / <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>K</kbd> | <kbd>Ctrl</kbd>+<kbd>D</kbd> / <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>D</kbd> |
| Toggle comment | <kbd>Ctrl</kbd>+<kbd>Q</kbd> | <kbd>Ctrl</kbd>+<kbd>/</kbd> (still works) |
| Delete line | <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>L</kbd> | <kbd>Ctrl</kbd>+<kbd>K</kbd> |
| lowercase / UPPERCASE | <kbd>Ctrl</kbd>+<kbd>U</kbd> / <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>U</kbd> | swapped |
| Record / play macro | <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>R</kbd> / <kbd>P</kbd> | <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>K</kbd> / <kbd>Ctrl</kbd>+<kbd>Alt</kbd>+<kbd>K</kbd> |
| New tab | <kbd>Ctrl</kbd>+<kbd>T</kbd> or <kbd>Ctrl</kbd>+<kbd>N</kbd> | <kbd>Ctrl</kbd>+<kbd>N</kbd> |
| Prettify the whole file | <kbd>Ctrl</kbd>+<kbd>Alt</kbd>+<kbd>Shift</kbd>+<kbd>B</kbd> | — |
| Format JSON | <kbd>Ctrl</kbd>+<kbd>Alt</kbd>+<kbd>Shift</kbd>+<kbd>M</kbd> | — |
| Insert date & time | <kbd>Ctrl</kbd>+<kbd>F5</kbd> | — |
| Move line up / down | <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>↑</kbd> / <kbd>↓</kbd> | same |
| Go to line · Find | <kbd>Ctrl</kbd>+<kbd>G</kbd> · <kbd>Ctrl</kbd>+<kbd>F</kbd>, <kbd>F3</kbd> | same |
| Quit | your window manager's close key | <kbd>Ctrl</kbd>+<kbd>Q</kbd> |

Every tool is also in **Tools → Scripts → Notepad++ Tools** and in the command bar (<kbd>Ctrl</kbd>+<kbd>Alt</kbd>+<kbd>I</kbd>, then type its name). The **Language** menu works like Notepad++'s: it sits on the menu bar with every language Kate knows in A–Z submenus (hover **J** for Java, JavaScript, JSON, …), plus *All Languages*, Kate's list grouped by kind. You can also click the language name in the status bar for a searchable list.

<br>

## 🛠️ Managing it

Run `kate-plusplus` on its own for a small menu, or:

| Command | What it does |
|---|---|
| `kate-plusplus config` | open your settings, then apply them |
| `kate-plusplus apply` | re-apply `config.ini` |
| `kate-plusplus theme --pick` | browse all themes with a live preview and apply one |
| `kate-plusplus theme` | regenerate the editor theme |
| `kate-plusplus backup` | snapshot sessions & unsaved tabs now |
| `kate-plusplus restore` | pick a snapshot and bring it back |
| `kate-plusplus doctor` | health check (please include it in bug reports) |
| `kate-plusplus update` | update Kate++ and re-apply |
| `kate-plusplus uninstall` | remove Kate++, keep your notes |

<details>
<summary><b>Fonts & ligatures</b></summary>

```ini
[editor]
font = jetbrains-mono   # auto · jetbrains-mono · cascadia · fira · iosevka · maple · or any installed family
ligatures = true        # false shows => != -> as plain characters
```
If a font isn't installed, Kate++ says so (with the Arch command to install it) and falls back to `auto`.
Ligatures need a font that has them (JetBrains Mono, Cascadia Code, Fira Code, Iosevka and Maple
Mono do) and a Kate built on Qt 6.7 or newer; otherwise both settings look the same.
</details>

<details>
<summary><b>Where things live</b></summary>

| What | Where |
|---|---|
| Your Kate++ settings | `~/.config/kate-plusplus/config.ini` |
| Snapshots | `~/.local/share/kate-plusplus/backups/` |
| Your original Kate settings | `~/.local/state/kate-plusplus/katerc.before-kate-plusplus` |
| Themes | `~/.local/share/org.kde.syntax-highlighting/themes/kate-plusplus-*.theme` |
| Tools script | `~/.local/share/katepart5/script/commands/kate-plusplus.js` |
| Language menu script | `~/.local/share/katepart5/script/commands/kate-plusplus-languages.js` |

Kate++ only ever changes the individual settings it manages. Everything else in your Kate config stays as it was.
</details>

<br>

## ❓ FAQ

#### Your notes & settings

<details>
<summary>💾&nbsp; <b>Is my unsaved text really safe?</b></summary>
<br>

> **Yes, three layers deep.**
> 1. **Stash:** closing Kate keeps every unsaved tab and edit for next time.
> 2. **Snapshots** every 10 minutes (only when something changed, kept 2 days): `kate-plusplus restore` brings them back after a crash or power cut.
> 3. **Swap files:** Kate's own recovery for whatever you were typing at that very moment.

</details>

<details>
<summary>⏱️&nbsp; <b>Can it save files automatically, like VS Code?</b></summary>
<br>

> **Yes, opt-in:** set `auto-save = focus` or `auto-save = 30` in the `[editor]` section of `config.ini`, then `kate-plusplus apply`.
> - `focus` saves a modified tab whenever its editor loses keyboard focus: when you switch to another app, but also when you move into another part of Kate, such as the find bar or the file tree.
> - `30` also saves 30 seconds after your last edit.
> - Auto-save applies to every tab that has a file path on your local disk, including a path you opened that doesn't exist yet: Kate creates that file on the first auto-save. Untitled tabs are never auto-saved; they keep living in the stash.

</details>

<details>
<summary>🧷&nbsp; <b>Will it mess up my existing Kate setup?</b></summary>
<br>

> **No, and it's fully reversible.**
> - It backs up your Kate settings and sessions before touching anything.
> - It changes only the individual settings and shortcuts it manages, nothing else.
> - `kate-plusplus uninstall` restores your original settings, shortcuts and file associations.

</details>

#### Shortcuts & themes

<details>
<summary>⌨️&nbsp; <b>Can I change or undo a shortcut?</b></summary>
<br>

> **Any time, in Kate itself:** <b>Settings → Configure Keyboard Shortcuts</b>.
> Kate++ only adds the [Notepad++ ones](#%EF%B8%8F-shortcuts) on top of Kate's defaults, and every other key works exactly as before. Your own changes there are kept, even through updates.

</details>

<details>
<summary>🎨&nbsp; <b>How do I switch themes?</b></summary>
<br>

> **Set `source` in the `[theme]` section of `config.ini`**, then run `kate-plusplus apply`.
> - `auto` follows your Caelestia wallpaper or KDE Plasma colours.
> - `dark` / `light` use the built-in Kate++ themes.
> - Or any theme by name: `rose-pine`, `kanagawa`, `Catppuccin Mocha`, `Dracula`, …
> - Add your own `accent`, `background` or `syntax-colors` to the adaptive themes. Readability is always kept.

</details>

#### Compatibility

<details>
<summary>🐧&nbsp; <b>Which systems does it run on?</b></summary>
<br>

> **Any Linux with Kate 23.08+ and Python 3.9+.** It's tested on Arch / EndeavourOS (Hyprland, Caelestia, KDE Plasma) and Ubuntu. Flatpak Kate (`org.kde.kate`) is used automatically when there's no native Kate.

</details>

<details>
<summary>🪄&nbsp; <b>How do I turn on the pop-up notepad, or change its key?</b></summary>
<br>

> **Caelestia + Hyprland only:** `kate-plusplus install --overlay`, or `--hotkey "SUPER + G"` for another key.
> Kate++ checks for clashes before binding. Turn it off again with `--no-overlay`.

</details>

#### Something's off?

<details>
<summary>🩺&nbsp; <b>A key, the theme or the hotkey isn't working</b></summary>
<br>

> **Run `kate-plusplus doctor`.** It checks every part of the setup and tells you what to fix. Still stuck? [Open an issue](https://github.com/AlexD1508/kate-plusplus/issues/new/choose) with its output.

</details>

<br>

## 🤝 Contributing

Ideas, bug reports and themes are very welcome! See [CONTRIBUTING.md](CONTRIBUTING.md). For bugs, the [issue form](https://github.com/AlexD1508/kate-plusplus/issues/new/choose) asks for the output of `kate-plusplus doctor`, which usually says what's wrong.

<br>

## 💜 Credits

Kate++ is a fan-made companion. It stands entirely on the shoulders of:

- **[Kate](https://kate-editor.org)** by the KDE community: the editor doing all the real work (LGPL-2.0+/GPL). Kate++ only configures it.
- **[Notepad++](https://notepad-plus-plus.org)** by Don Ho and contributors: the editor whose comfort we're recreating (GPL-3.0). No Notepad++ code or artwork is used.
- **[Caelestia](https://github.com/caelestia-dots)**: the desktop whose wallpaper colours the Caelestia flavour follows.
- **[KSyntaxHighlighting](https://invent.kde.org/frameworks/syntax-highlighting)**: the highlighting engine Kate++ themes are written for.
- **Theme palettes**: [Rosé Pine](https://rosepinetheme.com), [Kanagawa](https://github.com/rebelot/kanagawa.nvim) by rebelot, [Everforest](https://github.com/sainnhe/everforest) by sainnhe, [Night Owl](https://github.com/sdras/night-owl-vscode-theme) by Sarah Drasner and [Synthwave '84](https://github.com/robb0wen/synthwave-vscode) by Robb Owen (all MIT).
- **[JetBrains Mono](https://www.jetbrains.com/lp/mono/)**: the default editor font when installed (OFL-1.1).

> Kate++ is an independent project, not affiliated with or endorsed by KDE e.V. or the Notepad++ project. "Kate" and "Notepad++" are the names of their respective projects and are used here only to describe what Kate++ does.

## 📄 License

[MIT](LICENSE) © 2026 AlexD1508 and contributors. The Kate++ icon is original artwork under the same license.

<br>

<p align="center"><sub>Built with help from <a href="https://claude.com/claude-code">Claude Code</a> 🤖💜</sub></p>
