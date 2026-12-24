# Engine notes

Behaviour seen in the game while restoring XMAS2014 and THOH2018. Treat it as a strong hint, and check in the game when it matters.

**Formulas**
- Inside a formula, a bare `__Pkg_GameConfig:Group:Key__` silently evaluates to 0. Wrap it: `toDouble(System::getConfigValue('__Pkg_GameConfig:Group:Key__'))`. In plain attributes the placeholder works as it is.
- A `seedFormula` result above 32 bits gives the same random pick every time.

**Jobs and characters**
- A job starts only for the exact skin of its first `<Character>` entry for that character. `skin="*"` shows a running job but can't start one: make one job per skin.
- `AutomaticJob` restarts at the moment of collection and ignores the job's requirements.
- Right after `createobject` the new character can't be found by scripts; wait about 2 seconds. Set its skin afterwards.
- Walking speed during a job comes from the character's `<WalkSpeed>`, not from `MovePick speed`.
- Radius (mass) collection runs `OnJobCompleteScript`, but restarting the job from that script fails there. A hidden repeatable quest with a `complete job` objective can restart it from its EndScript.
- Overriding a building's tax job to pay an event currency adds a rush button. `rushRulesPackageName="RushRulesDefaults:TaxJobNoRush"` removes it.

**Scripts**
- `waitUntilComplete="true"` does not wait for a `parallel="true"` script.
- `setVariable dateVariable="X"` stores the current time in seconds. Compare two such variables for a cooldown.

**Data selectors**
- If two included files define the same `<Selector name>`, the first one loaded wins. Look for duplicates before trusting a table.

**Minigames**
- States are Ready, Active, ScriptDone, ScriptUndone and Completed. "Playing" isn't one, although EA's scripts mention it.
