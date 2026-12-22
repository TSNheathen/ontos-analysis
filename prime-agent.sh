#!/bin/sh
set -eu

project_dir="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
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

# Bare print invocations use the audit defaults; explicit CLI flags can override.
case "${1:-}" in
  --print|-p)
    set -- --provider prime-inference --model openai/gpt-6.2-sol --thinking high "$@"
    ;;
esac

cd "$project_dir"
exec "$install_dir/bin/prime-agent" "$@"
