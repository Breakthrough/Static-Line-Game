# Static Line changelog

## [0.2.4](https://github.com/Breakthrough/Static-Line-Game/releases/tag/v0.2.4) - 2026-12-26

### General

- Added linked volume sliders and music controls. Finish the game to switch menu backgrounds.
- Save prompts show seconds when two saves share a title and minute.
- Fixed a crash when switching to or from Low graphics during play.

### Chapters 1 and 2

- Updated control lighting, monitor feeds and character reactions.

### Chapters 3 and 4

- Rebalanced dialogue, engine noise and explosions.

### Chapters 5 to 7

- Improved squad movement, weapon sounds and dialogue clarity.

### Chapter 8

- Reworked lighting, moving props and machinery sounds.
- Restored hit sounds and fixed damage settings after loading a save.

### Known issues

- Some sounds continue while paused. Heavy gunfire can briefly distort.
- A few surfaces flicker in Chapter 7. If Ultra stutters, try High.

## [0.2.3](https://github.com/Breakthrough/Static-Line-Game/releases/tag/v0.2.3) - 2026-12-23

### General

- Added graphics presets from Low to Ultra, with a row for each setting. The [support page](https://breakthrough.github.io/Static-Line-Game/support/) explains them.
- Added options for clean screens, a fainter crosshair, unlocking all chapters and resetting your progress.
- Added new wall, floor, wood and metal textures in every chapter and rebalanced the sound of weapons, explosions and vehicles.
- Fixed graphics settings and a finished game that were lost after a restart.
- Fixed controller targeting when several objects are close together.

### Chapters 1 and 2

- Rebuilt the tram line with new tunnels, signals, lamps, signs and walkways, and added quiet music to the ride.
- Improved lighting, shadows, smoke and steam, and added new guard dialogue.
- Fixed stuttering, flickering lights, light leaking through walls and seating positions.

### Chapters 3 and 4

- Repainted the airfield roads and runway as they were in June 1944.
- Fixed controls while in formation and restored missing anti-aircraft guns.

### Chapters 5 to 7

- Improved frame rates in Chapter 7.
- Added minefields behind low wire and warning boards.
- Made routes easier to follow. The squad points the way when you make no progress.
- Improved landscapes, vehicles and mortar sounds, and added new voice lines.
- Fixed objectives that could stall, a quicksave that always failed and missing grass.

### Chapter 8

- Reworked the scenery, lighting, sounds and music.
- Fixed players getting stuck crouched.

### Known issues

- Choosing the **Low** preset or changing **Texture and model detail** during a chapter can crash the game. Change them from the main menu.
- Saved games from 0.2.2 may not work. Start the chapter again from **New Game**.

## [0.2.2](https://github.com/Breakthrough/Static-Line-Game/releases/tag/v0.2.2) - 2026-12-21

First public Windows alpha. [Installation guide](https://breakthrough.github.io/Static-Line-Game/download/)

### Gameplay

- Smoothed out mortar aiming and revised the vehicle encounters on the road to the bridge.
- Added cover and new approaches to the Spire. Enemies react differently as you move through the area.
- Updated character movement and the closing credits.

### Audio and graphics

- Split **Music** and **Radio & Film** into separate volume controls. Both start at 50% on a fresh install.
- Fixed incorrect exposure when starting the game with 2x supersampling and MSAA enabled together.

### Installation

- The Windows installer and three game DLLs are digitally signed by Brandon Castellano.
- The installer recognizes older Steam installations of the `upcoming` SDK build even when Steam leaves the installed branch blank.
- The installer keeps saves and settings during updates. If you played an earlier build, restart your chapter from **New Game** to avoid loading an old save on a changed map.
