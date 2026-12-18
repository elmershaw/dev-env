# macOS development environment

My personal setup for a new Mac. It includes a Homebrew package list, Zsh with
Antidote and Starship, Ghostty and Vim settings, and a provider-neutral set of
coding agent instructions and skills.

## Start on a new Mac

Install Apple's Command Line Tools with `xcode-select --install`. Once Git is
available and your SSH key is registered with GitHub, clone the repo.

```sh
git clone git@github.com:elmershaw/dev-env.git
cd dev-env
```

1. Follow [Restore the development environment](RESTORE.md) to install the
   [Homebrew packages](Brewfile), copy the shell and editor settings, and
   set up language runtimes. Merge any settings you already use before replacing files.
2. Follow [Restore the AI harness](AI-HARNESS.md) to install the shared tools
   and skills. You can connect a coding agent later, once you know which one
   you'll use.

The guides copy files into your home directory. Pulling changes here updates
the saved copies. Compare them with your installed files before applying updates.

## Maintain the backup

Run `python3 check-restore.py` from the repo root before committing.
See [AGENTS.md](AGENTS.md) for repository conventions and
[agents/AGENTS.md](agents/AGENTS.md) for the personal instructions to restore.
