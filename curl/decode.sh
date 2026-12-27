#!/usr/bin/env bash
set -euo pipefail
. "$(dirname "$0")/common.sh"

hex="${1:-$(curl -fsS "$BASE_URL/samples/cam" | jq -r .hex)}"

curl -fsS -X POST "$BASE_URL/decode" \
  -H 'Content-Type: application/json' \
  -d "$(jq -n --arg hex "$hex" '{hex: $hex, type: "auto"}')" \
  | jq '{success, message_type, standard: .metadata.standard_name, cdd: .metadata.cdd_version, stationID: (.payload.header.stationID // .payload.header.stationId)}'
