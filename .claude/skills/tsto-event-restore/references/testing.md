# Testing in the game

The game sees changes only after `tstodlc` and a restart. Ask before driving someone's device, and never spend their donuts or place things in their town without permission. If you use a temporary change to test something, take it out and compile again **before** anyone plays, and say that you did.

## With adb

- `adb devices`; find the package with `adb shell pm list packages | grep -i simpsons`.
- Restart: `adb shell am force-stop <package>`, then `adb shell monkey -p <package> -c android.intent.category.LAUNCHER 1`. Tap the title screen once the download finishes.
- Screenshot: `adb exec-out screencap -p > shot.png`. Crashes: `adb logcat -d -b crash`.
- HUD buttons, the quest list and "Do it"/"Start" buttons need a short press (`input swipe x y x y 100`). Dialogs, "Collect", "OK", store prices and the placement tick take `input tap`.
- The in-game magnifying glass finds buildings and characters.

## What to check

- The main quest line starts and continues. Some quests start only by tapping a character with a blue "!".
- Buildings the story needs are in the store before the category opens, and are free if they should be.
- The store panel, the category and every announcement lead to something that is really on sale, at the expected price.
- Prize tracks, minigames, crafting, friend visits and event currencies work.
- Timers show the event's real end and the next act.
- Progress survives a restart, and there are no crashes.

Moving an event out of its dates can delete its `onDeprecated="delete"` content from the town, so suggest a save backup before changing dates.
