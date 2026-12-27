"""Decode a file with one hex message per line."""
import sys

from v2json import Client, V2JsonError


def run(client: Client, lines) -> list[dict]:
    rows = []
    for number, line in enumerate(lines, 1):
        hex_string = line.strip()
        if not hex_string or hex_string.startswith("#"):
            continue
        try:
            result = client.decode(hex_string, enrich=False)
            rows.append({"line": number, "ok": result["success"], "type": result["message_type"]})
        except V2JsonError as e:
            rows.append({"line": number, "ok": False, "error": e.detail})
    return rows


if __name__ == "__main__":
    source = open(sys.argv[1]) if len(sys.argv) > 1 else sys.stdin
    for row in run(Client(), source):
        print(row)
