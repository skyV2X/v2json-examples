"""List the signal group states of a SPATEM sample."""
from v2json import Client


def run(client: Client) -> list[dict]:
    sample = client.sample("spatem")
    payload = client.decode(sample["hex"], sample["variant"], enrich=False)["payload"]
    phases = []
    for intersection in payload["spat"]["intersections"]:
        for state in intersection.get("states", []):
            for event in state.get("state-time-speed", []):
                phases.append({"signal_group": state["signalGroup"], "event_state": event["eventState"]})
    return phases


if __name__ == "__main__":
    for phase in run(Client()):
        print(phase)
