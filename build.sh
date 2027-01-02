#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

if [[ ! -f keyboard.base.toml ]]; then
  echo "Finner ikke keyboard.base.toml" >&2
  exit 1
fi

if [[ ! -f secrets.toml ]]; then
  echo "Finner ikke secrets.toml" >&2
  exit 1
fi

# Slett den midlertidige keyboard.toml uansett om byggingen lykkes, feiler eller avbrytes
trap 'rm -f keyboard.toml' EXIT

umask 077
cat keyboard.base.toml secrets.toml >keyboard.toml

# Bygger både central og peripheral (bytt ut hvis du bruker et eget flash-verktøy)
# cargo build --release
touch build.rs && cargo make uf2 --release

echo "Sett tastaturet i flash-modus nå. Flasher om 10 sekunder..."
sleep 10
cp ./rmk-minidox-central.uf2 "/run/media/$USER/RPI-RP2/"
