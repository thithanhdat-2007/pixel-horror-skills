# Progression check

Export or derive a directed room graph from the map's physically walkable connections. The checker supports monotonic progression: room pickups permanently grant reusable keys or flags. Put two edges in the graph for each bidirectional connection. Put one edge for a one-way drop, transition or door.

```json
{
  "start": "lobby",
  "exit": "stairs",
  "required": ["read_notice"],
  "rooms": {
    "lobby": {"links": [{"to": "office"}, {"to": "stairs", "requires": ["staff_key", "read_notice"]}]},
    "office": {"grants": ["staff_key", "read_notice"], "links": [{"to": "lobby"}]},
    "stairs": {}
  }
}
```

Run `python scripts/check_progression.py MAP.json` from the skill directory. A reachable exit must carry all required flags. The checker flags a reachable exit entered too early, missing goals, and any reachable nonterminal state with no route to a valid exit. Exit is terminal. The output includes one valid route when available. The checker is a graph-level check. Blocked cells, disconnected tile islands and initial pickup accessibility must be verified when building the graph.
