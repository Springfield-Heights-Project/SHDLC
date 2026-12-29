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

## 4. Later copies of the event's quests

After an event, EA often cloned its quests into later packages for players who got the items afterwards: `SpecialHelper01_XMAS2015` in `xmas2015_quests.xml`, `ThePrincessNerd02_Perm` in `xmas2016_quests.xml`. Look for quests named `<event quest>_*` outside the event's files. In a restored event they cause two bugs:

- **The quest starts twice**, when both versions start by tapping the same character. The copy's `quest started ... not="true"` check doesn't prevent it, because neither has started until the tap. Give the copy's first quest `<Requirement type="time" start="<EventStart>" end="<EventEnd>" not="true" />`, and its later parts `<Requirement type="quest started" quest="<original's first quest>" not="true" />`.
- **Jobs never unlock**, because EA moved their `active quest` requirement to the copy. For every `complete job` objective, check that the job accepts the event's quest; if not, list both quests in a `<Requirement type="conditional" logic="OR">`. Requirements with `not="true"` only hide the job during other quests and are fine.
