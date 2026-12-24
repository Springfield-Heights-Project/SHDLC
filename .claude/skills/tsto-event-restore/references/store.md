# Event store files

Old events may have no store file; newer ones usually still have EA's. Copy the most similar event as a template (`storemenu_temp_easter2014.xml` is a simple one, `storemenu_temp_xmas2014.xml` has two parts and limited variants).

## 1. `<event>_requirements.xml`

One named block per condition:

```xml
<Requirements>
  <StoreCategory_Unlocked>
    <Requirement type="quest" quest="MyPad" />
    <Requirement type="quest" quest="<quest that opens the store>" />
    <Requirement type="time" start="<EventStart>" end="<EventEnd>" />
  </StoreCategory_Unlocked>
</Requirements>
```

It is used as `<Requirement type="reqList" location="<Event>_Requirements:StoreCategory_Unlocked" />`. Add blocks for acts, groups of items with their own sale dates, and store panels. Alternatives go in `<Requirement type="conditional" logic="OR">`; `not="true"` negates. Use date names, never literal dates.

## 2. `storemenu_temp_<event>.xml`

Root `<StoreMenuIncludes>`, with these sections:

- **`<Categories>`**: the event category, listing its items in display order.

  ```xml
  <Category name="Easter2014_Category" title="UI_..." icon="ICO_..." emptyText="UI_StoreEmpty" sortList="false" newestFirst="false" eventCategory="true">
    <Requirements>
      <Requirement type="reqList" location="Easter2014_Requirements:StoreCategory_Unlocked" />
    </Requirements>
    <ObjectSet name="Easter2014_CrazyCatHouse" />
  </Category>
  ```

- **`<Objects>`**: the definitions. First the front-page panel, a `<ScriptObject>` whose script runs `<Action type="focusOnMenuItem" menuCategory="<Category name>" />`. Then one `<ObjectSet>` per item:

  ```xml
  <ObjectSet name="Easter2014_BlueEggBasket">
    <Requirements>...</Requirements>
    <Object type="building" id="22502" name="BlueEggBasket" limitedTime="true" limitedTimeEndDate="Easter2014_End" />
  </ObjectSet>
  ```

  `id` and `name` must match the item's masterlist entry; `type` is `building`, `character` or `consumable`. "Last chance" versions are a second set for the same id with other dates. Hide an owned skin with `<Requirement type="character" name="Ned" unlockedskin="PuritanFlanders" not="true" />`.

- **One section per normal store category** the items also belong to, holding only `<ObjectSet name="..." />` references: `Buildings`, `Businesses`, `Characters`, `Currency`, `Decorations`, `Houses`, `Miscellany`, `Nature`, `Premium`, `TownBuildings`, `Walls`.

## 3. `mainstoremenu.xml`

A block marked with a comment, next to the other events and before Settings:

```xml
<!-- Easter2014 -->
<Include path="StoreMenu_Temp_Easter2014.xml:StoreMenuIncludes:Categories">
  <Requirement type="reqList" location="Easter2014_Requirements:StoreCategory_Unlocked" />
</Include>
<Include path="StoreMenu_Temp_Easter2014.xml:StoreMenuIncludes:Objects" />
```

If EA's live release had stricter requirements, use those.

## 4. `storemenu_includes.xml`

The same two includes go under `<TempStores>`. Then add one include to every section the event file has, for example inside `<Buildings>`:

```xml
<Include path="StoreMenu_Temp_Easter2014.xml:StoreMenuIncludes:Buildings">
  <Requirement type="reqList" location="Easter2014_Requirements:StoreCategory_Unlocked" />
</Include>
```

Buildings the story needs **before** the category opens go in without a requirement, either as a direct `<ObjectSet name="..." />` or in their own `InitialBuildings` section. Otherwise the player can't continue the first quests.

To park an event, comment out its whole block: `<!-- EventName` ... `-->`.

## Characters sold for real money

EA sold some characters only in real-money donut packs (`firsttimemtx_purchaseitems.xml`, `promopurchaseitems.xml`). In our tests such a pack did not show in the in-game Currency store, although the event still announced the character. Search those files for the event's `Item type="character"` rewards, give each one an ObjectSet in the event store using the donut `Cost` in its definition, and point the announcement's `focusOnMenuItem` at it.
