#!/bin/sh

DIR="$(cd "$(dirname "$0")" && pwd)"
export SZI_DATA_DIR="$DIR/data"
BIN="$DIR/szi/szi"

if [ -x "$BIN" ] && "$BIN" --version >/dev/null 2>&1; then
    exec "$BIN" "$@"
fi

TMP="${TMPDIR:-/tmp}/szi-sppr-$(id -u)"
echo "Прямой запуск недоступен, копирую программу в $TMP ..."
rm -rf "$TMP"
mkdir -p "$TMP"
cp -r "$DIR/szi" "$TMP/"
chmod +x "$TMP/szi/szi"
exec "$TMP/szi/szi" "$@"
