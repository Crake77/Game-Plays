# Aquilo landing haul (platform "Aquilo", loading at Vulcanus)

Why this list looks the way it does (Aquilo facts, from the wiki):
- Nothing can be mined. Aquilo only has crude oil, lithium brine, fluorine (pumpjacks) and ammoniacal ocean (offshore pumps). Every iron, copper, steel, stone and circuit must be shipped in.
- Most buildings need a **concrete floor** on ice (stone bricks do not work, landfill and foundation do not work). Ice platforms come from 50 ice + 400 ammonia, crafted on site.
- Almost everything freezes unless it sits next to a heat pipe or heat source above 30 C. Heating towers (40 MW heat, 250% efficiency) and nuclear reactors are the heat sources. Poles, chests, solar, accumulators, combinators and bots do not freeze. Underground belts and pipe-to-ground drain a lot of heat (150 kW each), regular pipes almost nothing (1 kW).
- Solar is 1%. Bots use 5x power. No enemies on the ground, so no turrets needed down there.
- Cryogenic plant (built on Aquilo only): 20 lithium plate, 20 processing unit, 40 refined concrete, 20 superconductor.
- Lithium: 50 ammonia + 50 lithium brine + 1 holmium plate -> 5 lithium (chemical plant). Holmium is the one ongoing import you cannot avoid.
- Cryogenic science: 6 fluoroketone (cold) + 3 ice + 1 lithium plate.

## Hub section "Aquilo Landing" (adds on top of Personal Resupply)

| Group | Item | Qty |
|---|---|---|
| Floor | Concrete | 3000 |
| | Refined concrete | 500 |
| Heat and power | Heating tower | 12 |
| | Heat pipe | 500 |
| | Heat exchanger | 10 |
| | Steam turbine | 16 |
| | Rocket fuel (bootstrap fuel) | 600 |
| | Accumulator | 20 |
| Extraction and processing | Pumpjack | 12 |
| | Offshore pump | 8 |
| | Chemical plant | 30 |
| | Oil refinery | 4 |
| | Electric furnace (lithium plate) | 10 |
| | Assembling machine 3 | 20 |
| Fluids | Pipe | 400 |
| | Pipe to ground | 50 |
| | Pump | 20 |
| | Storage tank | 20 |
| Logistics | Express belt | 400 |
| | Express underground | 40 |
| | Express splitter | 20 |
| | Bulk inserter | 100 |
| | Fast inserter | 100 |
| | Long-handed inserter | 50 |
| Power poles | Medium pole | 200 |
| | Big pole | 50 |
| | Substation | 50 |
| Bots and storage | Roboport | 20 |
| | Construction robot | 100 |
| | Logistic robot | 100 |
| | Storage / requester / passive provider chest | 20 each |
| Landing and export | Cargo landing pad | 1 |
| | Cargo bay | 4 |
| | Rocket silo | 1 |
| | Low density structure | 500 |
| | Processing unit (500 rocket parts + 120 for 6 cryo plants) | 620 |
| **Not made on Vulcanus** | Superconductor (6 cryo plants) | 120 |
| | Holmium plate (lithium, ~2,500 lithium) | 500 |
| Crafting stock | Steel plate | 400 |
| | Iron plate | 1000 |
| | Copper plate | 1000 |
| | Electronic circuit | 400 |
| | Advanced circuit | 200 |
| | Iron gear wheel | 400 |
| | Repair pack | 200 |

Roughly 180 cargo slots, the bulk of it concrete (30), rocket fuel (30) and plates (20). If the hub runs short on space, trim rocket fuel first (or swap it for the nuclear option below) and dump the explosives and ores already aboard.

## Must come from somewhere other than Vulcanus
- **Superconductor** and **holmium plate**: Fulgora. The platform's route is Vulcanus then Gleba, so either add a Fulgora stop or send them to Vulcanus on a hauler first.
- Optional: **1 nuclear reactor + 50 uranium fuel cells** from Nauvis. One reactor runs 40 MW for about 2.8 hours on 50 cells and doubles as a heat source. Much denser than rocket fuel.
- Everything else (concrete, refined concrete, LDS, processing units, rocket fuel, buildings) Vulcanus can make, if your Vulcanus base actually stocks it in the landing pad.

## Already aboard / don't bother
- 552 iron plates already in cargo, count them toward the 1000.
- 253 explosives, coal, ores, asteroid chunks: not useful on Aquilo, dump or keep.
- 1006 rockets and 1018 magazines: that's platform defense for the trip (big asteroids on the Aquilo leg), keep it and top up rockets if your turrets went through a lot last trip.

## Carry in your own inventory when you drop down
Cargo landing pad, 200 concrete, 2 heating towers, 50 heat pipe, 100 rocket fuel, 20 medium poles, 2 offshore pumps, 4 chemical plants, a roboport and 50 construction bots. Place concrete, pad, heating tower, then request the rest down.

## Order of operations on arrival
1. Concrete pad, cargo landing pad, heating tower with heat pipe running past the pad.
2. Heating tower -> heat exchangers -> steam turbines for power (offshore pump into ammoniacal separation gives water).
3. Offshore pumps -> chemical plants doing ammoniacal separation (ammonia + ice). Craft ice platforms to expand.
4. Pumpjacks on crude, refinery, solid fuel / rocket fuel from ammonia so the heating towers run on local fuel before the 600 rocket fuel runs out (about 1 hour of one tower).
5. Lithium brine + holmium -> lithium -> lithium plate, then the cryogenic plants, then fluoroketone and cryogenic science.
6. Rocket silo to ship cryo science out.

## Getting the list into the hub (no console, achievements untouched)

`aquilo-landing-blueprint.txt` is a blueprint of one requester chest whose request section belongs to a logistic group named **Aquilo Landing** holding every row of the table above. Logistic groups are shared by name across requester chests, landing pads and space platform hubs, so once the group exists it can be added to the hub.

1. In game, use **Import string** (shortcut bar, or the blueprint library), paste with Ctrl+V, Import.
2. Place the blueprint anywhere on Vulcanus (one requester chest). This creates the "Aquilo Landing" group.
3. Open the Aquilo platform hub, click **Add section**, and pick **Aquilo Landing** from the group list.
4. Deconstruct the requester chest afterwards so Vulcanus bots don't start filling it.

If the group doesn't show up in step 3, open the chest, name its section "Aquilo Landing" with the pencil, then repeat step 3.

Notes:
- Sections add together, so this is on top of Personal Resupply, Ship Repairs and so on.
- The Vulcanus stop leaves after 30 s of inactivity. Holmium and superconductor will never arrive at Vulcanus, so keep thrust paused until the rest is loaded, then pick those two up at Fulgora (or ship them to Vulcanus first).
- Once in Aquilo orbit, untick the section so the hub stops trying to top those amounts back up while you drop them.
- Fallback only: a `/c` console command can write the section directly, but it permanently disables achievements on the save.

To change quantities, edit `make_aquilo_blueprint.py` and run it with Python 3 to regenerate the string.
