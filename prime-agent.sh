#!/bin/sh
set -eu

project_dir="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd -P)"
install_dir="$project_dir/.prime-agent"
export PATH="$install_dir/bin:$PATH"
export PRIME_AGENT_RUST_PREFIX="$install_dir"
export PRIME_AGENT_UV_BIN_DIR="$install_dir/bin"
export PRIME_AGENT_CODING_AGENT_DIR="${PRIME_AGENT_CODING_AGENT_DIR:-$install_dir/state}"
export PRIME_AGENT_KERNEL_VENV="${PRIME_AGENT_KERNEL_VENV:-$install_dir/kernel-venv}"
export XDG_DATA_HOME="$install_dir/data"
export XDG_CACHE_HOME="$install_dir/cache"
export UV_CACHE_DIR="$install_dir/cache/uv"
export UV_PYTHON_INSTALL_DIR="$install_dir/data/uv/python"
export PRIME_AGENT_DAEMON_SOCKET="${PRIME_AGENT_DAEMON_SOCKET:-$install_dir/daemon.sock}"

# Do not inherit Prime Inference authentication into the audit.
unset PRIME_API_KEY PRIME_TEAM_ID
export DO_NOT_TRACK=1

# Seed a fresh local profile before any interactive startup. Do not alter an
# existing profile; the audit preflight rejects stale or conflicting settings.
# The installed runtime and the run's private parent already exist.
state_parent="$(CDPATH= cd -- "$(dirname -- "$PRIME_AGENT_CODING_AGENT_DIR")" && pwd -P)"
state_leaf="$(basename -- "$PRIME_AGENT_CODING_AGENT_DIR")"
case "$state_parent/" in
  "$project_dir/"*) ;;
  *) printf '%s\n' 'Prime Agent state must reside inside ontos-analysis.' >&2; exit 1 ;;
esac
case "$state_leaf" in
  .|..) printf '%s\n' 'Invalid Prime Agent state directory.' >&2; exit 1 ;;
esac
state_dir="$state_parent/$state_leaf"
if [ -L "$state_dir" ] || [ -L "$state_dir/settings.json" ]; then
  printf '%s\n' 'Symlinks are not permitted for Prime Agent state or settings.' >&2
  exit 1
fi
umask 077
mkdir -p "$state_dir"
export PRIME_AGENT_CODING_AGENT_DIR="$state_dir"
if [ ! -e "$state_dir/settings.json" ]; then
  (set -C; cat "$project_dir/templates/prime-agent-settings.json" > "$state_dir/settings.json")
elif [ ! -f "$state_dir/settings.json" ]; then
  printf '%s\n' 'Invalid Prime Agent settings file.' >&2
  exit 1
fi

# Bare print invocations use the Codex subscription audit defaults.
case "${1:-}" in
  --print|-p)
    set -- --provider openai-codex --model gpt-6.2-sol --thinking high "$@"
    ;;
esac

cd "$project_dir"
exec "$install_dir/bin/prime-agent" "$@"
