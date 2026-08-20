# MicroThongSSH 🔥👙

[ThongSSH](https://github.com/lknsfos/thongssh) already promised minimal coverage. Turns out "minimal" still left an AI chat panel, cloud sync, and a Quickies drawer hanging out where they didn't need to be. If you always felt the original was a little too modest 😏 — technically a thong, but somehow still covering more than strictly necessary — MicroThongSSH is the answer: same GTK4/libadwaita/VTE frame underneath, trimmed down to just enough SSH, Telnet, and SFTP to cover the essentials and nothing else. Same author (lknsfos), same MIT license, a lot less fabric.

## ❤️‍🔥 What's included

* **SSH, Telnet, and SFTP connections**, plus a plain local terminal entry pinned to the top of the host list.
* **Host tree with groups** — organize saved hosts into nested groups, with search/filter over the tree.
* **Saved credentials via the OS keyring** — passwords land in the real native vault on every OS (macOS Keychain, Linux/BSD Secret Service), with an encrypted local fallback if none is available.
* **Configurable keyboard shortcuts** — close tab, focus search, find in terminal, copy, and paste can all be rebound (Settings → Shortcuts).
* **Terminal appearance settings** — font, scrollback length, and a full color scheme picker (including a fully custom 16-color ANSI palette).
* **In-terminal Find** — Ctrl+Shift+F, with case-sensitive, regex, and wrap-around toggles.
* **Batch Command** — send one command to a chosen set of open terminal tabs at once.
* **Send File from a terminal tab** — pick a local file, it goes over SFTP to the remote host using whatever auth that session already trusts.
* **User-defined commands** — a per-host context-menu of custom commands with `$name`/`$host`/`$user` template substitution.

## ✂️ What's deliberately NOT included

This fork removes several ThongSSH features to keep the client small and focused — consider it liposuction, not censorship:

* **AI panel** — no chat sidebar, no API/CLI provider integrations.
* **Cloud-folder settings sync** — no cross-machine sync of hosts/settings via a shared folder.
* **Quickies** — no saved-snippet side panel or its keyboard shortcuts.
* **Terminal watermark** — no overlay label or adaptive color rules.
* **Split-pane layouts** — no vertical/horizontal/grid tab splitting; one tab area per window.
* **Session logging** — no automatic or manual transcript recording.
* **Multi-language UI** — English only, no gettext catalogs or RTL handling.

None of this is a judgment on those features — they're genuinely useful in the original project. This fork just isn't trying to be a superset; it's trying to be small.

Full history of what changed lives in [release_notes.md](release_notes.md) and in `git log`.

### 🍑 Tech stack

* **Python 3.10+**
* **GTK 4 & Libadwaita 1**
* **VTE 3.91** (the terminal widget)
* **Paramiko** (SFTP and Send File)
* **keyring + cryptography** (native password vault on every platform)

## 🍌 Packages & updates

Prebuilt `.deb`, `.rpm`, and macOS `.dmg` packages for the original, more fully-covered ThongSSH are on its own [Releases page](https://github.com/lknsfos/microthongssh/releases). This fork ships as source only — use the build scripts under `build-packages/` if you want a native package of MicroThongSSH itself.

## 💗 System dependencies

Only needed if you're running from a git checkout instead of a prebuilt package. The UI needs libadwaita 1.4+ / GTK 4.10+ (for `Adw.SwitchRow`/`Adw.SpinRow`/`Adw.NavigationSplitView` and `Gtk.ColorDialogButton`), so the distro version matters:

### 🌷 Ubuntu / Debian (24.04 LTS or newer):
```bash
sudo apt install python3-gi python3-gi-cairo gir1.2-gtk-4.0 gir1.2-adw-1 gir1.2-vte-3.91 gnome-keyring gir1.2-secret-1 openssh-client telnet sshpass python3-paramiko python3-keyring python3-cryptography
```

### 🩷 Fedora (39 or newer) / RHEL (10 or newer):
```bash
sudo dnf install python3-gobject gtk4 libadwaita vte4 gnome-keyring libsecret openssh-clients telnet sshpass python3-paramiko python3-keyring python3-cryptography
```

### 🌸 Arch:
Rolling release, so whatever's current should already be new enough:
```bash
sudo pacman -S python-gobject python-cairo gtk4 libadwaita vte4 gnome-keyring libsecret openssh inetutils sshpass python-paramiko python-keyring python-cryptography
```

### 🍆 macOS:
```bash
brew install gtk4 libadwaita vte3 libsecret gobject-introspection pygobject3 pkg-config sshpass
```

## 🫦 How to run

### Linux
```bash
git clone https://github.com/lknsfos/microthongssh
cd microthongssh
python3 microthongssh.py
```

Running from source like this has no `.desktop` file, so docks/app menus (Plank, GNOME Shell, etc.) have no icon to show for it — they read an app's icon from a `.desktop` file's `Icon=` key, never from the running window. Optional one-time fix:
```bash
./install-desktop-entry.sh
```
Auto-detects this checkout's real path and installs a launcher to `~/.local/share/applications/` — no hand-editing paths, safe to re-run if you move the checkout.

### macOS
Needs a venv that can still see Homebrew's PyGObject/pycairo:
```bash
git clone https://github.com/lknsfos/microthongssh.git
cd microthongssh

python3 -m venv --system-site-packages venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

python3 microthongssh.py
```

If that complains about a missing `gi` module, make sure the venv was created from Homebrew's own `python3` (`/usr/local/bin/python3` or `/opt/homebrew/bin/python3`) — not some other `pyenv`/`conda` python that Homebrew's PyGObject was never built against.

## 🎀 License

MIT — see [LICENSE](LICENSE). Same license and author as the original ThongSSH project. Use it, fork it, ship it internally, whatever; no warranty, no strings attached — barely any strings at all, really. 🔥
