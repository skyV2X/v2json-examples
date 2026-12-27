<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/skyv2x-logo-dark.svg">
    <img src="assets/skyv2x-logo-light.svg" alt="SkyV2X" width="280">
  </picture>
</p>

# V2JSON examples

Client examples for the public [V2JSON](https://v2json.skyv2x.com) API. MIT license. No key or account needed, limit of 120 requests per minute per IP.

| Example | curl | Python | TypeScript |
|---|---|---|---|
| Decode a reference sample | `curl/decode.sh` | `python/decode_sample.py` | `typescript/src/decodeSample.ts` |
| Encode a DENM | `curl/encode.sh` | `python/v2json.py` | `typescript/src/client.ts` |
| Verify a round trip | `curl/verify.sh` | `python/v2json.py` | `typescript/src/client.ts` |
| Edit a field and re-encode | `curl/roundtrip.sh` | `python/roundtrip.py` | `typescript/src/roundtrip.ts` |
| Read signal groups from a SPATEM | | `python/spatem_phases.py` | `typescript/src/spatemPhases.ts` |
| Decode a file of hex messages | | `python/decode_file.py` | |

## Run

```sh
curl/roundtrip.sh
(cd python && pip install -r requirements.txt && python roundtrip.py)
(cd typescript && npm install && node src/roundtrip.ts)
```

curl needs `jq`. TypeScript needs Node 22.18 or later.

## Test

```sh
(cd python && pip install -r requirements-dev.txt && pytest)
(cd typescript && npm test)
```

## Notes

- Encoding needs an explicit `type`. For CAM use `cam_en` or `cam_ts`, which a reference sample returns in `variant`.
- Decode with `enrich: false` before encoding, since the encoder rejects the `_*` fields that enrichment adds.
- CAM EN names the station field `stationID` and CAM TS names it `stationId`.

[OpenAPI](https://v2json.skyv2x.com/openapi.json) · [Interactive reference](https://v2json.skyv2x.com/docs)
