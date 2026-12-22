#!/bin/sh
# Connect this checkout to the machine: Git hooks and skill links. Safe to repeat.
# Runs again after every pull, so new skills appear without a manual step.
set -eu
unset GIT_DIR GIT_INDEX_FILE GIT_WORK_TREE
# -P: ~/.config/agents may be a link into the repository.
repo=$(cd -P "$(dirname "$0")" && git rev-parse --show-toplevel)
hooks=$(git -C "$repo" rev-parse --absolute-git-dir)/hooks
mkdir -p "$hooks"

hook() {
  if [ -e "$hooks/$1" ] && ! grep -q 'agents/scripts/' "$hooks/$1"; then
    echo "Skipped $1: another hook is installed." >&2
    return
  fi
  printf '#!/bin/sh\n%s\n' "$2" > "$hooks/$1.new"
  chmod +x "$hooks/$1.new"
  mv "$hooks/$1.new" "$hooks/$1"
}
hook pre-push 'exec /usr/bin/python3 "$(git rev-parse --show-toplevel)/agents/scripts/check_private.py" "$@"'
hook post-merge 'exec sh "$(git rev-parse --show-toplevel)/agents/scripts/install.sh"'
hook post-commit 'exec sh "$(git rev-parse --show-toplevel)/agents/scripts/install.sh"'

# Codex, Muse and Antigravity read ~/.agents/skills, Claude reads ~/.claude/skills.
for target in "$HOME/.agents/skills" "$HOME/.claude/skills"; do
  mkdir -p "$target"
  for skill in "$HOME"/.config/agents/skills/*/; do
    skill=${skill%/}
    link=$target/${skill##*/}
    if [ -e "$link" ] && [ ! -L "$link" ]; then
      echo "Skipped $link: not a link." >&2
    elif [ "$(readlink "$link" || true)" != "$skill" ]; then
      ln -sfn "$skill" "$link"
    fi
  done
  # Remove links to skills that no longer exist in this repository.
  for link in "$target"/*; do
    case "$(readlink "$link" || true)" in
      "$HOME"/.config/agents/skills/*) [ -e "$link" ] || rm "$link" ;;
    esac
  done
done

# Machines without the data use the command that asks the host for it.
if [ -s "$HOME/.local/share/assistant-url" ] && [ ! -d "$HOME/.local/state/assistant" ]; then
  mkdir -p "$HOME/.local/bin"
  link=$HOME/.local/bin/assistant
  if [ -L "$link" ] || [ ! -e "$link" ]; then
    ln -sfn "$HOME/.config/agents/scripts/assistant" "$link"
  else
    echo "Skipped $link: not a link." >&2
  fi
fi

# On coding, Assistant adds the private lines and writes the file the providers read.
if [ -d "$HOME/.local/state/assistant/rendered" ] && command -v assistant >/dev/null; then
  assistant settings render >/dev/null
fi
