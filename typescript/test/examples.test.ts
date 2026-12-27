import assert from "node:assert/strict";
import { test } from "node:test";

import { Client, V2JsonError } from "../src/client.ts";
import { run as decodeSample } from "../src/decodeSample.ts";
import { NEW_STATION_ID, run as roundtrip } from "../src/roundtrip.ts";
import { run as spatemPhases } from "../src/spatemPhases.ts";

const client = new Client(process.env.V2JSON_URL);

test("decodes a CAM sample", async () => {
  const out = await decodeSample(client, "cam");
  assert.equal(out.messageType, "CAM");
  assert.equal(typeof out.stationId, "number");
});

test("round trip keeps the edited station id", async () => {
  const out = await roundtrip(client);
  assert.equal(out.stationId, NEW_STATION_ID);
});

test("lists SPATEM phases", async () => {
  const phases = await spatemPhases(client);
  assert.ok(phases.length > 0);
});

test("bad hex raises with status 400", async () => {
  await assert.rejects(client.decode("zz"), (e: unknown) => e instanceof V2JsonError && e.status === 400);
});

test("verify reports a clean round trip", async () => {
  const sample = await client.sample("cpm");
  assert.equal((await client.verify(sample.hex)).round_trip, true);
});
