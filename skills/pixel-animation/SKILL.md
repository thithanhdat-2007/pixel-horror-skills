---
name: pixel-animation
description: Create, revise, animate, validate, or export pixel sprites, walk and run cycles, directional characters, and sprite sheets for games.
---

# Pixel animation

Read the current brief, art guide, existing sprites, engine import settings and animation conventions. Infer view, cell size, palette, pivot, directional order and timing from project assets. Use the latest style request. State any reversible assumptions.

- For existing art, preserve the editable master. Use [Aseprite](https://github.com/aseprite/aseprite) for frame edits and [batch export](https://aseprite.org/docs/cli/) when installed. Example: `aseprite -b input.aseprite --sheet sheet.png --data sheet.json --format json-array`. Use [Pixelorama](https://github.com/Orama-Interactive/Pixelorama) for editable frames, onion skinning and documented exports.
- For new art and motion, locate the installed [Agent Sprite Forge](https://github.com/0x0funky/agent-sprite-forge) skills `generate2dsprite` and `video2dsprite` and read their instructions. Use the dedicated pixel workflow, choose native character height early and reuse one approved master across actions. Resolve image and video providers separately. If the Antigravity image server is overloaded, use signed-in Codex CLI ImageGen when configured.
- Use [SpriteBrew](https://github.com/GAlbanese09/spritebrew) when already configured and appropriate for the shot. Review its AGPL-3.0 terms before adopting its code. Send project art to an external provider only if authorized for that asset.
- If a provider is unavailable, continue any local frame cleanup, timing, export or validation that can be done with the assets on hand. Report any missing prerequisite and which outputs remain incomplete.

Check silhouettes at native scale, consistent pixel grid, palette, pivot, ground contact, frame bounds and alpha. Preview loops with nearest-neighbor scaling. Review foot plants and cadence for walks/runs. Verify directional mapping and mirror only if asymmetrical details allow it. Export a PNG sheet and frame metadata with verified frame order and durations. Match Unity PPU, point filtering, slicing and Animator conventions when applicable.
