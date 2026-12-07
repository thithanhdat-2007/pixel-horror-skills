---
name: horror-game-audio
description: Source, prepare, and integrate game audio for footsteps, doors, ambience, ghosts, journals, and menus in horror games.
---

# Horror game audio

Check the project's event routing, mixer groups, clip imports and provenance records. Reuse existing audio systems.

- Use the [CC0 sound directory](https://gist.github.com/PtrMan/b3ff012785ad9e93f7db1a0f031fc2b2) as a search index. Confirm the license and creator at each original clip page. Consult [Unity UI Audio Collection](https://github.com/DevsDaddy/Unity-UI-Audio-Collection) for UI candidates and verify terms covering the selected files.
- Save the source URL, author, license and required notices with each imported asset. Continue searching when provenance cannot be verified.
- Trigger footsteps on contact or the appropriate movement event, with surface mapping where supported. Use door events for creaks and UI events for journal cues. Check ambient loop seams, cue audibility, clipping and transitions through the mixer.
- Import the clips needed for the task. Verify file playback and test event wiring in Play Mode when available. State what was verified.
