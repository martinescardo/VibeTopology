#!/usr/bin/env bash
# Check VibeTopology again on x86-64 Linux, the platform on which AnTT vouches
# for its verdicts, in two steps:
#
#   1. `antt check source`, whose verdicts are those of AnTT's main kernel,
#      with a fresh cache, into which it writes the checked items;
#   2. `antt-core` on that cache, which has AnTT's proved kernel check every
#      item again from an empty kernel. The proved kernel runs on Linux alone.
#
# Usage, from anywhere:
#
#     translation/check-linux.sh [WORK]
#
# WORK, by default a new temporary folder, receives AnTT's sources at the
# version used for the translation, their build, the cache and the logs
# check.log and core.log. A second run with the same WORK reuses the sources
# and the build. The script needs git, a C compiler and rustup; AnTT's
# rust-toolchain.toml chooses the compiler. Both steps report their times.
# Exit status 0 means that both checks passed: the last line of core.log is
# then `passed`.

set -euo pipefail

RATTLE=https://github.com/anthropics/rattle
COMMIT=3237c1496bb7566637d2bacf51c67d8c984d4e56

here=$(cd "$(dirname "$0")/.." && pwd)
if [ "$(uname -s)-$(uname -m)" != Linux-x86_64 ]; then
  echo "check-linux.sh: this check is for x86-64 Linux, and this is $(uname -s)-$(uname -m)" >&2
  exit 2
fi
work=${1:-$(mktemp -d)}
mkdir -p "$work"
work=$(cd "$work" && pwd)

if [ ! -d "$work/rattle/.git" ]; then
  git clone --quiet "$RATTLE" "$work/rattle"
fi
git -C "$work/rattle" checkout --quiet "$COMMIT"
(cd "$work/rattle/antt" && cargo build --release -p antt -p antt-core)
bin=$work/rattle/antt/target/release

cache=$(mktemp -d "$work/cache.XXXXXX")
jobs=$(nproc)
echo "AnTT at $COMMIT, $jobs threads, cache $cache"

cd "$here"
echo "== antt check source (main kernel)"
start=$(date +%s)
ANTT_CACHE_DIR=$cache "$bin/antt" check source 2>&1 | tee "$work/check.log"
echo "antt check: $(( $(date +%s) - start )) s"

echo "== antt-core (proved kernel)"
start=$(date +%s)
"$bin/antt-core" -j "$jobs" "$cache" 2>&1 | tee "$work/core.log"
echo "antt-core: $(( $(date +%s) - start )) s"
