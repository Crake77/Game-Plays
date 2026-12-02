import json, zlib, base64, sys
items = [
 # floor
 ("concrete",3000),("refined-concrete",500),
 # heat & power
 ("heating-tower",12),("heat-pipe",500),("heat-exchanger",10),("steam-turbine",16),("rocket-fuel",600),("accumulator",20),
 # extraction & processing
 ("pumpjack",12),("offshore-pump",8),("chemical-plant",30),("oil-refinery",4),("electric-furnace",10),("assembling-machine-3",20),
 # fluids
 ("pipe",400),("pipe-to-ground",50),("pump",20),("storage-tank",20),
 # logistics
 ("express-transport-belt",400),("express-underground-belt",40),("express-splitter",20),
 ("bulk-inserter",100),("fast-inserter",100),("long-handed-inserter",50),
 # power distribution
 ("medium-electric-pole",200),("big-electric-pole",50),("substation",50),
 # bots & storage
 ("roboport",20),("construction-robot",100),("logistic-robot",100),
 ("storage-chest",20),("requester-chest",20),("passive-provider-chest",20),
 # landing & export
 ("cargo-landing-pad",1),("cargo-bay",4),("rocket-silo",1),("low-density-structure",500),("processing-unit",620),
 # off-Vulcanus inputs
 ("superconductor",120),("holmium-plate",500),
 # crafting stock
 ("steel-plate",400),("iron-plate",1000),("copper-plate",1000),("electronic-circuit",400),("advanced-circuit",200),("iron-gear-wheel",400),("repair-pack",200),
]
filters=[{"index":i+1,"name":n,"quality":"normal","comparator":"=","count":c} for i,(n,c) in enumerate(items)]
bp={"blueprint":{"icons":[{"signal":{"name":"requester-chest"},"index":1}],
 "entities":[{"entity_number":1,"name":"requester-chest","position":{"x":0.5,"y":0.5},
   "request_filters":{"sections":[{"index":1,"group":"Aquilo Landing","filters":filters}]}}],
 "item":"blueprint","label":"Aquilo Landing (request group)","version":562949954076672}}
s="0"+base64.b64encode(zlib.compress(json.dumps(bp,separators=(',',':')).encode(),9)).decode()
open("aquilo-landing-blueprint.txt","w").write(s+"\n")
# roundtrip check
d=json.loads(zlib.decompress(base64.b64decode(s[1:])))
print(len(items), len(s), d["blueprint"]["entities"][0]["request_filters"]["sections"][0]["group"])
