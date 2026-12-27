"""Decode a reference sample and print what the response carries."""
import sys

from v2json import Client, station_id_key


def run(client: Client, type_id: str = "cam") -> dict:
    sample = client.sample(type_id)
    result = client.decode(sample["hex"], sample["variant"])
    header = result["payload"]["header"]
    return {
        "message_type": result["message_type"],
        "standard": result["metadata"].get("standard_name"),
        "cdd_version": result["metadata"].get("cdd_version"),
        "station_id": header[station_id_key(header)],
    }


if __name__ == "__main__":
    print(run(Client(), sys.argv[1] if len(sys.argv) > 1 else "cam"))
