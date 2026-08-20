# Release Notes

## 0.1.0 — Initial fork

MicroThongSSH starts here, as a stripped-down fork of [ThongSSH](https://github.com/lknsfos/thongssh). Same author, same MIT license, same core SSH/Telnet/SFTP engine — this release removes everything that isn't essential connection management:

* **Removed the AI panel** — no chat sidebar, no API provider integrations (Claude/Gemini/ChatGPT/Grok/DeepSeek/custom), no local CLI-tool integrations, no "attach terminal context" button.
* **Removed cloud-folder settings sync** — no cross-machine sync of hosts/Quickies/settings via a shared folder, no sync button, no sync timer.
* **Removed Quickies** — no saved-snippet side panel, no per-snippet Paste/Run keyboard shortcuts, no Quickies settings page.
* **Removed the terminal watermark** — no overlay label, no position picker, no adaptive color rules.
* **Removed split-pane layouts** — no vertical/horizontal/grid tab splitting; each window now holds a single tab area.
* **Removed session logging** — no automatic or manual transcript recording, no per-host "Save session log" option, no log-directory setting.
* **Removed multi-language support** — English only now; no gettext catalogs, no language picker, no RTL handling.

What's left: SSH/Telnet/SFTP connections, a host tree with groups, saved credentials via the OS keyring, configurable keyboard shortcuts, terminal appearance/color scheme settings, in-terminal find, Batch Command, Send File, and per-host user commands.

The full history of ThongSSH's own releases prior to this fork is available via `git log` for anyone who wants it.
