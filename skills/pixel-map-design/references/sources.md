# Map source routing

## Editors and importers

- [Tiled](https://github.com/mapeditor/tiled) for layered fixed maps with gameplay object layers. The supplied Tiled-Editor organization URL did not resolve, so use the canonical editor repository. Prefer the format already supported by the game.
- [LDtkToUnity](https://github.com/Cammin/LDtkToUnity) for Unity and [Godot LDtk Importer](https://github.com/heygleeson/godot-ldtk-importer) for Godot 4. Check compatible versions and preserve entity fields and level transitions across reimports.
- [Owen Jackson's tilemap tool](https://github.com/Owen-Jackson/2D-Procedural-Tilemap-Tool) demonstrates neighbor autotiling and BSP on Unity 5.6. Use the ideas when working on newer Unity versions.
- [Tile Map Level Editor](https://github.com/LionelQD/Tile-Map-Level-Editor) for lightweight layered editing and JSON/CSV. Keep gameplay object data alongside CSV when it cannot represent typed entities.

## Seeded layouts

- [2D Procedural Dungeon Crawler](https://github.com/TheRealDammy/2DProceduralDungeonCrawler) for grid carving, BSP and rendering to Unity Tilemap.
- [Vincent VD's generator](https://github.com/Vincent-VD/Procedural-Dungeon-Generation) for separating rooms and connecting corridors.
- [AtlantiaKing's generator](https://github.com/AtlantiaKing/Procedural-2D-Dungeon-Generator) for triangulation, minimum spanning trees and key/door solvability ideas.
- [node-roguelike](https://github.com/tlhunter/node-roguelike) for comparing 2D generators. [Dungeon-Generator](https://github.com/Adrian104/Dungeon-Generator) for predictable seeded BSP.

## Interaction and atmosphere

- [SKAARL](https://github.com/UoB-COMSM0166/2026-group-12) as a game prototype to inspect for transitions, grid collision and state integration.
- [Makulu Game Studio](https://github.com/raymerjacque/Makulu-Game-Studio) is a 3D PlayCanvas-based project. Consult only relevant interaction or atmosphere ideas when confirmed in the source, and keep the 2D project on its own engine.
- [Twilight Zone](https://github.com/oneder2/twilight-zone) for studying event pacing in a Unity school-horror prototype. Derive a new floor plan, room sequence and visual identity from the current scenario.
