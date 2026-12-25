# Modern event format

Good examples in SHDLC: easter2014, thoh2013, xmas2014, blackfriday2026.

## 1. Masterlists live in the event's own files

For each event package in a central masterlist (`questpackages.xml`, `buildingmasterlist.xml`, `charactermasterlist.xml`, `characterskinmasterlist.xml`, `consumablemasterlist.xml`, `jobmasterlist.xml`, `specialeventlist.xml`, `spendablemasterlist.xml`, `minigamelist.xml`), move its `<DataID>` lines into a `<MasterList>` at the top of the event file:

```xml
<Jobs>
  <MasterList>
    <DataID id="1234" name="SomeJob" startDate="Easter2014_Start" endDate="Easter2014_End" />
  </MasterList>
  ...
```

The central package body becomes one line:

```xml
<Include path="Easter2014_Jobs.xml:Jobs:MasterList" />
```

The path is `<File>.xml:<root tag of that file>:MasterList`. Minigames use `Masterlist` (lower-case l). Old quest files with the root `<QuestPackage>` keep it: `...:QuestPackage:MasterList`.

## 2. Dates replace flags

- `enabled="FLAG_<EVENT>"` is removed and `startDate="<EventStart>" endDate="<EventEnd>"` added. Keep a date that is already there and add only the missing one.
- Remove `status="deprecated"` from flagged entries.
- Keep `onDeprecated="delete"` where the entry has it. Flagged jobs normally don't have it and don't get it. `delete` removes the content from a player's town outside the dates, so adding it is a design decision: ask.
- Copy entries without a flag unchanged. Entries with no attributes are permanent.
- Entries of a later part or act use that part's dates.
- The flag definition stays in `dates.xml` with `value="false"`.
- Content from **other** events that used the same flag is converted in place with the same dates.

## 3. Date values live in the gameconfig

`<event>_gameconfig.xml`:

```xml
<Dates>
  <Attribute name="THOH2018_StartDate" value="2026-12-03 14:00" />
```

`<event>_dates.xml` points to it:

```xml
<Date name="THOH2018_StartDate" date="__THOH2018_GameConfig:Dates:THOH2018_StartDate__" />
```

Use zero-padded `YYYY-MM-DD HH:MM`. Everything else uses the date *name*, so moving the event means editing one section.
