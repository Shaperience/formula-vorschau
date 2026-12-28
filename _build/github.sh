#!/bin/sh
# Baut die Website und füllt den Ordner "… – Upload GitHub" neu
set -e
P="$(cd "$(dirname "$0")/.." && pwd)"; U="$P – Upload GitHub"
python3 "$P/_build/build.py"
mkdir -p "$U"
rsync -a --delete --delete-excluded --exclude '.DS_Store' --exclude '__pycache__' --exclude '/buchung/konfig.php' --include '/buchung/daten/.htaccess' --exclude '/buchung/daten/*' \
  --exclude '/assets/img/team.jpg' --exclude '/assets/img/team-s.jpg' --exclude '/assets/img/tempo-s.jpg' --filter 'P /.git' --filter 'H /.git' "$P/" "$U/"
echo "$U"
