import { Client } from "./client.ts";

export async function run(client: Client) {
  const sample = await client.sample("spatem");
  const { payload } = await client.decode(sample.hex, sample.variant, false);
  const phases: { signalGroup: number; eventState: string }[] = [];
  for (const intersection of payload.spat.intersections) {
    for (const state of intersection.states ?? []) {
      for (const event of state["state-time-speed"] ?? []) {
        phases.push({ signalGroup: state.signalGroup, eventState: event.eventState });
      }
    }
  }
  return phases;
}

if (import.meta.main) {
  for (const phase of await run(new Client())) console.log(phase);
}
