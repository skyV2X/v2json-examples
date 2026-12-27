import { Client, stationIdKey } from "./client.ts";

export const NEW_STATION_ID = 424242;

export async function run(client: Client) {
  const sample = await client.sample("cam");
  const type: string = sample.variant;

  const decoded = await client.decode(sample.hex, type, false);
  const payload = decoded.payload;
  const key = stationIdKey(payload.header);
  payload.header[key] = NEW_STATION_ID;

  const encoded = await client.encode(payload, type);
  const again = await client.decode(encoded.hex, type, false);
  return {
    type,
    stationId: again.payload.header[key] as number,
    bytes: (encoded.hex as string).length / 2,
  };
}

if (import.meta.main) {
  console.log(await run(new Client()));
}
