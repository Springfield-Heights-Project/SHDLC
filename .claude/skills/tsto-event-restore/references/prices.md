# Prices

Follow the price the item already has, or EA's price during the event. Where the event needs something else, **override it for the event** and leave the item's own definition alone. This matters mostly for items that were free during the event, but works for any item. A definition edited to `money="0"` stays free after the event and in every other store that sells the item.

THOH2013 is the model. Values go in `<event>_gameconfig.xml`:

```xml
<PremiumCosts cache="true">
  <Attribute name="THOH2013_HouseOfEvil" value="45" />
```

They are applied in `<event>_specialevents.xml`, inside a `<SpecialEvent>` that runs for the whole event:

```xml
<Buildings override="true">
  <Building name="HouseOfEvil">
    <Cost donuts="__THOH2013_GameConfig:PremiumCosts:THOH2013_HouseOfEvil__" />
  </Building>
</Buildings>
<Characters override="true">
  <Character name="Booberella">
    <Cost donuts="__THOH2013_GameConfig:PremiumCosts:THOH2013_Booberella__" />
  </Character>
</Characters>
```

- An override can change the currency: `money=` replaces a donut price. `money` with the value 0 shows as "Free" (tested).
- It can also change other fields, such as `<BuildTime time="24h" />`.
- If the item already has an override block in the event, add the `<Cost>` there instead of making a second block.
- Craft items are often already overridden with the event's crafting currency. Check before adding anything.

## Rebates

`<StoreRebates>` in the gameconfig gives donuts back on purchase. Never make a rebate item free or cheaper than its rebate, or players gain donuts by buying it.
