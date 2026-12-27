#!/usr/bin/env bash
set -euo pipefail
. "$(dirname "$0")/common.sh"

curl -fsS -X POST "$BASE_URL/encode" \
  -H 'Content-Type: application/json' \
  -d '{"type": "denm_en", "payload": {"header": {"protocolVersion": 2, "messageID": 1, "stationID": 100003}, "denm": {"management": {"actionID": {"originatingStationID": 100003, "sequenceNumber": 3}, "detectionTime": 1238167890000, "referenceTime": 1238167890000, "eventPosition": {"latitude": 488702000, "longitude": 23502000, "positionConfidenceEllipse": {"semiMajorConfidence": 100, "semiMinorConfidence": 50, "semiMajorOrientation": 0}, "altitude": {"altitudeValue": 5000, "altitudeConfidence": "alt-000-01"}}, "validityDuration": 600, "stationType": 5}, "situation": {"informationQuality": 7, "eventType": {"causeCode": 11, "subCauseCode": 1}}}}}' \
  | jq '{success, hex}'
