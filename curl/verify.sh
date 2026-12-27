#!/usr/bin/env bash
set -euo pipefail
. "$(dirname "$0")/common.sh"

hex="${1:-$(curl -fsS "$BASE_URL/samples/cpm" | jq -r .hex)}"

curl -fsS -X POST "$BASE_URL/verify" \
  -H 'Content-Type: application/json' \
  -d "$(jq -n --arg hex "$hex" '{hex: $hex}')" \
  | jq '{success, round_trip, message_type, original_bytes, reencoded_bytes}'
