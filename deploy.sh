#!/bin/bash
# Usage: ./deploy.sh game-of-life
set -e
PROJECT="$1"
BOARD="/Volumes/CIRCUITPY"

[ -d "$BOARD" ] || { echo "CIRCUITPY not mounted"; exit 1; }
[ -d "$PROJECT" ] || { echo "No such project: $PROJECT"; exit 1; }

rsync -rv --exclude='lib' --exclude='requirements.txt' \
      --exclude='*.example' --exclude='.DS_Store' --exclude='._*' \
      "$PROJECT"/ "$BOARD"/

# Install this project's libraries onto the board
[ -f "$PROJECT/requirements.txt" ] && circup install -r "$PROJECT/requirements.txt"

sync
dot_clean "$BOARD" 2>/dev/null || true
echo "Deployed $PROJECT"