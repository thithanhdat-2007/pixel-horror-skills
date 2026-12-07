---
name: unity-2d-horror-effects
description: Implement Unity URP 2D lighting, flashlight shadows, ghost dissolves, clue outlines, and smooth environmental or UI motion.
---

# Unity 2D horror effects

Inspect Unity version, active URP renderer, package manifest, scenes, prefabs and shared effects. Reuse current systems and review their other consumers before changing shared behavior.

- **Flashlights and shadows:** Follow the active 2D Renderer, Light2D and ShadowCaster2D conventions. Consult [Unity 2D Tech Demos](https://github.com/Unity-Technologies/2d-techdemos). Test flashlight movement and occlusion against actual walls and sorting layers. Keep doors and clues legible during flicker.
- **Ghosts and clues:** Consult [Dissolve URP](https://github.com/daniel-ilett/dissolve-urp) and [2D Outlines URP](https://github.com/daniel-ilett/2d-outlines-urp). Adapt examples to the installed URP and Shader Graph versions. Check alpha, tint, sprite atlas edges and rendering order. Scope animated values per object to avoid changing unrelated sprites.
- **Doors, UI and fear motion:** Prefer the tween system already installed. Evaluate [LitMotion](https://github.com/annulusgames/LitMotion) or [PrimeTween](https://github.com/KyryloKuzyk/PrimeTween) if a new dependency is needed. Pick one. Cancel superseded motion and clean up on disable. Test rapid reversals, interaction interruption and scene re-entry.

Wire changes through the normal gameplay entry point. Verify compilation and test Play Mode when available. Report checks actually run.
