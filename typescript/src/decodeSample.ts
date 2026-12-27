import { Client, stationIdKey } from "./client.ts";

export async function run(client: Client, typeId = "cam") {
  const sample = await client.sample(typeId);
  const result = await client.decode(sample.hex, sample.variant);
  const header = result.payload.header;
  return {
    messageType: result.message_type as string,
    standard: result.metadata.standard_name as string | undefined,
    cddVersion: result.metadata.cdd_version as string | undefined,
    stationId: header[stationIdKey(header)] as number,
  };
}

if (import.meta.main) {
  console.log(await run(new Client(), process.argv[2] ?? "cam"));
}
