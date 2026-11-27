typeset -U path
path=("$HOME/.local/bin" "$HOME/.cargo/bin" "$HOME/go/bin" "${path[@]}")
if [[ -n "$HOMEBREW_PREFIX" && -d "$HOMEBREW_PREFIX/opt/rustup/bin" ]]; then
  path=("$HOMEBREW_PREFIX/opt/rustup/bin" "${path[@]}")
fi

zsh_config="$HOME/.config/zsh"
if [[ -d "$zsh_config/completions" ]]; then
  fpath=("$zsh_config/completions" "${fpath[@]}")
fi
if [[ -r "$zsh_config/antidote/antidote.zsh" ]]; then
  export ANTIDOTE_HOME="$zsh_config/bundles"
  export ZSH="$ANTIDOTE_HOME/github.com/ohmyzsh/ohmyzsh"
  ZSH_DISABLE_COMPFIX=false
  zstyle ':omz:update' mode disabled
  source "$zsh_config/antidote/antidote.zsh"
  antidote load "$zsh_config/plugins.txt"
fi

if command -v pyenv >/dev/null; then
  eval "$(command pyenv init - zsh)"
fi
if command -v wt >/dev/null; then
  eval "$(command wt config shell init zsh)"
fi
if command -v zoxide >/dev/null; then
  eval "$(command zoxide init zsh)"
fi
if command -v fzf >/dev/null; then
  source <(command fzf --zsh)
fi
if command -v atuin >/dev/null; then
  eval "$(command atuin init zsh --disable-up-arrow)"
fi
if command -v starship >/dev/null; then
  eval "$(command starship init zsh)"
fi

export SDKMAN_DIR="$HOME/.sdkman"
if [[ -r "$SDKMAN_DIR/bin/sdkman-init.sh" ]]; then
  source "$SDKMAN_DIR/bin/sdkman-init.sh"
fi
