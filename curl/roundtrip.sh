#!/usr/bin/env bash
set -euo pipefail
. "$(dirname "$0")/common.sh"

post() {
  curl -fsS -X POST "$BASE_URL/$1" -H 'Content-Type: application/json' -d "$2"
}

sample=$(curl -fsS "$BASE_URL/samples/cam")
variant=$(jq -r .variant <<<"$sample")

decoded=$(post decode "$(jq -c '{hex, type: .variant, enrich: false}' <<<"$sample")")
edited=$(jq -c '.payload.header |= (if has("stationID") then .stationID = 424242 else .stationId = 424242 end)' <<<"$decoded")
encoded=$(post encode "$(jq -c --arg t "$variant" '{payload: .payload, type: $t}' <<<"$edited")")
again=$(post decode "$(jq -c --arg t "$variant" '{hex, type: $t, enrich: false}' <<<"$encoded")")

jq -r '"station id after the round trip: \(.payload.header.stationID // .payload.header.stationId)"' <<<"$again"
