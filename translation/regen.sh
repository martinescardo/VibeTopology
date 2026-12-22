#!/bin/bash
# Translate the TypeTopology modules listed in ROOTS into AnTT, from scratch.
#
#   translation/regen.sh WORKDIR
#
# WORKDIR must not exist yet, unless it is that of a run that was interrupted while agda2antt
# was reflecting on the modules, which the script then carries on, keeping the modules that
# were finished. The script copies TypeTopology at the version in
# TYPETOPOLOGY-VERSION into it, applies builtins.patch, ir-codes.patch and
# splitting.patch, runs Agda 2.8.0 and agda2antt, writes the tables of what AnTT refuses and why
# (WORKDIR/residue), and keeps only the declarations that AnTT admits
# (WORKDIR/tree/src). It changes nothing outside WORKDIR, and ends by printing the two
# commands that install the result in this project.
#
# Settings, with their defaults:
#   TYPETOPOLOGY  ~/claude/TypeTopology               (a clone that has the version)
#   ANTT_BIN      ~/claude/TypeTopologyAnTT/bin       (antt and agda2antt)
#   AGDA          ~/bin/agda-2.8.0
#   JOBS          4     (how many modules Agda reflects on at once; one of them,
#                 TypeTopology.CompactTotallySeparatedTypesArticle, needs about 10 GB of memory
#                 and the others up to 2 GB each, so give 1 on a small machine)
set -euo pipefail
HERE=$(cd "$(dirname "$0")/.." && pwd)
TT=${TYPETOPOLOGY:-$HOME/claude/TypeTopology}
BIN=${ANTT_BIN:-$HOME/claude/TypeTopologyAnTT/bin}
AGDA=${AGDA:-$HOME/bin/agda-2.8.0}
JOBS=${JOBS:-4}
REV=$(cat "$HERE/translation/TYPETOPOLOGY-VERSION")
if [[ $# -ne 1 ]]; then
  echo "usage: $0 WORKDIR (a new directory, or that of an interrupted run)" >&2
  exit 2
fi
WORK=$1
if [[ -e $WORK && ( ! -e $WORK/queue.txt || -e $WORK/gathered ) ]]; then
  echo "$0: $WORK exists; give a new directory" >&2
  exit 2
fi
mkdir -p "$WORK"
WORK=$(cd "$WORK" && pwd)
TREE=$WORK/tree
BASE=$WORK/base

if [[ ! -e $WORK/queue.txt ]]; then

# TypeTopology at the fixed version, with its built-in types made Agda's own: Agda binds
# each built-in once, and the reflection that agda2antt runs inside Agda needs Agda's.
LIB=$WORK/TypeTopology-$REV
mkdir -p "$LIB"
git -C "$TT" archive "$REV" source typetopology.agda-lib | tar -x -C "$LIB"
patch -s -d "$LIB" -p1 < "$HERE/translation/builtins.patch"
# the inductive-recursive codes of the ordinals as an indexed family (Martin's decision of
# 2026-12-20; README, 'Changes to TypeTopology')
patch -s -d "$LIB" -p1 < "$HERE/translation/ir-codes.patch"
# Shulman's splitting construction stated without its hypothesis Fun-Ext, which every theorem
# that uses it assumes (Martin's decision of 2026-12-21; the same section of the README)
patch -s -d "$LIB" -p1 < "$HERE/translation/splitting.patch"

# the AnTT library that the translation is written into
mkdir -p "$TREE/src"
echo '{"name": "VibeTopology"}' > "$TREE/antt-project.json"
cp "$HERE/translation/SPELLINGS.tsv" "$TREE/"
# the hand repairs, which agda2antt reads beside SPELLINGS.tsv
if [[ -d $HERE/translation/overrides ]]; then
  cp -R "$HERE/translation/overrides" "$TREE/"
fi

grep -v '^#' "$HERE/translation/ROOTS" | grep . > "$WORK/roots.txt"

# First Agda type-checks all the modules, once, in the folder BASE.
mkdir "$BASE"
mv "$LIB" "$BASE/"
LIB=$BASE/TypeTopology-$REV
echo "$LIB/typetopology.agda-lib" > "$BASE/libraries"
# (agda2antt writes this same file, and Agda allows one .agda-lib file in a folder)
printf 'name: agda2antt-dump\ninclude: .\ndepend: TypeTopology\nflags: --without-K\n' > "$BASE/agda2antt-dump.agda-lib"
{ echo "module Warm where"; sed 's/^/import /' "$WORK/roots.txt"; } > "$BASE/Warm.agda"
(cd "$BASE" && "$AGDA" --library-file="$BASE/libraries" --no-forcing ${AGDA_CHECK_FLAGS:-} \
  Warm.agda > "$WORK/check.log" 2>&1) || { tail -20 "$WORK/check.log" >&2; exit 1; }

# Then JOBS workers, each in a copy of BASE of its own, take the modules from a common queue,
# those with the most imports first, and agda2antt dumps each through Agda's reflection.
mkdir "$WORK/claims" "$WORK/logs" "$WORK/dumps"
while read -r m; do
  echo "$(grep -c 'import' "$LIB/source/${m//.//}".lagda* | head -1) $m"
done < "$WORK/roots.txt" | sort -k1,1nr | cut -d' ' -f2 > "$WORK/queue.new"
mv "$WORK/queue.new" "$WORK/queue.txt"

else
  # an interrupted run: the modules begun and not finished go back into the queue
  LIB=$BASE/TypeTopology-$REV
  rm -f "$WORK/failed.txt"
  for c in "$WORK"/claims/*; do
    m=${c##*/}
    if ! grep -q "in its closure dumped to" "$WORK/logs/$m.log" 2>/dev/null; then
      rmdir "$c"
      rm -f "$WORK"/worker*/dumps/"$m.dump"
    fi
  done
  echo "carrying on, with $(ls "$WORK/claims" | wc -l | tr -d ' ') modules finished"
fi
worker() {
  local w=$WORK/worker$1 m
  if [[ ! -d $w ]]; then
    cp -Rc "$BASE" "$w" 2>/dev/null || { rm -rf "$w"; cp -R "$BASE" "$w"; }
  fi
  while read -r m; do
    mkdir "$WORK/claims/$m" 2>/dev/null || continue
    "$BIN/agda2antt" dump --library "$w/TypeTopology-$REV/typetopology.agda-lib" --agda "$AGDA" \
      --agda-flags "--without-K" --work "$w" "$m" < /dev/null > "$WORK/logs/$m.log" 2>&1 ||
      echo "$m" >> "$WORK/failed.txt"
  done < "$WORK/queue.txt"
}
for ((i = 1; i <= JOBS; i++)); do worker "$i" & done
wait
if [[ -e $WORK/failed.txt ]]; then
  echo "$0: these modules could not be dumped (see $WORK/logs):" >&2
  cat "$WORK/failed.txt" >&2
  exit 1
fi
files=()
touch "$WORK/gathered"
while read -r m; do
  mv "$WORK"/worker*/dumps/"$m.dump" "$WORK/dumps/"
  files+=("$WORK/dumps/$m.dump")
done < "$WORK/roots.txt"

"$BIN/agda2antt" emit --let-antt-judge-matches --library "$LIB/typetopology.agda-lib" \
  --work "$WORK" --out "$TREE/src" "${files[@]}"
"$BIN/agda2antt" residue --root "$TREE" --antt "$BIN/antt" --work "$WORK"
"$BIN/agda2antt" prune --root "$TREE" --antt "$BIN/antt" --work "$WORK"
(cd "$TREE" && "$BIN/antt" check --no-cache src | tail -1)

echo
echo "To install the result in $HERE:"
echo "  rsync -a --delete $TREE/src/ $HERE/source/"
echo "  rsync -a --delete $WORK/residue/ $HERE/residue/"
