---
name: pixel-map-design
description: Build or revise playable 2D tile maps from a scenario, including room and corridor layouts, school floors, locked doors, keys, story triggers, and transitions. Use for fixed or seeded maps destined for Unity, Godot, Tiled, or LDtk.
---

# Pixel map design

Read the current scenario, game engine, art direction, existing levels, tile size, player collider, and map import conventions. Treat plot beats and gating as gameplay data. Follow the project's camera, pixel style, and tilesets. If no engine is declared or detectable, build a portable draft with map data and a labeled preview.

## Choose the map workflow

- **Fixed story map:** Outline spawn, required objectives, clue order, exit, and optional detours. Place authored rooms and doorways before decoration. Use the project's existing editor or native format. Use Tiled or LDtk when the engine pipeline already supports it or the user requests it.
- **Seeded variation:** Keep essential rooms, transitions, and story beats anchored. Vary eligible rooms, branches, or decorations with a recorded seed. Build a connected room graph before rasterizing rooms and corridors. Use BSP for rectilinear layouts or a spanning tree plus intentional loops for room graphs. Cap invalid-seed retries and report failures with their seeds.
- Read [source routing](references/sources.md) for the selected workflow. Use sources as references and implement an original layout. Use the existing `generate2dmap` skill, if available, for custom tilesets and engine exports. Ask the appropriate visuals skill for art only when the task requires new images.

## Author and verify

1. Build floor, walls/solid collision, decoration, and gameplay objects as separate layers. Record stable object IDs for spawn, keys, door links, hiding spots, triggers, and inter-floor exits. Check facing and landing coordinates at both ends of each transition.
2. Verify physical walkability at the level grid or collision geometry before testing story progression. Derive graph edges only from physically traversable doorways, corridors, or directed transitions. Check width, blockers, corner clipping, and safe landing cells.
3. Walk the progression from spawn to the exit. For reusable keys and one-shot flags, run `python scripts/check_progression.py MAP.json` relative to the skill directory using the format described in [progression verification](references/progression.md). For consumable keys, switches that reset, or irreversible world changes, use a state model matching the game's mechanics. Check optional paths for softlocks and prevent exits from bypassing required story events.
4. Export source data and a labeled preview. For an engine implementation, import through the project's usual pipeline and verify collision, object bindings, transitions, and a playable route. Report which checks ran. If the engine is unavailable, deliver the validated editable map and describe what still needs an engine check.
