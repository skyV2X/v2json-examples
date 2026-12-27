"""Decode a CAM, change the station id, encode it back and decode the result."""
from v2json import Client, station_id_key

NEW_STATION_ID = 424242


def run(client: Client) -> dict:
    sample = client.sample("cam")
    variant = sample["variant"]

    decoded = client.decode(sample["hex"], variant, enrich=False)
    payload = decoded["payload"]
    key = station_id_key(payload["header"])
    payload["header"][key] = NEW_STATION_ID

    encoded = client.encode(payload, variant)
    again = client.decode(encoded["hex"], variant, enrich=False)
    return {
        "type": variant,
        "station_id": again["payload"]["header"][key],
        "bytes": len(encoded["hex"]) // 2,
    }


if __name__ == "__main__":
    print(run(Client()))
