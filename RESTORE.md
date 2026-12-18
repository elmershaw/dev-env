# Restore the development environment on macOS

Run the commands from the root of this repository. The configurations use the
default macOS and Zsh settings paths. If a destination file already exists,
compare and merge it with the copy here. The copy commands ask before replacing
an existing file.

## Before returning the old Mac

**CheatSheet** needs a separate backup. Its original download page is gone.
In Finder, open Applications, select `CheatSheet.app`, and choose **File →
Compress**. Save the ZIP with your personal backups. On the new Mac, expand
the archive, move the app to Applications, and check that it launches.

## 1. Install the tools and apps

Install Apple's command-line developer tools with `xcode-select --install`.
Install Homebrew and follow its shell setup instructions so `brew` is available.

Review the [Brewfile](Brewfile) before installing. Remove any casks you want
to skip from your local copy. To keep the App Store edition of Dropzone 4,
remove `cask "dropzone"` and reinstall it from the [Mac App Store](https://apps.apple.com/app/id1485052491).

```sh
brew bundle install --file=Brewfile --no-upgrade
brew bundle check --file=Brewfile --no-upgrade
```

Homebrew installs Dia as `thebrowsercompany-dia` and Dropzone 4 as `dropzone`.
It selects the versions currently available.

For **boringNotch**, download `boringNotch.dmg` from the
[developer's latest release](https://github.com/TheBoredTeam/boring.notch/releases/latest),
open it, and drag the app to Applications.

## 2. Restore Zsh, Ghostty, and Vim

```sh
mkdir -p "$HOME/.config/zsh" "$HOME/.config/atuin" "$HOME/.vim/pack/themes/start"
git clone https://github.com/mattmc3/antidote.git "$HOME/.config/zsh/antidote"
git clone https://github.com/menisadi/kanagawa.vim.git "$HOME/.vim/pack/themes/start/kanagawa.vim"

cp -i dotfiles/.config/zsh/plugins.txt "$HOME/.config/zsh/plugins.txt"
cp -i dotfiles/.config/starship.toml "$HOME/.config/starship.toml"
cp -i dotfiles/.config/atuin/config.toml "$HOME/.config/atuin/config.toml"
cp -i dotfiles/.zprofile "$HOME/.zprofile"
cp -i dotfiles/.zshrc "$HOME/.zshrc"
cp -i dotfiles/.vimrc "$HOME/.vimrc"

ghostty_dir="$HOME/Library/Application Support/com.mitchellh.ghostty"
mkdir -p "$ghostty_dir"
cp -i editors/ghostty/config.ghostty "$ghostty_dir/config.ghostty"
```

Reuse existing Antidote and Kanagawa clones if present. On a machine with an
existing Atuin configuration in `~/.atuin`, merge the two settings into that
file. Open a new login shell with `/bin/zsh -l`. Antidote will fetch the listed
plugins on first use. Starship draws the prompt, Atuin handles `Ctrl+R`, and fzf
handles `Ctrl+T`, `Alt+C`, and fuzzy Tab completion. Atuin starts with local
history.

## 3. Install language runtimes

Use the versions a project declares when available. These commands recreate
the general-purpose defaults from the old Mac.

```sh
pyenv install -s 3.12.10
pyenv install -s 3.13.3
pyenv global 3.13.3
rustup default stable
```

Install SDKMAN from its official site, then open a fresh Zsh session.

```sh
sdk install java 21.0.6-amzn
sdk install maven 3.8.6
```

Scala 2.11.12 was also installed. Use `sdk install scala 2.11.12` if an older
project calls for it. Follow [AI-HARNESS.md](AI-HARNESS.md) to restore the
shared agent instructions, skills, and CLI tools.

## 4. Restore IntelliJ preferences

In IntelliJ IDEA, install the Kanagawa theme from Marketplace and choose
**Kanagawa Wave** under **Appearance** and **Editor → Color Scheme**. If you have
a separately reviewed personal settings export, import it from **File →
Manage IDE Settings → Import Settings**.

Set your Git name and email for your personal projects and sign in to your Git
host again. Worktrunk shell integration loads from `.zshrc`, and
repository-specific Worktrunk config can stay with its projects.

## 5. Check the restored setup

- In a new Ghostty window, check the font, theme, and Starship prompt. Try
  `Ctrl+R`, `Ctrl+T`, and `Alt+C`, plus Up Arrow for normal Zsh history.
  If Option+C produces a character on your keyboard layout, press Escape
  followed by C for the same fzf shortcut.
- Visit a directory with `cd`, then check that `z <name>` jumps back to it.
- Check `java -version`, `mvn -version`, `python --version`, and `cargo --version`.
- Open and build a personal project in IntelliJ. Import any personal
  OrbStack data from its separate backup.

Keep any personal credentials and local data in their appropriate stores.
Create fresh credentials on the new Mac and use an approved handoff for
company repositories and integrations.

## Check changes before committing

From the repository root, run this command to check the Brewfile, Zsh startup
files, shell snippets, and local links.

```sh
python3 check-restore.py
```
