#!/bin/bash
# Installs the Launchkey start projects for GarageBand and Logic Pro.
#
#   bash install.sh            install for the apps found on this Mac
#   bash install.sh file.zip   use a zip you already downloaded
#
# It never overwrites a project, asks for no password and changes no settings.
set -euo pipefail

URL="https://coachsteff.github.io/launchkey-mk4-handbook/downloads/launchkey-start-projects.zip"
BANK_SOURCE="/System/Library/Components/CoreAudio.component/Contents/Resources/gs_instruments.dls"
BANK_SHA="739d277474bddeb120372625b70c83c653faaee44de26c3191848cc6c64bfb74"
# A shared folder, so that "5 Just Play" finds its sounds under any user name.
BANK_DIR="/Users/Shared/Library/Audio/Sounds/Banks"
MUSIC="${LAUNCHKEY_MUSIC_DIR:-$HOME/Music}"

# make_bank NAME [OFFSET:OLD:NEW ...]
# Copies the sound bank that comes with macOS and changes a few bytes in the
# copy: which instrument the keys play, and how loud it is. The drums that the
# pads play on channel 10 stay as they are.
make_bank() {
  local target="$BANK_DIR/$1" temp offset old new edit
  shift
  [ -e "$target" ] && return 0
  temp=$(mktemp "$BANK_DIR/.launchkey.XXXXXX")
  cat "$BANK_SOURCE" > "$temp"
  for edit in "$@"; do
    IFS=: read -r offset old new <<< "$edit"
    if [ "$(od -An -tu1 -j "$offset" -N 1 "$temp" | tr -d ' ')" != "$old" ]; then
      rm -f "$temp"
      echo "Unexpected content in the macOS sound bank." >&2
      return 1
    fi
    printf "\\x$(printf %x "$new")" | dd of="$temp" bs=1 seek="$offset" conv=notrunc 2>/dev/null
  done
  chmod 644 "$temp"
  mv "$temp" "$target"
}

make_banks() {
  if [ "$(shasum -a 256 "$BANK_SOURCE" 2>/dev/null | cut -d' ' -f1)" != "$BANK_SHA" ]; then
    echo "! This macOS has a different sound bank, so \"5 Just Play\" for GarageBand will not sound right."
    echo "  The other projects are not affected."
    return 0
  fi
  mkdir -p "$BANK_DIR"
  make_bank "Launchkey 1 Piano.dls"
  make_bank "Launchkey 2 Electric piano.dls" 64:0:4 11254:4:0 11320:211:171 11416:211:171 11512:211:171 11608:211:171 11704:174:134
  make_bank "Launchkey 3 Organ.dls" 64:0:16 31942:16:0 32008:190:120 32104:200:130 32200:161:91 32296:141:71
  make_bank "Launchkey 4 Guitar.dls" 64:0:24 44998:24:0
  make_bank "Launchkey 5 Strings.dls" 64:0:48 84630:48:0 84696:206:146 84792:206:146 84888:191:131
  make_bank "Launchkey 6 Synthesizer.dls" 64:0:81 125412:81:0 125478:234:124 125574:0:146 125575:0:255 125670:249:139 125766:239:129 125862:229:119
  echo "Sounds for \"5 Just Play\": $BANK_DIR"
}

# copy_projects FROM TO
copy_projects() {
  local project name
  mkdir -p "$2"
  for project in "$1"/*; do
    name=$(basename "$project")
    if [ -e "$2/$name" ]; then
      echo "  kept    $name (already there)"
    else
      cp -R "$project" "$2/"
      echo "  added   $name"
    fi
  done
}

has_app() { [ -d "/Applications/$1.app" ] || [ -d "$HOME/Applications/$1.app" ]; }

main() {
  [ "$(uname)" = Darwin ] || { echo "These projects need a Mac." >&2; exit 1; }
  work=$(mktemp -d)
  trap 'rm -rf "$work"' EXIT

  local zip="${1:-}" found=""
  if [ -z "$zip" ]; then
    zip="$work/projects.zip"
    echo "Downloading the projects..."
    curl -fsSL "$URL" -o "$zip"
  fi
  ditto -xk "$zip" "$work/unpacked"
  local from="$work/unpacked/Launchkey Start Projects"

  if has_app GarageBand; then
    found=yes
    echo "GarageBand: $MUSIC/GarageBand/Launchkey"
    copy_projects "$from/GarageBand" "$MUSIC/GarageBand/Launchkey"
    make_banks
  fi
  if has_app "Logic Pro"; then
    found=yes
    echo "Logic Pro: $MUSIC/Logic/Launchkey"
    copy_projects "$from/Logic Pro" "$MUSIC/Logic/Launchkey"
  fi
  if [ -z "$found" ]; then
    echo "Install GarageBand or Logic Pro first, then run this again." >&2
    exit 1
  fi
  echo "Done. Open the folder above in Finder and double-click \"1 Piano\"."
}

main "$@"
