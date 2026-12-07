#!/bin/sh
# Build every bank under content/s*/ then the index.
set -e
export PYTHONHASHSEED=0
cd "$(dirname "$0")"
for f in s*/*.py; do python3 -I "$f"; done
for f in subj_*.py; do python3 -I "$f"; done
for f in igc_*.py; do [ "$f" = igc_common.py ] || python3 -I "$f"; done
for f in al_*.py; do [ "$f" = al_common.py ] || python3 -I "$f"; done
python3 -I -c "import sys; sys.path.insert(0,'.'); import qlib; qlib.index()"
