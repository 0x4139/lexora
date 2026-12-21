#!/usr/bin/env bash
# Lexora installer: one clone, linked into every agent's skills folder.
#
#   curl -fsSL https://raw.githubusercontent.com/0x4139/lexora/main/install.sh | bash
#   curl -fsSL https://raw.githubusercontent.com/0x4139/lexora/main/install.sh | bash -s -- --project
#
# Global (default): clones to $LEXORA_HOME (default ~/.local/share/lexora), or pulls if it is
# already there, and links it as `lexora` into:
#   ~/.agents/skills   Codex, Gemini CLI, Cursor, OpenCode, Droid, Pi, …
#   ~/.claude/skills   Claude Code
#   ~/.gemini/config/skills   Antigravity (only if ~/.gemini exists)
# --project: clones into ./.agents/skills/lexora and links ./.claude/skills/lexora to it.
# Existing folders that are not Lexora links are left alone. Re-run to update.
set -euo pipefail

REPO="${LEXORA_REPO:-https://github.com/0x4139/lexora}"
HOME_DIR="${LEXORA_HOME:-$HOME/.local/share/lexora}"
MODE=global
for arg in "$@"; do
  case "$arg" in
    --project) MODE=project ;;
    -h|--help) echo "usage: install.sh [--project]   (env: LEXORA_HOME, LEXORA_REPO)"; exit 0 ;;
    *) echo "unknown option: $arg" >&2; exit 1 ;;
  esac
done

say() { printf '  %s\n' "$*"; }
command -v git >/dev/null || { echo "git is required" >&2; exit 1; }

fetch() {  # clone, or fast-forward an existing clone
  local dir="$1"
  if [ -d "$dir/.git" ]; then
    git -C "$dir" pull --ff-only --quiet && say "updated $dir"
  elif [ -e "$dir" ]; then
    echo "$dir exists and is not a git clone; move it away or set LEXORA_HOME" >&2; exit 1
  else
    mkdir -p "$(dirname "$dir")"
    git clone --quiet --depth 1 "$REPO" "$dir" && say "cloned into $dir"
  fi
}

link() {  # link <target> as <skills_dir>/lexora, never replacing a real folder
  local target="$1" skills="$2" dest="$2/lexora"
  mkdir -p "$skills"
  if [ -L "$dest" ]; then
    ln -sfn "$target" "$dest"
  elif [ -e "$dest" ]; then
    say "skipped $dest (already exists and is not a link)"; return
  else
    ln -s "$target" "$dest"
  fi
  say "linked $dest"
}

echo "Installing Lexora ($MODE)"
if [ "$MODE" = project ]; then
  fetch ".agents/skills/lexora"
  link "../../.agents/skills/lexora" ".claude/skills"
else
  fetch "$HOME_DIR"
  link "$HOME_DIR" "$HOME/.agents/skills"
  link "$HOME_DIR" "$HOME/.claude/skills"
  [ -d "$HOME/.gemini" ] && link "$HOME_DIR" "$HOME/.gemini/config/skills"
fi

command -v uv >/dev/null || echo "Note: Lexora's scripts run with uv — install it: curl -LsSf https://astral.sh/uv/install.sh | sh"
echo "Done. Ask your agent: \"generate the legal documents for this project\" (or \"check https://my-shop.ro\")."
