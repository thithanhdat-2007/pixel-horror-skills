"""Check a directed room graph with permanent keys and story flags."""

import argparse
from collections import defaultdict, deque
import json
from pathlib import Path


def verify(data):
    rooms = data["rooms"]
    start, exit_room = data["start"], data["exit"]
    if start not in rooms or exit_room not in rooms:
        raise ValueError("Start and exit must be declared rooms.")
    required = frozenset(data.get("required", []))
    grants = {name: frozenset(room.get("grants", [])) for name, room in rooms.items()}
    edges = {}
    for name, room in rooms.items():
        edges[name] = [
            (link["to"], frozenset(link.get("requires", [])))
            for link in room.get("links", [])
        ]
        for target, _ in edges[name]:
            if target not in rooms:
                raise ValueError(f"{name} links to undeclared room {target}.")

    initial = (start, grants[start])
    parents = {initial: None}
    reverse = defaultdict(set)
    queue = deque([initial])
    goals, early = [], set()
    while queue:
        state = queue.popleft()
        name, items = state
        if name == exit_room:
            missing = required - items
            if missing:
                early.update(missing)
            else:
                goals.append(state)
            continue
        for target, needed in edges[name]:
            if not needed <= items:
                continue
            next_state = (target, items | grants[target])
            reverse[next_state].add(state)
            if next_state not in parents:
                if len(parents) >= 100_000:
                    raise ValueError("State limit reached. Check the graph in smaller sections.")
                parents[next_state] = state
                queue.append(next_state)

    can_finish = set(goals)
    queue.extend(goals)
    while queue:
        for predecessor in reverse[queue.popleft()] - can_finish:
            can_finish.add(predecessor)
            queue.append(predecessor)

    traps = sorted({name for name, items in parents.keys() - can_finish if name != exit_room})
    route = []
    state = goals[0] if goals else None
    while state is not None:
        route.append(state[0])
        state = parents[state]

    return {
        "ok": bool(goals) and not (early or traps),
        "valid_route": route[::-1],
        "early_exit_missing_flags": sorted(early),
        "softlock_rooms": traps,
        "unreachable_rooms": sorted(rooms.keys() - {name for name, _ in parents}),
        "visited_states": len(parents),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("map", type=Path)
    args = parser.parse_args()
    try:
        result = verify(json.loads(args.map.read_text(encoding="utf-8-sig")))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        parser.exit(2, f"Invalid progression graph: {error}\n")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
