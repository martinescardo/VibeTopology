#!/bin/bash
# Translate the TypeTopology modules listed in ROOTS into AnTT, from scratch.
#
#   translation/regen.sh WORKDIR
#
# WORKDIR must not exist yet. The script copies TypeTopology at the version in
# TYPETOPOLOGY-VERSION into it, applies builtins.patch and ir-codes.patch, runs Agda
# 2.8.0 and agda2antt, writes the tables of what AnTT refuses and why
# (WORKDIR/residue), and keeps only the declarations that AnTT admits
# (WORKDIR/tree/src). It changes nothing outside WORKDIR, and ends by printing the two
# commands that install the result in this project.
#
# Settings, with their defaults:
#   TYPETOPOLOGY  ~/claude/TypeTopology               (a clone that has the version)
#   ANTT_BIN      ~/claude/TypeTopologyAnTT/bin       (antt and agda2antt)
#   AGDA          ~/bin/agda-2.8.0
set -euo pipefail
HERE=$(cd "$(dirname "$0")/.." && pwd)
TT=${TYPETOPOLOGY:-$HOME/claude/TypeTopology}
BIN=${ANTT_BIN:-$HOME/claude/TypeTopologyAnTT/bin}
AGDA=${AGDA:-$HOME/bin/agda-2.8.0}
REV=$(cat "$HERE/translation/TYPETOPOLOGY-VERSION")
if [[ $# -ne 1 ]]; then
  echo "usage: $0 WORKDIR (a directory that does not exist yet)" >&2
  exit 2
fi
WORK=$1
if [[ -e $WORK ]]; then
  echo "$0: $WORK exists; give a new directory" >&2
  exit 2
fi
mkdir -p "$WORK"
WORK=$(cd "$WORK" && pwd)

# TypeTopology at the fixed version, with its built-in types made Agda's own: Agda binds
# each built-in once, and the reflection that agda2antt runs inside Agda needs Agda's.
LIB=$WORK/TypeTopology-$REV
mkdir -p "$LIB"
git -C "$TT" archive "$REV" source typetopology.agda-lib | tar -x -C "$LIB"
patch -s -d "$LIB" -p1 < "$HERE/translation/builtins.patch"
# the inductive-recursive codes of the ordinals as an indexed family (Martin's decision of
# 2026-12-20; README, 'Changes to TypeTopology')
patch -s -d "$LIB" -p1 < "$HERE/translation/ir-codes.patch"

# the AnTT library that the translation is written into
TREE=$WORK/tree
mkdir -p "$TREE/src"
echo '{"name": "VibeTopology"}' > "$TREE/antt-project.json"
cp "$HERE/translation/SPELLINGS.tsv" "$TREE/"
# the hand repairs, which agda2antt reads beside SPELLINGS.tsv
if [[ -d $HERE/translation/overrides ]]; then
  cp -R "$HERE/translation/overrides" "$TREE/"
fi

ROOTS=$(grep -v '^#' "$HERE/translation/ROOTS" | grep .)
# shellcheck disable=SC2086
"$BIN/agda2antt" port --library "$LIB/typetopology.agda-lib" --agda "$AGDA" \
  --agda-flags "--without-K" --let-antt-judge-matches --work "$WORK" --out "$TREE/src" $ROOTS
"$BIN/agda2antt" residue --root "$TREE" --antt "$BIN/antt" --work "$WORK"
"$BIN/agda2antt" prune --root "$TREE" --antt "$BIN/antt" --work "$WORK"
(cd "$TREE" && "$BIN/antt" check --no-cache src | tail -1)

echo
echo "To install the result in $HERE:"
echo "  rsync -a --delete $TREE/src/ $HERE/source/"
echo "  rsync -a --delete $WORK/residue/ $HERE/residue/"
