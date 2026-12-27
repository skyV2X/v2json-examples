import io
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import decode_file
import decode_sample
import roundtrip
import spatem_phases
from v2json import Client, V2JsonError


@pytest.fixture(scope="module")
def client():
    return Client(base_url=os.environ.get("V2JSON_URL", "https://v2json.skyv2x.com/api/v1"))


def test_decode_sample_cam(client):
    out = decode_sample.run(client, "cam")
    assert out["message_type"] == "CAM"
    assert isinstance(out["station_id"], int)


def test_roundtrip_changes_station_id(client):
    out = roundtrip.run(client)
    assert out["station_id"] == roundtrip.NEW_STATION_ID


def test_spatem_phases(client):
    phases = spatem_phases.run(client)
    assert phases and all("event_state" in p for p in phases)


def test_decode_file_reports_each_line(client):
    cam = client.sample("cam")["hex"]
    rows = decode_file.run(client, io.StringIO(f"# header\n{cam}\n\nzz\n"))
    assert [r["ok"] for r in rows] == [True, False]
    assert rows[1]["line"] == 4


def test_bad_hex_raises(client):
    with pytest.raises(V2JsonError) as e:
        client.decode("zz")
    assert e.value.status == 400


def test_verify_round_trip(client):
    sample = client.sample("cpm")
    assert client.verify(sample["hex"])["round_trip"] is True
