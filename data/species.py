# -*- coding: utf-8 -*-
"""
Seed dataset for the Spore Drop Index.

Each entry is a dict with a consistent schema. The backend derives filter
facets (cap colors, edibility, habitat, etc.) dynamically from this list, so
adding a species is just appending a dict here -- no code changes needed.

EDIBILITY vocabulary (conservative, educational):
    deadly   - can be fatal; do NOT eat
    poisonous- causes illness/hallucination; do NOT eat  
    inedible - too tough/tasteless or unknown risk; not worth eating
    unknown  - edibility not well established; treat as not-for-eating
    edible   - generally considered safe when correctly identified & prepared
    choice   - excellent, sought-after edible

IMPORTANT: This is an educational reference only. Never eat a wild mushroom
based on an app. Many deadly species closely resemble edible ones.
"""

SPECIES = [
{
    "id": "amanita-muscaria",
    "name": "Fly Agaric",
    "scientific_name": "Amanita muscaria",
    "aliases": [
        "fly amanita",
        "toadstool",
        "red cap"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "red",
            "orange"
        ],
        "diameter_cm": [
            8,
            20
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": True,
        "volva": True
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn",
        "winter"
    ],
    "distribution": "Northern Hemisphere, widespread",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "Iconic red cap flecked with white warts (universal veil remnants). Contains ibotenic acid and muscimol; psychoactive and toxic, historically used ritually. Not deadly in typical doses but causes severe poisoning.",
    "lookalikes": [
        {
            "name": "Amanita caesarea (Caesar's mushroom)",
            "distinguish": "Edible Amanita with an orange cap and orange stem; lacks the white-flecked red look."
        },
        {
            "name": "Amanita flavoconia",
            "distinguish": "Smaller yellow-orange cousin with yellow warts."
        }
    ],
    "fun_fact": "The model for most 'mushroom' illustrations and Super Mario's power-ups.",
    "host_trees": [
        "pine",
        "birch",
        "fir",
        "spruce"
    ]
},
{
    "id": "amanita-phalloides",
    "name": "Death Cap",
    "scientific_name": "Amanita phalloides",
    "aliases": [
        "death cup"
    ],
    "edibility": "deadly",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "green",
            "olive",
            "tan",
            "brown"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "white"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "pale"
        ],
        "ring": True,
        "volva": True
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere; introduced with oak/chestnut worldwide",
    "regions": [
        "asia",
        "europe",
        "global",
        "north-america"
    ],
    "description": "Responsible for the majority of fatal mushroom poisonings worldwide. Contains amatoxins that cause irreversible liver and kidney failure, often with a deceptive symptom-free delay. Caps are greenish to tan and easily mistaken for edible mushrooms.",
    "lookalikes": [
        {
            "name": "Agaricus species (field/button mushrooms)",
            "distinguish": "Have pink-then-brown gills and a brown spore print; NEVER a white volva cup."
        },
        {
            "name": "Amanita caesarea / edible Amanitas",
            "distinguish": "Some edible Amanitas look similar -- white gills + volva is the danger signal for this group."
        },
        {
            "name": "Macrolepiota procera (parasol)",
            "distinguish": "Has a shaggy brown-scaled cap and a movable ring; no volva."
        }
    ],
    "fun_fact": "A single cap can contain enough amatoxin to kill an adult.",
    "host_trees": [
        "oak",
        "pine",
        "beech",
        "chestnut"
    ]
},
{
    "id": "amanita-bisporigera",
    "name": "Destroying Angel",
    "scientific_name": "Amanita bisporigera",
    "aliases": [
        "death angel"
    ],
    "edibility": "deadly",
    "cap": {
        "shape": [
            "convex",
            "bell"
        ],
        "colors": [
            "white"
        ],
        "diameter_cm": [
            5,
            12
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "white"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": True,
        "volva": True
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Eastern North America",
    "regions": [
        "north-america"
    ],
    "description": "A pure white, beautiful mushroom that is among the deadliest on Earth. Same amatoxin family as the death cap. The white volva at the stem base and white gills are key identifiers -- but so do several edible whites, which is precisely why it kills.",
    "lookalikes": [
        {
            "name": "Agaricus campestris (field mushroom)",
            "distinguish": "Pink-then-brown gills, no volva, brown spores."
        },
        {
            "name": "Young Armillaria / Clitocybe",
            "distinguish": "Lack a volva cup and have attached (not free) gills."
        }
    ],
    "fun_fact": "Its name refers to its angelic appearance, not its intent.",
    "host_trees": [
        "oak",
        "beech",
        "hickory"
    ]
},
{
    "id": "amanita-caesarea",
    "name": "Caesar's Mushroom",
    "scientific_name": "Amanita caesarea",
    "aliases": [
        "Caesar's agaric",
        "orange amanita"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "orange",
            "red"
        ],
        "diameter_cm": [
            5,
            18
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "yellow",
            "gold"
        ]
    },
    "stem": {
        "colors": [
            "yellow",
            "orange"
        ],
        "ring": True,
        "volva": True
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Southern Europe, North Africa, parts of North America",
    "regions": [
        "africa",
        "europe",
        "north-america"
    ],
    "description": "A prized Mediterranean delicacy with a vivid orange cap and golden stem, eaten since Roman times (reserved for emperors). Safe only because its features are distinctive -- a good lesson in learning ONE mushroom well.",
    "lookalikes": [
        {
            "name": "Amanita muscaria (fly agaric)",
            "distinguish": "Fly agaric has white warts on red and white gills/stem, not golden."
        },
        {
            "name": "Amanita phalloides",
            "distinguish": "Death cap is greenish-tan with white gills -- never golden."
        }
    ],
    "fun_fact": "Roman emperors reserved this mushroom for themselves — hence 'Caesar's mushroom.' Deadly Amanita muscaria grows right beside it, so the ego boost isn't worth a mispick.",
    "host_trees": [
        "oak",
        "pine",
        "chestnut"
    ]
},
{
    "id": "agaricus-bisporus",
    "name": "Button / Portobello",
    "scientific_name": "Agaricus bisporus",
    "aliases": [
        "cultivated mushroom",
        "champignon"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "white",
            "brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            15
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "pink",
            "brown"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "brown",
    "habitat": "cultivated",
    "substrate": "compost",
    "ecology": "saprotrophic",
    "season": [
        "year-round"
    ],
    "distribution": "Grown globally in cultivation",
    "regions": [
        "global"
    ],
    "description": "The supermarket mushroom in its white (button) and brown (cremini/portobello) forms. Young gills are pink, maturing to chocolate brown -- a reliable field mark for the whole Agaricus genus.",
    "lookalikes": [
        {
            "name": "Agaricus xanthodermus (yellow stainer)",
            "distinguish": "Bruises bright yellow and smells of phenol/ink; avoid."
        },
        {
            "name": "Amanita species",
            "distinguish": "Amanitas have white gills and a volva; Agaricus never does."
        }
    ],
    "fun_fact": "The most-eaten mushroom on Earth: the same species is sold as white button, cremini, and portobello at three different ages. Same fungus, three price points."
},
{
    "id": "agaricus-campestris",
    "name": "Field Mushroom",
    "scientific_name": "Agaricus campestris",
    "aliases": [
        "meadow mushroom"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "white",
            "cream",
            "tan"
        ],
        "diameter_cm": [
            4,
            10
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "pink",
            "brown"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "brown",
    "habitat": "grassland",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Worldwide in pastures and lawns",
    "regions": [
        "global"
    ],
    "description": "The classic wild relative of the button mushroom, found in rings in pastures. Pink-to-brown gills and a brown spore print. A good beginner edible -- but only after ruling out the yellow stainer and any white-gilled lookalikes.",
    "lookalikes": [
        {
            "name": "Agaricus xanthodermus",
            "distinguish": "Yellow staining + chemical smell."
        },
        {
            "name": "Amanita species",
            "distinguish": "White gills + volva = danger."
        }
    ],
    "fun_fact": "The wild original that supermarket buttons were bred from. A fresh cap smells of anise or almonds — a handy tell that separates it from the toxic yellow-stainer."
},
{
    "id": "agaricus-xanthodermus",
    "name": "Yellow Stainer",
    "scientific_name": "Agaricus xanthodermus",
    "aliases": [
        "yellowing mushroom"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "white",
            "cream"
        ],
        "diameter_cm": [
            5,
            12
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "pink",
            "brown"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "brown",
    "habitat": "grassland",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Widespread in lawns and gardens",
    "regions": [
        "global"
    ],
    "description": "Looks like an edible field mushroom but bruises bright yellow and emits a sharp phenol/ink smell. Causes gastrointestinal upset. The yellow staining at the base is the giveaway -- always check before eating any Agaricus.",
    "lookalikes": [
        {
            "name": "Agaricus campestris / bisporus",
            "distinguish": "These do NOT stain yellow and lack the chemical odor."
        }
    ],
    "fun_fact": "Bruise it and it turns bright yellow and reeks of phenol (ink/iodine). That chemical smell is the mushroom basically warning you not to eat it."
},
{
    "id": "boletus-edulis",
    "name": "King Bolete",
    "scientific_name": "Boletus edulis",
    "aliases": [
        "porcini",
        "cep",
        "penny bun"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan",
            "chestnut"
        ],
        "diameter_cm": [
            7,
            25
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "n/a",
        "colors": [
            "white",
            "olive",
            "yellow"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "tan"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "olive-brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere; widespread",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "The king of edibles: a bun-shaped brown cap over a spongy pore layer (no gills) and a fat, finely netted stem. Boletes are some of the safest edible groups because the deadly Amanita types have gills, not pores.",
    "lookalikes": [
        {
            "name": "Boletus satanas (devil's bolete)",
            "distinguish": "Has a red-tinged stem and stains blue; poisonous."
        },
        {
            "name": "Tylopilus felleus (bitter bolete)",
            "distinguish": "Intensely bitter; pinkish pore mouths."
        }
    ],
    "fun_fact": "Dried porcini are more aromatic than fresh -- umami bombs.",
    "host_trees": [
        "oak",
        "pine",
        "birch",
        "beech",
        "fir",
        "spruce"
    ]
},
{
    "id": "boletus-satanas",
    "name": "Devil's Bolete",
    "scientific_name": "Boletus satanas",
    "aliases": [
        "Satan's mushroom"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex"
        ],
        "colors": [
            "white",
            "gray",
            "olive"
        ],
        "diameter_cm": [
            8,
            25
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "n/a",
        "colors": [
            "red",
            "orange"
        ]
    },
    "stem": {
        "colors": [
            "red",
            "yellow"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "olive-brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Europe, rarer in North America",
    "regions": [
        "europe",
        "north-america"
    ],
    "description": "A pale capped bolete with a bulbous red/yellow stem and red pores. Causes severe GI poisoning. The red pores and bulbous red stem separate it from the choice king bolete.",
    "lookalikes": [
        {
            "name": "Boletus edulis",
            "distinguish": "King bolete has whitish pores and a pale, netted stem -- no red."
        }
    ],
    "fun_fact": "Named for the devil for a reason — a bloated red-stemmed bolete that causes violent gut turmoil. Looks meaty and tempting; tastes like regret.",
    "host_trees": [
        "oak",
        "beech"
    ]
},
{
    "id": "cantharellus-cibarius",
    "name": "Golden Chanterelle",
    "scientific_name": "Cantharellus cibarius",
    "aliases": [
        "chanterelle",
        "egg mushroom"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "funnel",
            "depressed"
        ],
        "colors": [
            "yellow",
            "orange"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "False-gills",
        "colors": [
            "yellow",
            "orange"
        ]
    },
    "stem": {
        "colors": [
            "yellow",
            "orange"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "yellow",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "Egg-yellow, fruity-smelling, with blunt False-gills (ridges, not sharp blades) running down the stem. A top edible. Its apricot aroma is a good ID clue.",
    "lookalikes": [
        {
            "name": "Omphalotus olearius (jack-o'-lantern)",
            "distinguish": "Has TRUE sharp gills and glows in the dark; poisonous."
        },
        {
            "name": "Hygrophoropsis aurantiaca (False chanterelle)",
            "distinguish": "Has True forked gills; less choice."
        }
    ],
    "fun_fact": "Its 'gills' are actually blunt folds that run down the stem — that's the key mark separating real chanterelles from the poisonous jack-o'-lantern impostor.",
    "host_trees": [
        "oak",
        "pine",
        "birch",
        "beech",
        "spruce"
    ]
},
{
    "id": "omphalotus-olearius",
    "name": "Jack-o'-Lantern",
    "scientific_name": "Omphalotus olearius",
    "aliases": [
        "jack o lantern mushroom"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "funnel",
            "convex"
        ],
        "colors": [
            "orange"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "crowded",
        "colors": [
            "orange"
        ]
    },
    "stem": {
        "colors": [
            "orange"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "cream",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "autumn"
    ],
    "distribution": "Eastern North America, Europe",
    "regions": [
        "europe",
        "north-america"
    ],
    "description": "Brilliant orange with True, sharp, decurrent gills. Causes severe vomiting/diarrhea. Famous for bioluminescence -- its gills glow faintly green at night. Grows in clusters on wood, unlike chanterelles.",
    "lookalikes": [
        {
            "name": "Cantharellus (chanterelle)",
            "distinguish": "Chanterelles have blunt False-gills, grow on ground, don't glow, don't cluster on wood."
        }
    ],
    "fun_fact": "In the dark, a cluster can be bright enough to read by.",
    "bioluminescent": True
},
{
    "id": "morchella-esculenta",
    "name": "Common Morel",
    "scientific_name": "Morchella esculenta",
    "aliases": [
        "morel",
        "sponge mushroom"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            " conical",
            "pitted"
        ],
        "colors": [
            "tan",
            "brown",
            "gray"
        ],
        "diameter_cm": [
            3,
            8
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "cream",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "spring"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "Honeycomb-capped, hollow spring delicacy. MUST be cooked -- raw morels are toxic. Prized by chefs. Found in disturbed ground, old orchards, and burns.",
    "lookalikes": [
        {
            "name": "Gyromitra esculenta (False morel)",
            "distinguish": "Lobed/brain-like, NOT honeycombed; solid/ stuffed cap; deadly when raw."
        },
        {
            "name": "Verpa species",
            "distinguish": "Thimble-on-a-stick; cap not fully attached at sides."
        }
    ],
    "fun_fact": "One of the few wild mushrooms worth real money: morels can't be reliably cultivated, so foragers still cash in on the spring bounty."
},
{
    "id": "gyromitra-esculenta",
    "name": "False Morel",
    "scientific_name": "Gyromitra esculenta",
    "aliases": [
        "brain mushroom",
        "turban fungus"
    ],
    "edibility": "deadly",
    "cap": {
        "shape": [
            "lobed",
            "brain-like"
        ],
        "colors": [
            "brown",
            "red-brown"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "spring"
    ],
    "distribution": "Northern Hemisphere, conifer regions",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "Resembles a morel but the cap is a lobed, brain-like mass that is NOT a regular honeycomb and is attached only at the top. Contains gyromitrin, a carcinogenic toxin converted to monomethylhydrazine. Deadly if eaten raw/improperly prepared; some regions ban its sale.",
    "lookalikes": [
        {
            "name": "Morchella (True morel)",
            "distinguish": "True morels have a pitted honeycomb cap attached to the stem along its full length; False morels are irregularly lobed and hang free."
        }
    ],
    "fun_fact": "Contains gyromitrin, which your body turns into a rocket-fuel precursor (monomethylhydrazine). Some parboil it 'safe,' but the margin is thin and the risk is real."
},
{
    "id": "lactarius-deliciosus",
    "name": "Saffron Milkcap",
    "scientific_name": "Lactarius deliciosus",
    "aliases": [
        "delicious milkcap",
        "red pine mushroom"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "funnel",
            "depressed"
        ],
        "colors": [
            "orange",
            "red-orange"
        ],
        "diameter_cm": [
            4,
            12
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "crowded",
        "colors": [
            "orange"
        ]
    },
    "stem": {
        "colors": [
            "orange"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "cream",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere pine forests",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "When cut or bruised it weeps carrot-orange latex (milk). Cap has concentric zones. Mild and good when cooked, with a piney note. A mycorrhizal partner of pines.",
    "lookalikes": [
        {
            "name": "Lactarius deterrimus",
            "distinguish": "Very similar; stains greenish; also edible."
        },
        {
            "name": "Lactarius torminosus (woolly milkcap)",
            "distinguish": "Shaggy/inrolled cap edge, acrid; poisonous."
        }
    ],
    "fun_fact": "Bleeds carrot-orange latex that stains your fingers — and the mushroom — blue-green with age. The color shift is part of the ID, not a defect.",
    "host_trees": [
        "pine"
    ]
},
{
    "id": "pleurotus-ostreatus",
    "name": "Oyster Mushroom",
    "scientific_name": "Pleurotus ostreatus",
    "aliases": [
        "oyster fungus",
        "tree oyster"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "shell",
            "fan"
        ],
        "colors": [
            "gray",
            "white",
            "tan",
            "blue"
        ],
        "diameter_cm": [
            5,
            20
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "lilac-gray",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "autumn",
        "winter",
        "spring"
    ],
    "distribution": "Worldwide",
    "regions": [
        "global"
    ],
    "description": "Shelf-like, fan-shaped caps in overlapping clusters on dead hardwood. Oyster-shaped, with decurrent gills and a lilac-gray spore print. Easy to cultivate and a reliable edible.",
    "lookalikes": [
        {
            "name": "Pleurocybella porrigens (angel wings)",
            "distinguish": "Thinner, pure white; avoid for those with kidney issues."
        },
        {
            "name": "Omphalotus (jack-o'-lantern)",
            "distinguish": "Grows on wood too but is orange and poisonous."
        }
    ],
    "fun_fact": "Grows in shelf-like clusters and literally digests nematodes for nitrogen when food is scarce. A carnivorous mushroom that's also dinner."
},
{
    "id": "lentinula-edodes",
    "name": "Shiitake",
    "scientific_name": "Lentinula edodes",
    "aliases": [
        "black forest mushroom",
        "oak mushroom"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            5,
            12
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "brown"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "spring",
        "summer",
        "autumn"
    ],
    "distribution": "East Asia; cultivated worldwide",
    "regions": [
        "asia",
        "global"
    ],
    "description": "Cultivated on oak logs; dark brown cap with white cracks when mature, tough stem best removed. Rich, savory umami flavor. One of the most eaten mushrooms globally.",
    "lookalikes": [
        {
            "name": "Various brown saprotrophic species",
            "distinguish": "Cultivated origin and cracked cap are distinctive; confirm spore print is white."
        }
    ],
    "fun_fact": "The second most-cultivated mushroom on the planet. Its signature smoky flavor comes from a compound it makes in response to UV light and damage."
},
{
    "id": "coprinus-comatus",
    "name": "Shaggy Mane",
    "scientific_name": "Coprinus comatus",
    "aliases": [
        "lawyer's wig",
        "shaggy ink cap"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "bell",
            "cylindrical"
        ],
        "colors": [
            "white"
        ],
        "diameter_cm": [
            3,
            7
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "white",
            "black"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "black",
    "habitat": "grassland",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "spring",
        "autumn"
    ],
    "distribution": "Worldwide, lawns and disturbed ground",
    "regions": [
        "global"
    ],
    "description": "Tall white cylindrical cap covered in shaggy scales that auto-digests (deliquesces) into black ink from the bottom up. Edible when young and fresh; do NOT combine with alcohol (coprine causes a disulfiram-like reaction).",
    "lookalikes": [
        {
            "name": "Coprinopsis atramentaria (common ink cap)",
            "distinguish": "Gray, smooth, no shaggy scales; also alcohol-reactive."
        },
        {
            "name": "Young Amanita",
            "distinguish": "Amanitas have a volva and do not deliquesce."
        }
    ],
    "fun_fact": "Self-digests into black ink from the bottom up — you've got hours to cook it after picking. Old English used the juice as actual writing ink."
},
{
    "id": "macrolepiota-procera",
    "name": "Parasol Mushroom",
    "scientific_name": "Macrolepiota procera",
    "aliases": [
        "parasol",
        "shaggy parasol"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "umbonate"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            10,
            30
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "white"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "brown"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "grassland",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Worldwide, grassy open areas",
    "regions": [
        "global"
    ],
    "description": "Large, with a shaggy brown-scaled cap, a movable snake-skin-patterned ring, and a stem that swells like a bulb at the base. Excellent edible -- but must be distinguished from the green-spored parasol.",
    "lookalikes": [
        {
            "name": "Chlorophyllum molybdites (green-spored parasol)",
            "distinguish": "POISONOUS; green spore print and green-tinged gills when mature."
        },
        {
            "name": "Amanita species",
            "distinguish": "Amanitas have a volva cup; parasols do not."
        }
    ],
    "fun_fact": "The stem scales form a snake-skin pattern and the whole cap slides up and down the stem like a telescope. A giant, edible, unmistakable meadow mushroom."
},
{
    "id": "chlorophyllum-molybdites",
    "name": "Green-Spored Parasol",
    "scientific_name": "Chlorophyllum molybdites",
    "aliases": [
        "False parasol",
        "green gill"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "umbonate"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            8,
            30
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "white",
            "green"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "brown"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "green",
    "habitat": "grassland",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "North America, warm regions worldwide",
    "regions": [
        "global",
        "north-america"
    ],
    "description": "The most common cause of mushroom poisoning in North America. Looks like an edible parasol but the gills turn greenish with age and the spore print is distinctly green. Causes violent GI illness.",
    "lookalikes": [
        {
            "name": "Macrolepiota procera (parasol)",
            "distinguish": "True parasol has a WHITE spore print; always print green-spored parasol before eating."
        }
    ],
    "fun_fact": "The most commonly eaten poisonous mushroom in North America — it looks like a harmless parasol until you check the green spore print. The green drop is the warning."
},
{
    "id": "armillaria-mellea",
    "name": "Honey Fungus",
    "scientific_name": "Armillaria mellea",
    "aliases": [
        "honey mushroom"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "honey",
            "yellow-brown",
            "brown"
        ],
        "diameter_cm": [
            3,
            15
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "brown",
            "yellow"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "parasitic",
    "season": [
        "autumn"
    ],
    "distribution": "Worldwide",
    "regions": [
        "global"
    ],
    "description": "Honey-colored caps in clusters at the base of trees, with a ring and black rhizomorphs ('shoelaces') under the bark. Edible when young and thoroughly cooked; some people are sensitive. A notorious plant pathogen.",
    "lookalikes": [
        {
            "name": "Galerina marginata (deadly galerina)",
            "distinguish": "Grows on wood too but is smaller, brown-spored, and DEADLY. Always check spore print."
        }
    ],
    "fun_fact": "Forms one of the largest living organisms on Earth: a single clone in Oregon covers over 9 square kilometers. Also a tree-killing parasite you can eat if you cook it."
},
{
    "id": "galerina-marginata",
    "name": "Deadly Galerina",
    "scientific_name": "Galerina marginata",
    "aliases": [
        "funeral bell"
    ],
    "edibility": "deadly",
    "cap": {
        "shape": [
            "convex",
            "bell"
        ],
        "colors": [
            "brown",
            "tan",
            "rusty"
        ],
        "diameter_cm": [
            2,
            5
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "rusty",
            "brown"
        ]
    },
    "stem": {
        "colors": [
            "brown"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "rusty-brown",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "Small brown mushroom on wood containing amatoxins -- same family as the death cap. Looks alarmingly like an edible honey fungus or a magic mushroom. The rusty-brown spore print and wood habitat are clues.",
    "lookalikes": [
        {
            "name": "Armillaria mellea",
            "distinguish": "Honey fungus is larger, yellow-brown, ringed, white-spored."
        },
        {
            "name": "Psilocybe species",
            "distinguish": "Magic mushrooms grow on wood/dung; galerina is deadly -- never guess."
        }
    ],
    "fun_fact": "Small brown mushroom, outsized danger — the same amatoxins as the death cap. A single cap can kill, which is why 'LBM' is mycologist shorthand for 'don't.'"
},
{
    "id": "hericium-erinaceus",
    "name": "Lion's Mane",
    "scientific_name": "Hericium erinaceus",
    "aliases": [
        "bearded tooth",
        "pom pom mushroom",
        "yamabushitake"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "spherical",
            "tooth"
        ],
        "colors": [
            "white",
            "cream"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "late summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere hardwoods",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "A white, cascading mass of icicle-like teeth rather than gills or pores. No poisonous lookalikes resemble it. Tastes like seafood (lobster/crab) when cooked. Studied for potential nerve-regenerative effects.",
    "lookalikes": [
        {
            "name": "Hericium coralloides / americanum",
            "distinguish": "Branched, coral-like forms; also edible."
        }
    ],
    "fun_fact": "Looks like a pom-pom of white icicles and is studied for nerve-growth compounds. The only mushroom that doubles as a seafood substitute and a nootropic."
},
{
    "id": "sparassis-crispa",
    "name": "Cauliflower Fungus",
    "scientific_name": "Sparassis crispa",
    "aliases": [
        "cauliflower mushroom",
        "brain fungus"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "lobed",
            "cauliflower"
        ],
        "colors": [
            "cream",
            "tan"
        ],
        "diameter_cm": [
            10,
            40
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "late summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "A large, ruffled mass resembling a head of cauliflower growing at the base of conifers. Mild, crunchy, and good eating. Unmistakable once seen.",
    "lookalikes": [
        {
            "name": "Gyromitra esculenta (False morel)",
            "distinguish": "Brain-lobed and on the ground (not at a wood base); contains gyromitrin and is POISONOUS. Sparassis is a ruffled mass on wood."
        },
        {
            "name": "Hericium species (tooth fungi)",
            "distinguish": "Also cauliflower-like but covered in spiky teeth rather than smooth ruffled lobes; edible."
        }
    ],
    "fun_fact": "A giant brain-like mass of ruffled shelves that smells faintly of peppery almonds. Tastes surprisingly like crab or lobster when sautéed."
},
{
    "id": "trametes-versicolor",
    "name": "Turkey Tail",
    "scientific_name": "Trametes versicolor",
    "aliases": [
        "Coriolus",
        "kawaratake"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "shell",
            "fan"
        ],
        "colors": [
            "brown",
            "gray",
            "blue",
            "white",
            "tan"
        ],
        "diameter_cm": [
            2,
            8
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "n/a",
        "colors": [
            "white"
        ]
    },
    "stem": {
        "colors": [],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "year-round"
    ],
    "distribution": "Worldwide",
    "regions": [
        "global"
    ],
    "description": "Thin, tough, concentric-zoned bracket fungus in overlapping colorful bands. Too leathery to eat but valued in traditional medicine (PSP/beta-glucans). A benchmark 'polypore' for ID practice.",
    "lookalikes": [
        {
            "name": "Stereum ostrea (False turkey tail)",
            "distinguish": "Smooth underside, no pores."
        }
    ],
    "fun_fact": "Wears concentric rings like a turkey's tail and is among the most-studied medicinal mushrooms (PSK/PSP) in oncology, especially in Asia. Too tough to eat, but brewed for centuries."
},
{
    "id": "fomes-fomentarius",
    "name": "Hoof Fungus",
    "scientific_name": "Fomes fomentarius",
    "aliases": [
        "tinder fungus",
        "horse hoof fungus"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "hoof",
            "bracket"
        ],
        "colors": [
            "gray",
            "black",
            "brown"
        ],
        "diameter_cm": [
            5,
            25
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "n/a",
        "colors": [
            "brown"
        ]
    },
    "stem": {
        "colors": [],
        "ring": False,
        "volva": False
    },
    "spore_print": "brown",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "year-round"
    ],
    "distribution": "Northern Hemisphere, on birch",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "Hard, hoof-shaped bracket with concentric rings and a pore surface underneath. Used historically as tinder (Ötzi the Iceman carried it) and for amadou. Inedible but culturally fascinating.",
    "lookalikes": [
        {
            "name": "Phellinus igniarius (False tinder fungus)",
            "distinguish": "Near-identical hoof bracket; also inedible with darker context flesh."
        },
        {
            "name": "Ganoderma species (reishi)",
            "distinguish": "Lacquered reddish shelf with a lateral stem and rusty-brown spores; not hoof-shaped."
        }
    ],
    "fun_fact": "Ötzi the Iceman carried this fungus 5,000 years ago — it makes excellent tinder (amadou) and was likely his fire-starter and medicine kit in one."
},
{
    "id": "calvatia-gigantea",
    "name": "Giant Puffball",
    "scientific_name": "Calvatia gigantea",
    "aliases": [
        "puffball",
        "calf's lung"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "spherical",
            "ball"
        ],
        "colors": [
            "white",
            "tan"
        ],
        "diameter_cm": [
            10,
            50
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [],
        "ring": False,
        "volva": False
    },
    "spore_print": "olive-brown",
    "habitat": "grassland",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "late summer",
        "autumn"
    ],
    "distribution": "Worldwide in pastures",
    "regions": [
        "global"
    ],
    "description": "A soccer-ball-sized white sphere with no stem, gills, or cap. Edible ONLY while pure white inside; once it yellows or turns into spores, discard. Cut one open to confirm -- never eat anything that isn't uniformly white throughout.",
    "lookalikes": [
        {
            "name": "Amanita 'egg' (young death cap/destroying angel)",
            "distinguish": "Young Amanitas underground look like small puffballs but have a stem/volva inside when cut -- DEADLY."
        },
        {
            "name": "Scleroderma (earthball)",
            "distinguish": "Has a dark, powdery interior even when young; poisonous."
        }
    ],
    "fun_fact": "Can grow bigger than a basketball and feed a family. The dried inner flesh was used as a styptic (wound-clotting) field dressing in wartime."
},
{
    "id": "scleroderma-citrinum",
    "name": "Common Earthball",
    "scientific_name": "Scleroderma citrinum",
    "aliases": [
        "earthball",
        "poison puffball"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "spherical",
            "ball"
        ],
        "colors": [
            "yellow",
            "brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [],
        "ring": False,
        "volva": False
    },
    "spore_print": "purple-black",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "Looks like a puffball but the interior is dark purple-black and powdery even when young, and the skin is thick and yellow-cracked. Causes GI upset. The dark interior is the key difference from edible puffballs.",
    "lookalikes": [
        {
            "name": "Calvatia (puffball)",
            "distinguish": "Puffballs are white inside at edible stage."
        }
    ],
    "fun_fact": "Looks like a puffball from outside but is poisonous inside — the giveaway is the dark, powdery interior and the lack of any stem. Cut before you commit.",
    "host_trees": [
        "oak",
        "pine",
        "birch",
        "beech",
        "hardwoods"
    ]
},
{
    "id": "lycoperdon-perlatum",
    "name": "Common Puffball",
    "scientific_name": "Lycoperdon perlatum",
    "aliases": [
        "gemmed puffball",
        "warted puffball"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "pear",
            "ball"
        ],
        "colors": [
            "white",
            "tan"
        ],
        "diameter_cm": [
            2,
            6
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "olive-brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Worldwide",
    "regions": [
        "global"
    ],
    "description": "Pear-shaped, covered in small warts, with a stem-like base. Edible when young and solid white inside. A safe, common beginner foraging find.",
    "lookalikes": [
        {
            "name": "Young Amanita",
            "distinguish": "Cut open: Amanita has a miniature cap/stem inside."
        }
    ],
    "fun_fact": "Covered in tiny warts and releases a puff of spores when mature — the original 'puff' ball. Edible only while pure white and firm inside."
},
{
    "id": "suillus-luteus",
    "name": "Slippery Jack",
    "scientific_name": "Suillus luteus",
    "aliases": [
        "pine bolete"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex"
        ],
        "colors": [
            "brown",
            "chestnut"
        ],
        "diameter_cm": [
            5,
            12
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "n/a",
        "colors": [
            "yellow"
        ]
    },
    "stem": {
        "colors": [
            "yellow",
            "cream"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "olive-brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere pine plantations",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "A bolete (pores, no gills) with a slimy brown cap and a slimy ring on the stem. Peel the slimy cap skin before eating. Common under pines, easy and safe once you recognize the pore surface.",
    "lookalikes": [
        {
            "name": "Suillus granulatus",
            "distinguish": "Nearly identical but lacks the slimy ring on the stem; edible."
        },
        {
            "name": "Boletus edulis (porcini)",
            "distinguish": "Larger with a dry, non-slimy cap and no ring; a choice edible, so confusion is harmless."
        }
    ],
    "fun_fact": "Named for the slimy, peelable cap cuticle that slips off like a jacket. The slimy layer is best removed before cooking or it gets gloopy.",
    "host_trees": [
        "pine"
    ]
},
{
    "id": "tricholoma-matsutake",
    "name": "Matsutake",
    "scientific_name": "Tricholoma matsutake",
    "aliases": [
        "pine mushroom",
        "matsutake"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan",
            "white"
        ],
        "diameter_cm": [
            6,
            20
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "brown"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "autumn"
    ],
    "distribution": "Asia, North America, Europe (declining)",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "Highly prized in Japan for its spicy, cinnamon-pine aroma. White flesh that stays white when cut, with a partial veil that often leaves a ring zone. Forms mycorrhizae with specific pines/oaks.",
    "lookalikes": [
        {
            "name": "Amanita species",
            "distinguish": "Matsutake has white spores and no volva; some toxic Amanitas smell similar."
        },
        {
            "name": "Tricholoma pardinum (tiger trich)",
            "distinguish": "POISONOUS; similar size and white gills but a scaly/felted cap and an abruptly bulbous stem base causing violent GI poisoning. Check the cap surface and base."
        }
    ],
    "fun_fact": "Prized in Japan for a smell described as spicy-cinnamon-dirty-socks; a single prime specimen can outprice a steak. Near-impossible to cultivate, so wild harvests fetch absurd money.",
    "host_trees": [
        "pine",
        "fir",
        "tanoak"
    ]
},
{
    "id": "russula-emetica",
    "name": "The Sickener",
    "scientific_name": "Russula emetica",
    "aliases": [
        "emetic russula"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "red",
            "pink"
        ],
        "diameter_cm": [
            4,
            10
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "A red-capped Russula with very brittle white gills and stem (characteristic of the genus -- they snap like chalk). Acrid and emetic; causes vomiting. Many Russulas are edible, so species-level ID matters.",
    "lookalikes": [
        {
            "name": "Edible Russulas (e.g. R. cyanoxantha)",
            "distinguish": "Those lack the hot, peppery taste and are not bright red."
        }
    ],
    "fun_fact": "Named for exactly what it does — emetic (vomit-inducing). The bright red cap with white gills is a classic 'looks great, feels terrible' mushroom.",
    "host_trees": [
        "pine",
        "birch",
        "spruce"
    ]
},
{
    "id": "russula-cyanoxantha",
    "name": "Charcoal Burner",
    "scientific_name": "Russula cyanoxantha",
    "aliases": [
        "blue-yellow russula"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "purple",
            "green",
            "brown",
            "red"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "A variable-colored Russula with flexible, greasy gills (unusual -- most Russula gills are brittle) and a mild, non-peppery taste. A reliable edible once you learn the genus.",
    "lookalikes": [
        {
            "name": "Russula emetica",
            "distinguish": "Sickener is bright red and acrid-tasting."
        }
    ],
    "fun_fact": "One of the few Russulas safe to eat raw — its stem doesn't crumble like chalk, the 'crunch test' that separates edible Russulas from nasty ones.",
    "host_trees": [
        "oak",
        "birch",
        "beech",
        "hardwoods"
    ]
},
{
    "id": "hypholoma-fasciculare",
    "name": "Sulfur Tuft",
    "scientific_name": "Hypholoma fasciculare",
    "aliases": [
        "sulphur tuft"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "yellow",
            "orange",
            "olive"
        ],
        "diameter_cm": [
            2,
            6
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "green",
            "olive",
            "brown"
        ]
    },
    "stem": {
        "colors": [
            "yellow"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "purple-brown",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "spring",
        "autumn"
    ],
    "distribution": "Worldwide",
    "regions": [
        "global"
    ],
    "description": "Dense clusters of sulfur-yellow caps with greenish-yellow gills on rotting wood. Bitter and poisonous (contains fasciculol). The clustered growth on wood and yellow coloring are distinctive.",
    "lookalikes": [
        {
            "name": "Armillaria mellea",
            "distinguish": "Honey fungus is larger, honey-colored, white-gilled."
        },
        {
            "name": "Edible clustered species",
            "distinguish": "None share the exact sulfur-yellow + green-gill combo on wood."
        }
    ],
    "fun_fact": "Clumps on wood with vivid yellow gills — beautiful and deadly. The immediate bitterness is a warning most people heed too late."
},
{
    "id": "cortinarius-rubellus",
    "name": "Deadly Webcap",
    "scientific_name": "Cortinarius rubellus",
    "aliases": [
        "deadly cortinarius",
        "orange webcap"
    ],
    "edibility": "deadly",
    "cap": {
        "shape": [
            "convex",
            "bell"
        ],
        "colors": [
            "orange",
            "brown",
            "rusty"
        ],
        "diameter_cm": [
            3,
            8
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "rusty",
            "orange"
        ]
    },
    "stem": {
        "colors": [
            "orange",
            "rusty"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "rusty-brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "autumn"
    ],
    "distribution": "Northern Europe and North America",
    "regions": [
        "europe",
        "north-america"
    ],
    "description": "Contains orellanine, which causes delayed (days to weeks) but often fatal kidney failure. Rusty-orange with a cobweb (cortina) veil when young. Part of a large, difficult genus best avoided by amateurs.",
    "lookalikes": [
        {
            "name": "Many Cortinarius species",
            "distinguish": "The whole genus is risky; rusty spore print is a unifying trait."
        }
    ],
    "fun_fact": "Contains orellanine, which destroys your kidneys over days to weeks — often too late by the time symptoms show. That cobweb (cortina) veil is the genus giveaway.",
    "host_trees": [
        "pine",
        "birch",
        "spruce"
    ]
},
{
    "id": "clitocybe-dealbata",
    "name": "Ivory Funnel",
    "scientific_name": "Clitocybe dealbata",
    "aliases": [
        "poisonous funnel"
    ],
    "edibility": "deadly",
    "cap": {
        "shape": [
            "funnel",
            "depressed"
        ],
        "colors": [
            "white",
            "cream",
            "pale"
        ],
        "diameter_cm": [
            2,
            5
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "grassland",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere lawns and pastures",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "Small, pale, funnel-shaped and easily confused with edible field mushrooms or oyster mushrooms. Contains muscarine, which can be fatal, especially dangerous because it looks so innocuous and grows in grazed areas.",
    "lookalikes": [
        {
            "name": "Edible white fungi",
            "distinguish": "Small size, funnel shape, and white spore print on lawns are red flags."
        }
    ],
    "fun_fact": "Tiny, white, and deadly — loaded with muscarine that overloads your nervous system. A scattered cluster has killed foragers who mistook it for an edible mousse."
},
{
    "id": "psilocybe-cubensis",
    "name": "Magic Mushroom",
    "scientific_name": "Psilocybe cubensis",
    "aliases": [
        "golden teacher",
        "cubes"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "bell"
        ],
        "colors": [
            "brown",
            "gold",
            "tan"
        ],
        "diameter_cm": [
            2,
            8
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "purple",
            "brown",
            "gray"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "blue"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "purple-brown",
    "habitat": "grassland",
    "substrate": "dung",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Subtropical/tropical worldwide",
    "regions": [
        "global"
    ],
    "potency": "moderate",
    "description": "Contains psilocybin and is a controlled hallucinogen in most jurisdictions. Bruises blue, grows on dung, has a purple-brown spore print. Listed here for education and harm reduction -- not recommended or legal in many places.",
    "lookalikes": [
        {
            "name": "Galerina marginata",
            "distinguish": "DEADLY; similar habitat/size but no blue bruising and rusty-brown spores."
        },
        {
            "name": "Panaeolus species",
            "distinguish": "Also dung-loving; some are psychoactive, some not."
        }
    ],
    "fun_fact": "The species that launched a thousand studies: contains psilocybin, now in FDA 'breakthrough therapy' trials for depression. Legal status varies wildly by place — know your local law."
},
{
    "id": "flammulina-velutipes",
    "name": "Enoki",
    "scientific_name": "Flammulina velutipes",
    "aliases": [
        "velvet foot",
        "winter mushroom",
        "enokitake"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "white",
            "tan",
            "brown"
        ],
        "diameter_cm": [
            2,
            8
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "brown",
            "tan"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "autumn",
        "winter",
        "spring"
    ],
    "distribution": "Worldwide on hardwood",
    "regions": [
        "global"
    ],
    "description": "In the wild: small brown caps on a dark, velvety stem in clusters on dead trees. Cultivated forms are the long, white, noodle-like enoki. Edible and mild.",
    "lookalikes": [
        {
            "name": "Galerina marginata",
            "distinguish": "Deadly; grows on wood too -- confirm white spores and velvety stem base."
        }
    ],
    "fun_fact": "The long, spindly white 'enoki' in stores is grown in the dark so it stretches tall and pale. In the wild it's a short, brown, velvet-stemmed mushroom on stumps."
},
{
    "id": "auricularia-auricula-judae",
    "name": "Wood Ear",
    "scientific_name": "Auricularia auricula-judae",
    "aliases": [
        "jelly ear",
        "black fungus",
        "mu er"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "ear",
            "shelf"
        ],
        "colors": [
            "brown",
            "red-brown",
            "black"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "year-round"
    ],
    "distribution": "Worldwide on elder and other hardwoods",
    "regions": [
        "global"
    ],
    "description": "A rubbery, ear-shaped jelly fungus, brown when moist and brittle when dry. Flavorless but prized for crunch in Asian cooking. No dangerous lookalikes.",
    "lookalikes": [
        {
            "name": "Auricularia polytricha (cloud ear)",
            "distinguish": "Closely related, darker and hairier on top; equally edible."
        },
        {
            "name": "Tremella species (white/yellow jellies)",
            "distinguish": "Lobed or branched jellies, not ear-shaped; also edible."
        }
    ],
    "fun_fact": "Ear-shaped jelly that stays crunchy after cooking — the texture, not the flavor, is the point in Asian soups. Also called Judas's ear, from the legend of Judas hanging on an elder tree."
},
{
    "id": "tremella-fuciformis",
    "name": "Snow Fungus",
    "scientific_name": "Tremella fuciformis",
    "aliases": [
        "silver ear",
        "white jelly mushroom",
        "yin er"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "lobed",
            "jelly"
        ],
        "colors": [
            "white",
            "cream"
        ],
        "diameter_cm": [
            3,
            12
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "parasitic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Tropical/subtropical Asia; cultivated",
    "regions": [
        "asia"
    ],
    "description": "A translucent, ruffled white jelly fungus used in Chinese desserts and soups for its texture and supposed health benefits. Requires a host fungus to fruit.",
    "lookalikes": [
        {
            "name": "Tremella mesenterica (yellow brain)",
            "distinguish": "Bright yellow lobed jelly; edible but insubstantial."
        },
        {
            "name": "Auricularia (wood ear)",
            "distinguish": "Ear-shaped brown/black jelly rather than white-lobed; both edible."
        }
    ],
    "fun_fact": "The 'beauty mushroom' of Chinese desserts — prized for skin and supposed anti-aging properties. Translucent and slippery, valued for mouthfeel over taste."
},
{
    "id": "schizophyllum-commune",
    "name": "Split Gill",
    "scientific_name": "Schizophyllum commune",
    "aliases": [
        "split-gill fungus"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "shell",
            "fan"
        ],
        "colors": [
            "white",
            "gray",
            "tan"
        ],
        "diameter_cm": [
            1,
            4
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "gray"
        ]
    },
    "stem": {
        "colors": [],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "year-round"
    ],
    "distribution": "Cosmopolitan",
    "regions": [
        "global"
    ],
    "description": "Tiny fuzzy shells with gills that split lengthwise when dry and close when wet -- a unique feature. Too tough and thin to eat; primarily of interest for its unusual biology (it has over 20,000 sexes).",
    "lookalikes": [
        {
            "name": "Small bracket fungi",
            "distinguish": "The split gills are unique."
        }
    ],
    "fun_fact": "One of the most widespread mushrooms on Earth, on every continent but Antarctica. Has over 20,000 documented mating types — a genetics record-holder."
},
{
    "id": "phallus-impudicus",
    "name": "Common Stinkhorn",
    "scientific_name": "Phallus impudicus",
    "aliases": [
        "stinkhorn"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "bell",
            "netted"
        ],
        "colors": [
            "olive",
            "green",
            "white"
        ],
        "diameter_cm": [
            3,
            5
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": False,
        "volva": True
    },
    "spore_print": "olive",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Europe, North America",
    "regions": [
        "europe",
        "north-america"
    ],
    "description": "Emerges as a white 'egg' (edible at this stage, like a truffle-ish delicacy in some cuisines), then rapidly expands into a stinky, olive-spored phallus that attracts flies to spread spores. The young egg is the edible part.",
    "lookalikes": [
        {
            "name": "Amanita 'egg'",
            "distinguish": "Both start as eggs; stinkhorn egg has a softer, more gelatinous texture and lacks a volva cup."
        }
    ],
    "fun_fact": "Erupts from a white 'egg' and smells like rotting meat to lure flies that spread its spores. The young egg is edible and considered a delicacy in some countries."
},
{
    "id": "ramaria-formosa",
    "name": "Beautiful Coral",
    "scientific_name": "Ramaria formosa",
    "aliases": [
        "coral fungus"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "branched",
            "coral"
        ],
        "colors": [
            "pink",
            "salmon",
            "tan"
        ],
        "diameter_cm": [
            8,
            20
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [
            "white",
            "tan"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "ochre",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "A pink, branching coral-shaped fungus. Causes GI upset in many people. Coral fungi are a mixed bag -- some edible, some not -- so species ID is essential and beginners should avoid them.",
    "lookalikes": [
        {
            "name": "Ramaria botrytis (edible coral)",
            "distinguish": "Different color/branch tips; coral ID is expert-level."
        }
    ],
    "fun_fact": "A pink coral pretty enough to pick and poisonous enough to regret it — causes violent vomiting. With coral fungi, the edible species are the exception, not the rule.",
    "host_trees": [
        "oak",
        "beech",
        "hardwoods"
    ]
},
{
    "id": "clavulina-cristata",
    "name": "Crested Coral",
    "scientific_name": "Clavulina cristata",
    "aliases": [
        "white coral",
        "cock's comb"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "branched",
            "coral"
        ],
        "colors": [
            "white"
        ],
        "diameter_cm": [
            3,
            8
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "White, intricately branched coral with toothed tips. Generally considered edible and mild, though not choice. A good example of the coral growth form.",
    "lookalikes": [
        {
            "name": "Ramaria formosa",
            "distinguish": "That one is pink and poisonous."
        }
    ],
    "fun_fact": "White branching coral with toothed tips — sometimes turning brown or gray from a water mold that parasitizes it. Still edible, just uglier.",
    "host_trees": [
        "oak",
        "birch",
        "beech",
        "hardwoods",
        "conifers"
    ]
},
{
    "id": "leccinum-scrobum",
    "name": "Birch Bolete",
    "scientific_name": "Leccinum scabrum",
    "aliases": [
        "rough-stemmed bolete"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex"
        ],
        "colors": [
            "brown",
            "tan",
            "gray"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "n/a",
        "colors": [
            "white",
            "gray"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "olive-brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere under birch",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "A bolete (pores) with a gray-brown cap and a stem covered in dark scabrous dots. Common under birch. Edible and easy to ID within the safe bolete group.",
    "lookalikes": [
        {
            "name": "Leccinum aurantiacum (red-capped bolete)",
            "distinguish": "Orange-red cap, also under hardwoods; edible."
        },
        {
            "name": "Boletus edulis (porcini)",
            "distinguish": "No scabrous stem dots and a smooth stem; a choice edible."
        }
    ],
    "fun_fact": "Always found under birch, with a stem covered in dark scabrous scales like a woolly jumper. The birch partnership is so tight it rarely shows up anywhere else.",
    "host_trees": [
        "birch"
    ]
},
{
    "id": "verpa-bohemica",
    "name": "Early Morel",
    "scientific_name": "Verpa bohemica",
    "aliases": [
        "False morel",
        "thimble morel"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "thimble",
            "wrinkled"
        ],
        "colors": [
            "tan",
            "brown"
        ],
        "diameter_cm": [
            2,
            5
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "spring"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "A morel-lookalike with a cap attached only at the top like a thimble on a stem, and a hollow stem. Edible when cooked but easily confused with the deadly False morel (Gyromitra) -- learn the difference before foraging.",
    "lookalikes": [
        {
            "name": "Gyromitra esculenta",
            "distinguish": "Gyromitra cap is lobed and hangs free at the edge; Verpa cap attaches at the apex only."
        },
        {
            "name": "Morchella",
            "distinguish": "True morel cap is fully attached to the stem."
        }
    ],
    "fun_fact": "A 'half-free' morel that fruits weeks before True morels — the cap hangs from the stem like a thimble. Easy to confuse with the deadly False morel if you're not paying attention."
},
{
    "id": "laetiporus-sulphureus",
    "name": "Chicken of the Woods",
    "scientific_name": "Laetiporus sulphureus",
    "aliases": [
        "sulfur shelf",
        "chicken mushroom"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "shelf",
            "bracket"
        ],
        "colors": [
            "orange",
            "yellow",
            "red"
        ],
        "diameter_cm": [
            10,
            40
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "n/a",
        "colors": [
            "yellow",
            "white"
        ]
    },
    "stem": {
        "colors": [],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Worldwide on hardwoods (and conifers in some regions)",
    "regions": [
        "global"
    ],
    "description": "Bright orange and yellow shelf clusters on tree trunks with a texture and taste likened to chicken (when young). A favorite edible -- but some react to the conifer form, so try a small amount first.",
    "lookalikes": [
        {
            "name": "Omphalotus (jack-o'-lantern)",
            "distinguish": "Also orange clusters on wood but has True gills, not pores, and is poisonous."
        }
    ],
    "fun_fact": "Tastes and shreds like chicken (seriously) when young — a famous meat substitute. But some people get gut upset, and it must not be confused with the lookalike sulfur tuft."
},
{
    "id": "amerenia-smithiana",
    "name": "Deadly Parachute",
    "scientific_name": "Amanita smithiana",
    "aliases": [
        "Smith's amanita"
    ],
    "edibility": "deadly",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "white",
            "cream",
            "tan"
        ],
        "diameter_cm": [
            4,
            10
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "white"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Pacific Northwest of North America; also reported in Europe",
    "regions": [
        "europe",
        "north-america"
    ],
    "description": "A pale, innocuous-looking Amanita whose toxins (aminohexadienoic acid) cause irreversible kidney failure. It lacks the classic volva of death-cap types, which makes it dangerously easy to mistake for a harmless white mushroom.",
    "lookalikes": [
        {
            "name": "Amanita velosa (veiled amanita)",
            "distinguish": "An edible West Coast Amanita with a tan cap and similar size; positive ID requires microscopy."
        },
        {
            "name": "Agaricus species (field mushrooms)",
            "distinguish": "Have pink-then-brown gills and a ring but no volva/ring combination like Amanita."
        }
    ],
    "fun_fact": "One of several 'little brown' amanitas whose look is no clue to its lethality.",
    "host_trees": [
        "fir",
        "hemlock",
        "douglas-fir",
        "hardwoods"
    ]
},
{
    "id": "amanita-ocreata",
    "name": "Death Angel",
    "scientific_name": "Amanita ocreata",
    "aliases": [
        "coccora",
        "European death cap (relative)"
    ],
    "edibility": "deadly",
    "cap": {
        "shape": [
            "convex",
            "bell"
        ],
        "colors": [
            "white",
            "cream",
            "pale-tan"
        ],
        "diameter_cm": [
            4,
            12
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "white"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": True,
        "volva": True
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "winter",
        "spring"
    ],
    "distribution": "Western North America (California to Baja)",
    "regions": [
        "north-america"
    ],
    "description": "A pure white, ringed amanita with a cup (volva) at the base. Contains amatoxins and is responsible for fatal poisonings, often in spring when foragers confuse it with edible mushrooms.",
    "lookalikes": [
        {
            "name": "Amanita velosa",
            "distinguish": "Edible, but the margin of the cap is distinctly fuzzy/striate; still risky without expertise."
        },
        {
            "name": "Young Agaricus",
            "distinguish": "Have pink/brown gills even when young, never a True volva cup."
        }
    ],
    "fun_fact": "Its toxicity is unrelated to cooking — amatoxins survive heat intact.",
    "host_trees": [
        "oak"
    ]
},
{
    "id": "entoloma-sinuatum",
    "name": "Livid Entoloma",
    "scientific_name": "Entoloma sinuatum",
    "aliases": [
        "leaden entoloma",
        "sinuate entoloma"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "gray",
            "tan",
            "buff"
        ],
        "diameter_cm": [
            6,
            20
        ]
    },
    "gills": {
        "attachment": "sinuate",
        "spacing": "crowded",
        "colors": [
            "pink"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "gray"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "pink",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Europe and North America",
    "regions": [
        "europe",
        "north-america"
    ],
    "description": "A large gray-cap mushroom with the giveaway pink gills and spores of the Entoloma family. Causes severe gastrointestinal poisoning; responsible for many European poisonings because it vaguely resembles an edible field mushroom.",
    "lookalikes": [
        {
            "name": "Agaricus campestris (field mushroom)",
            "distinguish": "Has chocolate-brown spores and browner gills; Entoloma keeps pink gills from the start."
        },
        {
            "name": "Tricholoma species",
            "distinguish": "White-spored lookalikes; check spore print color."
        }
    ],
    "fun_fact": "The pink spore print is the family trademark and the key to telling it from white-spored toxic amanitas.",
    "host_trees": [
        "oak",
        "birch",
        "beech",
        "hardwoods"
    ]
},
{
    "id": "sarcosphaera-crassa",
    "name": "Violet Crown Cup",
    "scientific_name": "Sarcosphaera coronaria",
    "aliases": [
        "crown cup",
        "violet fairy cap"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "cup",
            "split"
        ],
        "colors": [
            "lilac",
            "violet",
            "cream"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "spring",
        "summer"
    ],
    "distribution": "Europe, North America (west)",
    "regions": [
        "europe",
        "north-america"
    ],
    "description": "A striking cup fungus that splits into star-like segments, revealing violet to lilac inner flesh. Contains gyromitrin-like compounds and is considered poisonous, especially when consumed with alcohol.",
    "lookalikes": [
        {
            "name": "Peziza species (cup fungi)",
            "distinguish": "Similar cups but lack the violet pigment and star-like splitting; many are edible but verify."
        },
        {
            "name": "Sarcoscypha (scarlet cup)",
            "distinguish": "Smaller brilliant-red cup with no violet tone or crown split; edible."
        }
    ],
    "fun_fact": "Its color fades to cream as it ages and dries in the sun.",
    "host_trees": [
        "pine",
        "fir",
        "conifers"
    ]
},
{
    "id": "mutinus-caninus",
    "name": "Dog Stinkhorn",
    "scientific_name": "Mutinus caninus",
    "aliases": [
        "dog phallus"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "phallus",
            "cylindrical"
        ],
        "colors": [
            "orange",
            "red",
            "pink"
        ],
        "diameter_cm": [
            2,
            10
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [
            "orange",
            "pink"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "n/a",
    "habitat": "forest",
    "substrate": "litter",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Europe, North America",
    "regions": [
        "europe",
        "north-america"
    ],
    "description": "A small, orange-tipped, phallus-shaped fungus covered in olive spore slime (gleba) at the tip that attracts flies for spore dispersal. Not poisonous but inedible and foul-smelling; related to the larger stinkhorns.",
    "lookalikes": [
        {
            "name": "Phallus impudicus (common stinkhorn)",
            "distinguish": "Much larger with a lacy skirt (indusium) and a more prominent smelly gleba."
        }
    ],
    "fun_fact": "Flies do the pollination job — they eat the slime and spread spores on their feet."
},
{
    "id": "battarrea-phalloides",
    "name": "Sand Warrior",
    "scientific_name": "Battarrea phalloides",
    "aliases": [
        "desert shaggy mane",
        "stalked puffball"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "puffball",
            "umbel"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            8
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [
            "tan",
            "brown"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "brown",
    "habitat": "grassland",
    "substrate": "sand",
    "ecology": "saprotrophic",
    "season": [
        "autumn",
        "winter"
    ],
    "distribution": "Arid and semi-arid regions worldwide",
    "regions": [
        "global"
    ],
    "description": "A desert puffball on a tall, shaggy stem with a ragged skirt-like veil. Spores release from a powdery cap at the top. Too tough and insubstantial to eat; admired for its odd, sculptural form.",
    "lookalikes": [
        {
            "name": "Young puffballs (Calvatia)",
            "distinguish": "Lack the long stem and the torn skirt; Battarrea is all stalk."
        }
    ],
    "fun_fact": "It can push up through gravel and even asphalt thanks to its force-generating stem."
},
{
    "id": "xerocomellus-chrysenteron",
    "name": "Red-cracked Bolete",
    "scientific_name": "Xerocomellus chrysenteron",
    "aliases": [
        "boletus chrysenteron"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "olive",
            "tan"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "n/a",
        "colors": [
            "yellow",
            "olive"
        ]
    },
    "stem": {
        "colors": [
            "yellow",
            "brown"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "olive-brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Europe, North America",
    "regions": [
        "europe",
        "north-america"
    ],
    "description": "A common bolete whose brown cap cracks to reveal reddish flesh beneath. Mild and edible, though not as prized as porcini. A good beginner bolete to learn the pore-under-cap structure.",
    "lookalikes": [
        {
            "name": "Boletus edulis (porcini)",
            "distinguish": "Larger, paler, with a fine net pattern on the stem; both edible."
        },
        {
            "name": "Boletus satanas",
            "distinguish": "Poisonous; has a red-tinged stem and stains blue."
        }
    ],
    "fun_fact": "The red 'cracks' are how it got the name chrysenteron — 'golden inside'.",
    "host_trees": [
        "oak",
        "birch",
        "beech",
        "hardwoods"
    ]
},
{
    "id": "stropharia-rugosoannulata",
    "name": "Wine Cap",
    "scientific_name": "Stropharia rugosoannulata",
    "aliases": [
        "king stropharia",
        "garden giant"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "maroon",
            "red-brown",
            "brown"
        ],
        "diameter_cm": [
            8,
            30
        ]
    },
    "gills": {
        "attachment": "adnate",
        "spacing": "crowded",
        "colors": [
            "purple-gray",
            "brown"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "gray"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "purple-brown",
    "habitat": "garden",
    "substrate": "woodchip",
    "ecology": "saprotrophic",
    "season": [
        "spring",
        "summer",
        "autumn"
    ],
    "distribution": "Europe, North America; widely cultivated",
    "regions": [
        "europe",
        "north-america"
    ],
    "description": "A large, wine-red capped mushroom that fruits on wood chips and mulched garden beds. Easy to cultivate and a reliable edible with a meaty texture. A favorite for permaculture gardens.",
    "lookalikes": [
        {
            "name": "Chlorophyllum molybdites",
            "distinguish": "Poisonous; has green spores and a scaly tan cap, not wine-red."
        },
        {
            "name": "Agaricus species",
            "distinguish": "Have pink-then-brown gills and a ring but a different cap color."
        }
    ],
    "fun_fact": "It's one of the few gourmet mushrooms you can grow in a backyard mulch bed."
},
{
    "id": "pleurotus-pulmonarius",
    "name": "Phoenix Oyster",
    "scientific_name": "Pleurotus pulmonarius",
    "aliases": [
        "lung oyster",
        "pale oyster"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "fan",
            "shelf"
        ],
        "colors": [
            "cream",
            "tan",
            "gray"
        ],
        "diameter_cm": [
            4,
            15
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "lilac-gray",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "spring",
        "summer",
        "autumn"
    ],
    "distribution": "Worldwide",
    "regions": [
        "global"
    ],
    "description": "A pale, fan-shaped oyster mushroom that fruits on dead hardwoods, often in warm weather (unlike the cooler-loving pearl oyster). Excellent edible, mild and tender; nearly identical in use to the pearl oyster.",
    "lookalikes": [
        {
            "name": "Pleurotus ostreatus (pearl oyster)",
            "distinguish": "Very similar; distinguished mainly by season and spore print shade."
        },
        {
            "name": "Ivory funnel (Clitocybe dealbata)",
            "distinguish": "Poisonous; smaller, centrally stemmed, and grows on the ground."
        }
    ],
    "fun_fact": "Its lilac-gray spore print helps separate it from the white-spored poisonous lookalikes."
},
{
    "id": "grifola-frondosa",
    "name": "Hen of the Woods",
    "scientific_name": "Grifola frondosa",
    "aliases": [
        "maitake",
        "sheep's head"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "rosette",
            "shelf"
        ],
        "colors": [
            "gray",
            "brown",
            "tan"
        ],
        "diameter_cm": [
            10,
            60
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "gray"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "autumn"
    ],
    "distribution": "Asia, Europe, North America",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "A large, clustered 'rosette' of grayish fan caps at the base of oaks and other hardwoods. Prized edible (maitake) with a rich, earthy flavor and a celebrated status in Asian cuisine and medicine.",
    "lookalikes": [
        {
            "name": "Clustered Polyporus (Meripilus)",
            "distinguish": "Has pores rather than gills and blackens when bruised."
        },
        {
            "name": "Berkeley's polypore",
            "distinguish": "Pored, not gilled; both grow at tree bases."
        }
    ],
    "fun_fact": "A single clump can weigh several kilos — hence 'hen of the woods'."
},
{
    "id": "tuber-melanosporum",
    "name": "Black Truffle",
    "scientific_name": "Tuber melanosporum",
    "aliases": [
        "Périgord truffle",
        "black diamond"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "tuber",
            "subterranean"
        ],
        "colors": [
            "black",
            "brown"
        ],
        "diameter_cm": [
            2,
            9
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [],
        "ring": False,
        "volva": False
    },
    "spore_print": "n/a",
    "habitat": "forest",
    "substrate": "roots",
    "ecology": "mycorrhizal",
    "season": [
        "winter",
        "spring"
    ],
    "distribution": "Mediterranean Europe, cultivated worldwide",
    "regions": [
        "europe",
        "global"
    ],
    "description": "A subterranean, knobbly black fungus forming with oak and hazel roots. Among the most prized edibles in the world for its intense aroma. Found by trained dogs or pigs; never visible above ground.",
    "lookalikes": [
        {
            "name": "Tuber aestivum (summer truffle)",
            "distinguish": "Lighter, milder, and found in warmer months; similar but less aromatic."
        },
        {
            "name": "Deer truffle (Elaphomyces)",
            "distinguish": "Inedible False truffle with a different internal marbling; ID needs expertise."
        }
    ],
    "fun_fact": "Truffle hunters once used pigs, but dogs are preferred now — pigs tend to eat the prize.",
    "host_trees": [
        "oak",
        "hazel"
    ]
},
{
    "id": "morchella-conica",
    "name": "Conical Morel",
    "scientific_name": "Morchella conica",
    "aliases": [
        "black morel",
        "pointed morel"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "cone",
            "honeycomb"
        ],
        "colors": [
            "gray",
            "brown",
            "black"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "cream",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "spring"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "A classic morel with a tall, conical, deeply pitted cap. A top-tier edible with a nutty, smoky flavor — but MUST be cooked; raw morels are toxic. Found in spring, often after disturbance or burns.",
    "lookalikes": [
        {
            "name": "Gyromitra esculenta (False morel)",
            "distinguish": "Brain-like wrinkled cap, not honeycomb pits; contains gyromitrin and is poisonous."
        },
        {
            "name": "Verpa bohemica",
            "distinguish": "Cap hangs like a thimble on a separate stem; less choice."
        }
    ],
    "fun_fact": "Morels and trees sometimes fruit in the same burned area the year after a fire."
},
{
    "id": "amanita-virosa",
    "name": "Death Angel (European)",
    "scientific_name": "Amanita virosa",
    "aliases": [
        "destroying angel",
        "white death cap"
    ],
    "edibility": "deadly",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "white",
            "cream"
        ],
        "diameter_cm": [
            5,
            12
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "white"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": True,
        "volva": True
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Europe, introduced N. America",
    "regions": [
        "europe",
        "north-america"
    ],
    "description": "Pallid all-white destroying angel in the same lethal group as A. bisporigera and A. ocreata. Contains amatoxins; the white volva cup at the base is the tell-tale death sign.",
    "lookalikes": [
        {
            "name": "Amanita bisporigera",
            "distinguish": "Near-identical NA destroying angel; both deadly -- volva + white gills are the danger signal."
        },
        {
            "name": "Amanita caesarea (Caesar's mushroom)",
            "distinguish": "Edible Amanita has an orange cap/stem, never the stark white volva look."
        },
        {
            "name": "Calvatia (puffball)",
            "distinguish": "Young puffballs are solid white inside; destroying angels have gills + a stem."
        }
    ],
    "fun_fact": "Amatoxins resist cooking, freezing, and drying -- no preparation makes it safe.",
    "host_trees": [
        "oak",
        "birch",
        "beech",
        "spruce"
    ]
},
{
    "id": "amanita-rubescens",
    "name": "The Blusher",
    "scientific_name": "Amanita rubescens",
    "aliases": [
        "blushing amanita"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "pinkish"
        ],
        "ring": True,
        "volva": True
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "One of the few edible Amanitas -- but only for the experienced. Flesh and stem bruise pink/red, and it keeps a skirt-like ring + volva remnants. A key teaching species: most Amanitas kill, this one is eaten.",
    "lookalikes": [
        {
            "name": "Amanita muscaria (fly agaric)",
            "distinguish": "Fly agaric is red-capped and poisonous; the Blusher is brown and reddens where bruised."
        },
        {
            "name": "Amanita phalloides (death cap)",
            "distinguish": "Death cap stays green/tan and does NOT redden; if in doubt, never eat an Amanita."
        }
    ],
    "fun_fact": "Its scientific name means 'reddening' -- the bruise colour is the ID clue.",
    "host_trees": [
        "oak",
        "pine",
        "birch",
        "beech",
        "spruce"
    ]
},
{
    "id": "cortinarius-orellanus",
    "name": "Deadly Webcap",
    "scientific_name": "Cortinarius orellanus",
    "aliases": [
        "orange webcap"
    ],
    "edibility": "deadly",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "orange",
            "brown",
            "rust"
        ],
        "diameter_cm": [
            3,
            8
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "rust",
            "orange"
        ]
    },
    "stem": {
        "colors": [
            "orange",
            "rust"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "rust",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "autumn"
    ],
    "distribution": "Europe, N. America",
    "regions": [
        "europe",
        "north-america"
    ],
    "description": "Ounce-for-ounce one of the most dangerous mushrooms: contains orellanine, which causes irreversible kidney failure with a delay of days to weeks. Rusty spores and an orange-brown cap.",
    "lookalikes": [
        {
            "name": "Many Cortinarius species",
            "distinguish": "Most webcaps are unsafe to eat; the genus is best avoided entirely."
        },
        {
            "name": "Cantharellus (chanterelle)",
            "distinguish": "Chanterelles are yellow with blunt False gills and a yellow spore print, not rusty."
        }
    ],
    "fun_fact": "Symptoms can appear up to 3 weeks later -- by then kidney damage is often permanent.",
    "host_trees": [
        "oak",
        "birch",
        "beech"
    ]
},
{
    "id": "lepiota-brunneoincarnata",
    "name": "Deadly Parasol",
    "scientific_name": "Lepiota brunneoincarnata",
    "aliases": [
        "browned parasol"
    ],
    "edibility": "deadly",
    "cap": {
        "shape": [
            "convex",
            "umbonate"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            2,
            6
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "brown"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "grassland",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "late summer",
        "autumn"
    ],
    "distribution": "Europe, N. America",
    "regions": [
        "europe",
        "north-america"
    ],
    "description": "Small, deadly Lepiota containing amatoxins, easily mistaken for an edible parasol or button mushroom. Brown scaly cap, a ring on the stem, and a bulbous base.",
    "lookalikes": [
        {
            "name": "Macrolepiota procera (parasol)",
            "distinguish": "True parasol is much larger (cap 10-25cm) with a shaggy brown-scaled cap and movable ring."
        },
        {
            "name": "Agaricus species (field/button mushrooms)",
            "distinguish": "Field mushrooms have pink-then-brown gills and a brown spore print; Lepiotas have white spores."
        }
    ],
    "fun_fact": "Several small Lepiota species are lethally poisonous despite looking like harmless fairy-ring mushrooms."
},
{
    "id": "galerina-autumnalis",
    "name": "Autumn Galerina",
    "scientific_name": "Galerina autumnalis",
    "aliases": [
        "deadly galerina"
    ],
    "edibility": "deadly",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan",
            "yellow-brown"
        ],
        "diameter_cm": [
            2,
            5
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "rust",
            "brown"
        ]
    },
    "stem": {
        "colors": [
            "brown",
            "yellowish"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "rust",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "Amatoxin-containing little brown mushroom that grows on wood and is a classic fatal confusion with edible oysters and honey fungus. Rusty-brown spores and a ring on the stem.",
    "lookalikes": [
        {
            "name": "Pleurotus ostreatus (oyster mushroom)",
            "distinguish": "Oysters grow on wood too but have white decurrent gills and a white spore print, no ring."
        },
        {
            "name": "Armillaria mellea (honey fungus)",
            "distinguish": "Honey fungus has yellow-brown caps and a ring but whitish spore print and grows from a shared base."
        },
        {
            "name": "Kuehneromyces mutabilis",
            "distinguish": "Similar wood-loving brown mushroom with a ring; also best avoided by non-experts."
        }
    ],
    "fun_fact": "Its amatoxin load is so reliable that foragers use Galerina to test for amatoxins in new areas."
},
{
    "id": "kuehneromyces-mutabilis",
    "name": "Sheathed Woodtuft",
    "scientific_name": "Kuehneromyces mutabilis",
    "aliases": [
        "changing pholiota"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan",
            "yellow-brown"
        ],
        "diameter_cm": [
            2,
            6
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "tan",
            "rust"
        ]
    },
    "stem": {
        "colors": [
            "brown"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "rust",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "spring",
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "Wood-growing brown mushroom with a ring, once eaten in parts of Europe but now widely considered toxic and a dangerous Galerina lookalike. Colour shifts from damp dark-brown to pale when dry.",
    "lookalikes": [
        {
            "name": "Galerina marginata (deadly galerina)",
            "distinguish": "Near-identical and amatoxin-deadly; the two are separated only by microscopy. Do not eat either without expert ID."
        },
        {
            "name": "Armillaria mellea (honey fungus)",
            "distinguish": "Honey fungus has a whitish spore print and lacks the strong ring of Kuehneromyces."
        }
    ],
    "fun_fact": "So similar to deadly Galerina that many guides simply say: if it grows on wood with a ring and rusty spores, leave it."
},
{
    "id": "entoloma-rhodopolium",
    "name": "Pinkgill",
    "scientific_name": "Entoloma rhodopolium",
    "aliases": [
        "wood pinkgill"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "grey",
            "brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            9
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "pink",
            "salmon"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "grey"
        ]
    },
    "spore_print": "pink",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "A grey-brown mushroom with pink gills and a pink spore print -- the hallmark of the Entoloma genus, many of which are poisonous. Causes severe gastrointestinal illness.",
    "lookalikes": [
        {
            "name": "Tricholoma species",
            "distinguish": "Some Tricholomas are edible but have white spores, not pink."
        },
        {
            "name": "Agaricus species",
            "distinguish": "Field mushrooms have brown spores and free gills, never pink."
        }
    ],
    "fun_fact": "The pink spore print is the single fastest way to rule a mushroom out of the 'safe edibles' group."
},
{
    "id": "hebeloma-crustuliniforme",
    "name": "Poison Pie",
    "scientific_name": "Hebeloma crustuliniforme",
    "aliases": [
        "snapping-turtle mushroom"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex"
        ],
        "colors": [
            "cream",
            "tan",
            "brown"
        ],
        "diameter_cm": [
            3,
            9
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "cream",
            "tan"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ]
    },
    "spore_print": "brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "late summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "Common mycorrhizal mushroom with a sticky pale cap and a mealy, radish-like smell. Poisonous, causing vomiting and diarrhea; a frequent accidental pickup by new foragers.",
    "lookalikes": [
        {
            "name": "Agaricus species (field/button mushrooms)",
            "distinguish": "Edible Agaricus have pink-then-brown gills and a brown spore print; Hebeloma gills stay pale and it smells of radish."
        },
        {
            "name": "Edible white fungi",
            "distinguish": "Many white gilled mushrooms are dangerous; the mealy odour is a Hebeloma clue."
        }
    ],
    "fun_fact": "Its Latin name means 'crust-like', a nod to the smooth, bun-like cap.",
    "host_trees": [
        "oak",
        "birch",
        "poplar",
        "willow",
        "conifers"
    ]
},
{
    "id": "tricholoma-equestre",
    "name": "Man-on-Horseback",
    "scientific_name": "Tricholoma equestre",
    "aliases": [
        "yellow tricholoma"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "yellow",
            "olive",
            "brown"
        ],
        "diameter_cm": [
            4,
            10
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "yellow",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "yellowish"
        ]
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "Once considered a good edible, now linked to rhabdomyolysis (muscle breakdown) and at least one death when eaten repeatedly. Yellowish cap and yellow gills, growing under conifers.",
    "lookalikes": [
        {
            "name": "Cantharellus (chanterelle)",
            "distinguish": "Chanterelles are yellow but have blunt False gills and grow in moss/leaf litter, not with the white spores of Tricholoma."
        },
        {
            "name": "Tricholoma matsutake",
            "distinguish": "Matsutake is prizzed and edible but smells of cinnamon/spice; equestre smells faintly of flour."
        }
    ],
    "fun_fact": "A reminder that 'edible' can be conditional -- this one fails only after repeated meals.",
    "host_trees": [
        "pine",
        "spruce",
        "conifers"
    ]
},
{
    "id": "marasmius-oreades",
    "name": "Fairy Ring Mushroom",
    "scientific_name": "Marasmius oreades",
    "aliases": [
        "scotch bonnet"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat",
            "umbilicate"
        ],
        "colors": [
            "tan",
            "brown",
            "cream"
        ],
        "diameter_cm": [
            2,
            5
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "distant",
        "colors": [
            "cream",
            "tan"
        ]
    },
    "stem": {
        "colors": [
            "tan",
            "brown"
        ]
    },
    "spore_print": "white",
    "habitat": "grassland",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "spring",
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "Small, tough, fragrant mushroom that grows in rings on lawns and pastures -- the classic 'fairy ring'. A good edible with a nutty flavour, best dried. Must be well cooked.",
    "lookalikes": [
        {
            "name": "Clitocybe dealbata (ivory funnel)",
            "distinguish": "Deadly ivory funnel also forms rings in grass but has a mealy smell and is muscarine-poisonous."
        },
        {
            "name": "Agaricus campestris (field mushroom)",
            "distinguish": "Edible and also lawn-growing, but has pink-then-brown gills and a ring; no fairy-ring confusion risk since it is safe too."
        }
    ],
    "fun_fact": "The rings it forms can grow outward for decades -- some are centuries old."
},
{
    "id": "agaricus-arvensis",
    "name": "Horse Mushroom",
    "scientific_name": "Agaricus arvensis",
    "aliases": [
        "princess mushroom"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "white",
            "cream",
            "tan"
        ],
        "diameter_cm": [
            8,
            20
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "pink",
            "brown"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "brown",
    "habitat": "grassland",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "A large, choice meadow Agaricus with a pleasant anise scent, closely related to the button mushroom. Flesh may yellow slightly when bruised. One of the best wild edibles.",
    "lookalikes": [
        {
            "name": "Agaricus xanthodermus (yellow stainer)",
            "distinguish": "Poisonous stainer also yellows but smells of phenol/ink; arvensis smells sweetly of anise."
        },
        {
            "name": "Amanita species",
            "distinguish": "Death caps can sit in grass too; Agaricus have brown spores and pink-then-brown gills, never a volva."
        }
    ],
    "fun_fact": "Its anise odour is the quick field test that separates it from the poisonous yellow stainer."
},
{
    "id": "pleurotus-eryngii",
    "name": "King Oyster",
    "scientific_name": "Pleurotus eryngii",
    "aliases": [
        "king trumpet",
        "eryngii"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan",
            "grey"
        ],
        "diameter_cm": [
            4,
            12
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "tan"
        ]
    },
    "spore_print": "white",
    "habitat": "grassland",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "autumn",
        "winter"
    ],
    "distribution": "Mediterranean, Europe, Asia",
    "regions": [
        "asia",
        "europe"
    ],
    "description": "Meaty, thick-stemmed oyster relative that grows on the roots of spiny shrubs (eryngo). Prized for its firm texture and umami flavour; widely cultivated.",
    "lookalikes": [
        {
            "name": "Pleurotus ostreatus (oyster mushroom)",
            "distinguish": "True oyster has a fan cap and the same edible status; eryngii is chunkier with a solid stem."
        },
        {
            "name": "Omphalotus (jack-o'-lantern)",
            "distinguish": "Jack-o'-lantern is poisonous and glows faintly in the dark; oysters do not."
        }
    ],
    "fun_fact": "The thick stem is the edible part most people throw away -- it is the best bit."
},
{
    "id": "craterellus-cornucopioides",
    "name": "Black Trumpet",
    "scientific_name": "Craterellus cornucopioides",
    "aliases": [
        "horn of plenty",
        "trumpet of death"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "funnel",
            "irregular"
        ],
        "colors": [
            "black",
            "dark grey",
            "brown"
        ],
        "diameter_cm": [
            2,
            7
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "distant",
        "colors": [
            "grey",
            "black"
        ]
    },
    "stem": {
        "colors": [
            "black",
            "grey"
        ]
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "Fragrant, all-black funnel mushroom that hides in leaf litter and is easy to miss. Intensely flavoured, highly prizzed edible. No dangerous lookalikes share its combo of black colour and hollow funnel shape.",
    "lookalikes": [
        {
            "name": "Cantharellus (chanterelle)",
            "distinguish": "Chanterelles are yellow/orange; black trumpets are dark and have a smokier taste."
        },
        {
            "name": "Craterellus fallax (False black trumpet)",
            "distinguish": "Near-identical and also edible; the two are treated as interchangeable in the kitchen."
        }
    ],
    "fun_fact": "It is one of the few choice fungi with essentially no poisonous confusion -- a safe one to learn first.",
    "host_trees": [
        "oak",
        "beech",
        "hazel"
    ]
},
{
    "id": "boletus-bicolor",
    "name": "Two-colored Bolete",
    "scientific_name": "Boletus bicolor",
    "aliases": [
        "red-cracked bolete"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex"
        ],
        "colors": [
            "red",
            "brown",
            "pink"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "crowded",
        "colors": [
            "yellow",
            "red"
        ]
    },
    "stem": {
        "colors": [
            "yellow",
            "red"
        ]
    },
    "spore_print": "olive",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "E. North America",
    "regions": [
        "north-america"
    ],
    "description": "Red-capped bolete with yellow pores that bruise blue. Edible and good when young, but the blue bruising must be told apart from the poisonous red-capped boletes.",
    "lookalikes": [
        {
            "name": "Boletus sensibilis",
            "distinguish": "Very similar and also blue-bruising but can cause illness; the two are hard to separate -- caution advised."
        },
        {
            "name": "Boletus satanas (devil's bolete)",
            "distinguish": "Devil's bolete is poisonous with a bulbous base and red pores on a fat stem; avoid all red-pored boletes when unsure."
        }
    ],
    "fun_fact": "The rule for boletes: red pores + blue bruising = be very careful; many are edible, some are not.",
    "host_trees": [
        "oak"
    ]
},
{
    "id": "suillus-americanus",
    "name": "American Slippery Jack",
    "scientific_name": "Suillus americanus",
    "aliases": [
        "chicken fat mushroom"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex"
        ],
        "colors": [
            "yellow",
            "brown",
            "tan"
        ],
        "diameter_cm": [
            4,
            10
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "crowded",
        "colors": [
            "yellow"
        ]
    },
    "stem": {
        "colors": [
            "yellow"
        ],
        "ring": True
    },
    "spore_print": "brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "N. America (pine)",
    "regions": [
        "north-america"
    ],
    "description": "Slimy-capped, dotted-stemmed bolete under pines. Edible after the slimy cuticle and pore layer are removed; mild flavour. A safe, common beginner bolete.",
    "lookalikes": [
        {
            "name": "Suillus luteus (slippery jack)",
            "distinguish": "Nearly identical and also edible; americanus has dotted (not ring-only) stems and grows with eastern pines."
        },
        {
            "name": "Suillus spraguei (painted suillus)",
            "distinguish": "Red-scaled cap, also eastern pine + edible; the dotted stem on americanus separates them."
        }
    ],
    "fun_fact": "The slimy cap is the 'slippery' part -- peel it and the mushroom underneath is the meal.",
    "host_trees": [
        "pine"
    ]
},
{
    "id": "russula-brevipes",
    "name": "Short-stemmed Russula",
    "scientific_name": "Russula brevipes",
    "aliases": [
        "bread mushroom"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "white",
            "cream",
            "tan"
        ],
        "diameter_cm": [
            5,
            20
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ]
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "N. America",
    "regions": [
        "north-america"
    ],
    "description": "Large, squat white Russula with a peppery taste raw (mild when cooked). Edible and common; the peppery bite is typical of many Russulas, most of which are at worst unpalatable, not deadly.",
    "lookalikes": [
        {
            "name": "Russula emetica (the sickener)",
            "distinguish": "The sickener is also white but intensely peppery and poisonous; brevipes is mild-to-moderate and edible cooked."
        },
        {
            "name": "Edible white fungi",
            "distinguish": "Its brittle flesh (snaps like chalk) is the Russula family trait -- useful but not enough alone to declare safe."
        }
    ],
    "fun_fact": "Underneath, this mushroom is sometimes parasitised into a 'lobster mushroom' by another fungus.",
    "host_trees": [
        "oak",
        "pine",
        "fir",
        "conifers"
    ]
},
{
    "id": "armillaria-tabescens",
    "name": "Ringless Honey Fungus",
    "scientific_name": "Armillaria tabescens",
    "aliases": [
        "ringless honey mushroom"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan",
            "honey"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "brown",
            "tan"
        ],
        "ring": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "parasitic",
    "season": [
        "autumn"
    ],
    "distribution": "N. America, Europe, Asia",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "Honey-coloured clustered mushroom like Honey Fungus but lacking the ring. Edible when cooked (the cause of many poisoning cases is eating it undercooked). Grows at the base of trees in big clumps.",
    "lookalikes": [
        {
            "name": "Armillaria mellea (honey fungus)",
            "distinguish": "The ringed cousin; both edible cooked, both confused with deadly Galerina on wood."
        },
        {
            "name": "Galerina marginata (deadly galerina)",
            "distinguish": "Rusty-spored and amatoxin-deadly; honey mushrooms have a white spore print -- check spores before eating."
        }
    ],
    "fun_fact": "Armillaria is the largest living organism on Earth -- a single clone in Oregon covers ~10 km2."
},
{
    "id": "psilocybe-semilanceata",
    "name": "Liberty Cap",
    "scientific_name": "Psilocybe semilanceata",
    "aliases": [
        "magic mushroom",
        "liberty cap"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "conical",
            "bell"
        ],
        "colors": [
            "brown",
            "tan",
            "cream"
        ],
        "diameter_cm": [
            1,
            2
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "purple-brown",
            "brown"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ]
    },
    "spore_print": "purple-brown",
    "habitat": "grassland",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "potency": "high",
    "description": "Small conical grassland mushroom containing psilocybin (a psychedelic). Legally restricted in many places and not food -- included here for education, not use. Bruises blue and has a distinct nipple on the cap.",
    "lookalikes": [
        {
            "name": "Panaeolus species",
            "distinguish": "Some Panaeolus are also psychoactive; many grassland little brown mushrooms are not -- microscopy is needed."
        },
        {
            "name": "Galerina marginata (deadly galerina)",
            "distinguish": "Rusty-spored and amatoxin-deadly; the danger of confusing the two is why ID here is expert-only."
        }
    ],
    "fun_fact": "One of the most widespread naturally occurring psychedelic mushrooms on the planet."
},
{
    "id": "ganoderma-lucidum",
    "name": "Reishi",
    "scientific_name": "Ganoderma lucidum",
    "aliases": [
        "lingzhi",
        "varnished conk"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "kidney",
            "shelf"
        ],
        "colors": [
            "red",
            "orange",
            "brown"
        ],
        "diameter_cm": [
            5,
            25
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "crowded",
        "colors": [
            "white",
            "tan"
        ]
    },
    "stem": {
        "colors": [
            "red",
            "brown"
        ]
    },
    "spore_print": "brown",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "parasitic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Worldwide (temperate/tropical)",
    "regions": [
        "global"
    ],
    "description": "Glossy red-brown shelf fungus used in traditional medicine (usually as a tea/extract, not eaten). Too woody to eat but prizzed. Kidney-shaped cap with a lacquered sheen.",
    "lookalikes": [
        {
            "name": "Ganoderma tsugae",
            "distinguish": "Near-identical hemlock reishi, also medicinal; the two are used interchangeably."
        },
        {
            "name": "Trametes versicolor (turkey tail)",
            "distinguish": "Turkey tail is thinner, multicoloured, and inedible too; reishi is thicker with a shiny red coat."
        }
    ],
    "fun_fact": "Its Chinese name lingzhi means 'mushroom of immortality' -- valued for millennia as medicine."
},
{
    "id": "fistulina-hepatica",
    "name": "Beefsteak Fungus",
    "scientific_name": "Fistulina hepatica",
    "aliases": [
        "beefsteak mushroom",
        "ox tongue"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "shelf",
            "tongue"
        ],
        "colors": [
            "red",
            "brown",
            "pink"
        ],
        "diameter_cm": [
            5,
            25
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "crowded",
        "colors": [
            "pink",
            "red"
        ]
    },
    "stem": {
        "colors": [
            "red",
            "pink"
        ]
    },
    "spore_print": "pink",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "parasitic",
    "season": [
        "late summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "Red, tongue-shaped bracket that bleeds a blood-red juice when cut and tastes faintly of beef. Edible and tangy; often grows on old oaks. Individual tubes (not a fused pore surface) are the giveaway.",
    "lookalikes": [
        {
            "name": "Ganoderma lucidum (reishi)",
            "distinguish": "Lacquered red-brown shelf, inedible/medicinal and never bleeds red juice when cut."
        },
        {
            "name": "Laetiporus sulphureus (chicken of the woods)",
            "distinguish": "Chicken of the woods is yellow and also edible; beefsteak is red and tongue-shaped."
        }
    ],
    "fun_fact": "Cut it and the juice really does look like blood -- hence 'beefsteak'."
},
{
    "id": "calocybe-gambosa",
    "name": "St George's Mushroom",
    "scientific_name": "Calocybe gambosa",
    "aliases": [
        "st george mushroom"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "white",
            "cream",
            "tan"
        ],
        "diameter_cm": [
            4,
            12
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ]
    },
    "spore_print": "white",
    "habitat": "grassland",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "spring"
    ],
    "distribution": "Europe, N. America",
    "regions": [
        "europe",
        "north-america"
    ],
    "description": "Meaty, fragrant spring mushroom that appears around St George's Day (23 Apr). Choice edible with a strong floury smell. Grows in rings in grassy places.",
    "lookalikes": [
        {
            "name": "Clitocybe dealbata (ivory funnel)",
            "distinguish": "Deadly ivory funnel also rings in grass; St George's has a strong mealy/flour smell and white (not dangerously muscarine) profile -- but expert ID is essential."
        },
        {
            "name": "Marasmius oreades (fairy ring)",
            "distinguish": "Fairy ring is smaller, tougher, and less mealy; both can form rings."
        }
    ],
    "fun_fact": "Timed to St George's Day so reliably that foragers use the calendar as an ID clue."
},
{
    "id": "lactarius-piperatus",
    "name": "Peppery Milkcap",
    "scientific_name": "Lactarius piperatus",
    "aliases": [
        "pepper milkcap"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "convex",
            "flat",
            "umbilicate"
        ],
        "colors": [
            "white",
            "cream"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ]
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "Pure white milkcap that exudes white latex and is ferociously peppery raw. Too acrid to eat for most, though some cultures salt-cure it. A classic 'beware' mushroom of the milkcap group.",
    "lookalikes": [
        {
            "name": "Lactarius deliciosus (saffron milkcap)",
            "distinguish": "Saffron milkcap is edible with orange milk and carrot-coloured stains; piperatus is white and searingly hot."
        },
        {
            "name": "Lactarius torminosus (woolly milkcap)",
            "distinguish": "Woolly milkcap is also inedible with a fuzzy cap edge; both are white and peppery."
        }
    ],
    "fun_fact": "The peppery burn is a defence chemical -- insects and mammals learn to leave milkcaps alone.",
    "host_trees": [
        "oak",
        "birch",
        "beech",
        "hardwoods"
    ]
},
{
    "id": "chlorophyllum-brunneum",
    "name": "Shaggy Parasol",
    "scientific_name": "Chlorophyllum brunneum",
    "aliases": [
        "brown shaggy parasol"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "umbonate"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            8,
            25
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "brown",
            "white"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "grassland",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "N. America",
    "regions": [
        "north-america"
    ],
    "description": "Large parasol with a brown scaly cap, a movable ring, and a fat, often bulbous stem that bruises orange-yellow. Poisonous, causing severe GI upset -- easily confused with the edible True parasol.",
    "lookalikes": [
        {
            "name": "Macrolepiota procera (parasol)",
            "distinguish": "True parasol is edible with a slender, snake-skin stem; brunneum has a swollen stem that stains yellow."
        },
        {
            "name": "Chlorophyllum molybdites (green-spored parasol)",
            "distinguish": "Another poisonous parasol whose spores are green -- the key danger sign."
        }
    ],
    "fun_fact": "The bulbous, yellow-bruising stem is the trap: it looks like an edible parasol but is not."
},
{
    "id": "morchella-angusticeps",
    "name": "Black Morel",
    "scientific_name": "Morchella angusticeps",
    "aliases": [
        "eastern black morel"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "conical",
            "pitted"
        ],
        "colors": [
            "black",
            "dark brown",
            "grey"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [
            "cream",
            "white"
        ]
    },
    "spore_print": "cream",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "spring"
    ],
    "distribution": "E. North America",
    "regions": [
        "north-america"
    ],
    "description": "Prized black-capped morel of eastern North American springs. Top-tier edible with a deep, smoky flavour -- but MUST be cooked; raw morels are toxic. Honeycomb pits on a dark conical cap.",
    "lookalikes": [
        {
            "name": "Gyromitra esculenta (False morel)",
            "distinguish": "False morel has a lobed, brain-like cap, not honeycomb pits, and is deadly."
        },
        {
            "name": "Verpa bohemica (early morel)",
            "distinguish": "Verpa's cap hangs free like a thimble; True morels have a continuous pitted cap."
        }
    ],
    "fun_fact": "Morel hunters guard their spring spots like state secrets -- the best ones are never shared."
},
{
    "id": "tuber-aestivum",
    "name": "Summer Truffle",
    "scientific_name": "Tuber aestivum",
    "aliases": [
        "burgundy truffle"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "round",
            "lumpy"
        ],
        "colors": [
            "black",
            "brown"
        ],
        "diameter_cm": [
            2,
            7
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [
            "black",
            "brown"
        ]
    },
    "spore_print": "n/a",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Europe, N. Africa, Middle East",
    "regions": [
        "africa",
        "europe"
    ],
    "description": "Subterranean, aromatic truffle with a black warty skin and a pale marbled interior. Highly prizzed edible, hunted with trained dogs or pigs. Found by smell, not sight, under hardwoods.",
    "lookalikes": [
        {
            "name": "Tuber melanosporum (black truffle)",
            "distinguish": "The prizzed Perigord truffle, near-identical and also choice; aestivum is milder and ripens in summer."
        },
        {
            "name": "Deer truffle (Elaphomyces)",
            "distinguish": "A common False truffle that is inedible and lacks the aromatic interior."
        }
    ],
    "fun_fact": "Truffles have no cap, gills, or stem -- they are the underground fruit of a fungus, more like a potato than a mushroom.",
    "host_trees": [
        "oak",
        "beech",
        "hazel",
        "hardwoods"
    ]
},
{
    "id": "hericium-coralloides",
    "name": "Coral Tooth Fungus",
    "scientific_name": "Hericium coralloides",
    "aliases": [
        "comb tooth",
        "coral hericium"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "coral",
            "toothed"
        ],
        "colors": [
            "white",
            "cream"
        ],
        "diameter_cm": [
            5,
            30
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [
            "white"
        ]
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "late summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "Cascading white mass of fine hanging teeth, like a frozen waterfall. Choice edible with a seafood-like flavour, closely related to Lion's Mane. Grows on dead hardwoods.",
    "lookalikes": [
        {
            "name": "Hericium erinaceus (lion's mane)",
            "distinguish": "Lion's mane has longer, shaggier single clusters; both are choice and nearly interchangeable in the kitchen."
        },
        {
            "name": "Artomyces pyxidatus (crown-tipped coral)",
            "distinguish": "Branched coral with little crown-tipped ends; edible but less choice than Hericium. Confusion is harmless."
        }
    ],
    "fun_fact": "All three Hericium species are edible -- a rare group where every member is a good meal."
},
{
    "id": "agrocybe-aegerita",
    "name": "Poplar Mushroom",
    "scientific_name": "Agrocybe aegerita",
    "aliases": [
        "agrocybe cylindracea",
        "black poplar mushroom"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            4,
            12
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "clay",
            "brown"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "tan"
        ],
        "ring": True
    },
    "spore_print": "brown",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "spring",
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "Brown capped mushroom in clusters on poplar and other hardwoods. Edible with a mild, pleasant flavour; widely cultivated in Asia (where it is called yanagi-matsutake).",
    "lookalikes": [
        {
            "name": "Kuehneromyces mutabilis",
            "distinguish": "Also wood-clustered and ringed but rusty-spored and best avoided; Agrocybe has a brown spore print."
        },
        {
            "name": "Galerina marginata (deadly galerina)",
            "distinguish": "Amatoxin-deadly and wood-loving; check the spore print (brown, not rusty) before any ID."
        }
    ],
    "fun_fact": "It is one of the few wild mushrooms successfully farmed at scale outside the usual button/oyster/shiitake trio."
},
{
    "id": "psilocybe-cyanescens",
    "name": "Wavy Cap",
    "scientific_name": "Psilocybe cyanescens",
    "aliases": [
        "cyans",
        "wavy cap"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "wavy"
        ],
        "colors": [
            "brown",
            "caramel",
            "tan"
        ],
        "diameter_cm": [
            1,
            4
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "purple",
            "brown"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "blue"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "purple-brown",
    "habitat": "urban",
    "substrate": "woodchips",
    "ecology": "saprotrophic",
    "season": [
        "autumn",
        "winter"
    ],
    "distribution": "Pacific Northwest (native), introduced to Europe with wood mulch",
    "regions": [
        "europe",
        "north-america"
    ],
    "potency": "high",
    "description": "Contains psilocybin and psilocin and is a controlled hallucinogen in most jurisdictions. Wavy caramel-brown caps with a distinctive wavy margin, growing in dense troops on wood chip mulch in parks and gardens. Bruises deep blue when handled. Listed here for education and harm reduction only -- not recommended or legal in many places.",
    "lookalikes": [
        {
            "name": "Galerina marginata",
            "distinguish": "DEADLY; also grows on wood/mulch but has rusty-brown spores and no blue bruising."
        },
        {
            "name": "Psilocybe azurescens",
            "distinguish": "Even more potent relative with a more pointed cap; similar bluing reaction."
        }
    ],
    "fun_fact": "It has spread widely outside its native Pacific Northwest range by hitchhiking in commercial wood-chip mulch."
},
{
    "id": "psilocybe-azurescens",
    "name": "Flying Saucer Mushroom",
    "scientific_name": "Psilocybe azurescens",
    "aliases": [
        "azzies",
        "flying saucers"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "conical"
        ],
        "colors": [
            "caramel",
            "brown",
            "gold"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "purple",
            "brown"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "blue"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "purple-brown",
    "habitat": "coastal dunes",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "autumn",
        "winter"
    ],
    "distribution": "Pacific coast of Oregon and Washington, USA",
    "regions": [
        "north-america"
    ],
    "potency": "high",
    "description": "Contains one of the highest psilocybin concentrations of any known mushroom, making it a controlled and potent hallucinogen. Caramel-colored, caramel-to-chestnut caps growing in sandy soil among dune grasses and beach wood debris; bruises blue. Listed here for education and harm reduction only -- not recommended or legal in many places.",
    "lookalikes": [
        {
            "name": "Psilocybe cyanescens",
            "distinguish": "Close relative, less potent, prefers wood mulch inland rather than coastal dune sand."
        },
        {
            "name": "Galerina marginata",
            "distinguish": "DEADLY amatoxin-containing lookalike; check for rusty-brown (not purple-brown) spores."
        }
    ],
    "fun_fact": "Its native range is a narrow strip of Pacific coastline, but its spores are so hardy the species has since established in parts of Europe."
},
{
    "id": "psilocybe-mexicana",
    "name": "Mexican Liberty Cap",
    "scientific_name": "Psilocybe mexicana",
    "aliases": [
        "teonanacatl",
        "pajaritos"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "conical",
            "bell"
        ],
        "colors": [
            "brown",
            "tan",
            "cream"
        ],
        "diameter_cm": [
            1,
            3
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "close",
        "colors": [
            "purple",
            "brown"
        ]
    },
    "stem": {
        "colors": [
            "cream",
            "blue"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "purple-brown",
    "habitat": "grassland",
    "substrate": "soil",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Mexico and Central America",
    "regions": [
        "north-america"
    ],
    "potency": "low",
    "description": "Contains psilocybin and psilocin; the species used ceremonially by Mesoamerican cultures under the Nahuatl name teonanacatl (\"flesh of the gods\") and the mushroom Albert Hofmann first isolated psilocybin from. Small, slender, tan-brown caps growing in grassy, disturbed soil at higher elevations. Listed here for education and harm reduction only -- possession is illegal in most countries.",
    "lookalikes": [
        {
            "name": "Panaeolus species",
            "distinguish": "Similar size and habitat; mottled gill color and different spore surface texture under a scope."
        },
        {
            "name": "Conocybe species",
            "distinguish": "Some are deadly amatoxin-containing lookalikes; rusty-brown spore print differs from purple-brown."
        }
    ],
    "fun_fact": "This is the species Swiss chemist Albert Hofmann used in 1958 to first isolate and name psilocybin and psilocin."
},
{
    "id": "psilocybe-tampanensis",
    "name": "Philosopher's Stone",
    "scientific_name": "Psilocybe tampanensis",
    "aliases": [
        "philosopher's stones",
        "magic truffle"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "bell"
        ],
        "colors": [
            "brown",
            "caramel",
            "tan"
        ],
        "diameter_cm": [
            1,
            3
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "close",
        "colors": [
            "purple",
            "brown"
        ]
    },
    "stem": {
        "colors": [
            "cream",
            "blue"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "purple-brown",
    "habitat": "grassland",
    "substrate": "sandy soil",
    "ecology": "saprotrophic",
    "season": [
        "autumn"
    ],
    "distribution": "Originally found near Tampa, Florida, USA; now cultivated worldwide",
    "regions": [
        "global",
        "north-america"
    ],
    "potency": "moderate",
    "description": "Contains psilocybin and psilocin; famous for producing 'magic truffles' (sclerotia) -- hardened underground masses of mycelium that store the same compounds as the mushroom and are sold legally as truffles in some countries (e.g. the Netherlands) even where the mushroom itself is controlled. Listed here for education and harm reduction only.",
    "lookalikes": [
        {
            "name": "Psilocybe mexicana",
            "distinguish": "Close relative and also produces sclerotia; near-identical mushroom stage, distinguished mainly by spore/genetic data."
        }
    ],
    "fun_fact": "Only one wild collection of this species has ever been documented -- nearly all specimens today descend from sclerotia cultivated from that single 1977 Florida find."
},
{
    "id": "psilocybe-caerulescens",
    "name": "Landslide Mushroom",
    "scientific_name": "Psilocybe caerulescens",
    "aliases": [
        "derrumbe",
        "landslide mushroom"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "caramel",
            "orange"
        ],
        "diameter_cm": [
            2,
            6
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "close",
        "colors": [
            "purple",
            "brown"
        ]
    },
    "stem": {
        "colors": [
            "cream",
            "blue"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "purple-brown",
    "habitat": "roadside embankments",
    "substrate": "soil",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Mexico and Central America",
    "regions": [
        "north-america"
    ],
    "potency": "moderate",
    "description": "Contains psilocybin and is another of the traditional 'teonanacatl' mushrooms used ceremonially in Mexico, notably by Mazatec curandera Maria Sabina. Grows on eroded soil of landslides, banks, and roadcuts, bruising blue when handled. Listed here for education and harm reduction only -- not recommended or legal in many places.",
    "lookalikes": [
        {
            "name": "Psilocybe mexicana",
            "distinguish": "Similar habitat and use; smaller stature and slightly different cap coloration."
        },
        {
            "name": "Galerina species",
            "distinguish": "Some are deadly; check for the purple-brown (not rusty) spore print."
        }
    ],
    "fun_fact": "It was one of the sacred mushrooms shown to R. Gordon Wasson by Maria Sabina in the 1950s, sparking Western scientific interest in psilocybin mushrooms."
},
{
    "id": "psilocybe-baeocystis",
    "name": "Bottle Cap",
    "scientific_name": "Psilocybe baeocystis",
    "aliases": [
        "knobby tops",
        "bottle caps"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "bell"
        ],
        "colors": [
            "brown",
            "olive",
            "chestnut"
        ],
        "diameter_cm": [
            1,
            4
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "close",
        "colors": [
            "purple",
            "brown"
        ]
    },
    "stem": {
        "colors": [
            "cream",
            "blue"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "purple-brown",
    "habitat": "forest edge",
    "substrate": "woodchips",
    "ecology": "saprotrophic",
    "season": [
        "autumn"
    ],
    "distribution": "Pacific Northwest, USA",
    "regions": [
        "north-america"
    ],
    "potency": "high",
    "description": "Contains psilocybin, psilocin, and baeocystin, an alkaloid first identified in this species and named after it. Olive-brown, umbonate caps that bruise blue, found on mulch and wood debris. Listed here for education and harm reduction only -- not recommended or legal in many places.",
    "lookalikes": [
        {
            "name": "Psilocybe cyanescens",
            "distinguish": "Overlapping range and habitat; P. cyanescens has a more strongly wavy cap margin."
        },
        {
            "name": "Galerina marginata",
            "distinguish": "DEADLY; check for rusty-brown (not purple-brown) spore print before any ID."
        }
    ],
    "fun_fact": "The minor alkaloid baeocystin was first isolated from this species and takes its name from it."
},
{
    "id": "panaeolus-cyanescens",
    "name": "Blue Meanies",
    "scientific_name": "Panaeolus cyanescens",
    "aliases": [
        "blue meanies",
        "copelandia cyanescens"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "bell"
        ],
        "colors": [
            "gray",
            "cream",
            "white"
        ],
        "diameter_cm": [
            1,
            4
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "close",
        "colors": [
            "gray",
            "black",
            "mottled"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "blue"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "black",
    "habitat": "grassland",
    "substrate": "dung",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Pantropical; also found in warm temperate regions",
    "regions": [
        "africa",
        "asia",
        "oceania",
        "south-america"
    ],
    "potency": "high",
    "description": "Contains high levels of psilocybin and psilocin, among the most potent of the dung-loving hallucinogenic mushrooms, sometimes classified in the genus Copelandia. Pale gray-white cap, mottled black gills, and a black spore print; stains blue readily when bruised. Listed here for education and harm reduction only -- not recommended or legal in many places.",
    "lookalikes": [
        {
            "name": "Panaeolus species (non-psychoactive)",
            "distinguish": "Several close Panaeolus relatives lack psilocybin; microscopy and bruising reaction are needed to tell them apart."
        },
        {
            "name": "Psilocybe cubensis",
            "distinguish": "Also dung-loving and blues, but has a purple-brown spore print rather than black."
        }
    ],
    "fun_fact": "It is considered one of the most potent psilocybin mushrooms by weight, and has historically been classified under the separate genus Copelandia before molecular work folded it back into Panaeolus."
},
{
    "id": "gymnopilus-junonius",
    "name": "Laughing Gym",
    "scientific_name": "Gymnopilus junonius",
    "aliases": [
        "big laughing gym",
        "spectacular rustgill"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "orange",
            "gold",
            "rust"
        ],
        "diameter_cm": [
            5,
            20
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "orange",
            "rust",
            "yellow"
        ]
    },
    "stem": {
        "colors": [
            "yellow",
            "orange"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "rusty-orange",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "autumn"
    ],
    "distribution": "Widespread in temperate regions worldwide",
    "regions": [
        "global"
    ],
    "potency": "low",
    "description": "A large, showy, bright orange mushroom that grows in dense clusters at the base of trees and stumps. Some populations of Gymnopilus contain low, variable levels of psilocybin and have a folk reputation for causing giddy, 'laughing' intoxication if eaten, though potency is unreliable and it also causes gastrointestinal upset. Not recommended for consumption.",
    "lookalikes": [
        {
            "name": "Galerina marginata",
            "distinguish": "DEADLY; smaller and duller than Gymnopilus junonius but shares a rusty spore print and woody habitat."
        },
        {
            "name": "Armillaria mellea (honey mushroom)",
            "distinguish": "Also grows in clusters at tree bases; honey mushroom has a white spore print, not rusty-orange."
        }
    ],
    "fun_fact": "Its common name, 'big laughing gym', comes from old reports of hilarity and altered mood after ingestion, though the psilocybin content varies wildly between collections."
},
{
    "id": "inocybe-erubescens",
    "name": "Deadly Fibrecap",
    "scientific_name": "Inocybe erubescens",
    "aliases": [
        "inosperma erubescens",
        "red-staining inocybe"
    ],
    "edibility": "deadly",
    "cap": {
        "shape": [
            "conical",
            "bell"
        ],
        "colors": [
            "cream",
            "pink",
            "red"
        ],
        "diameter_cm": [
            3,
            8
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "close",
        "colors": [
            "cream",
            "pink",
            "brown"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "pink"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "brown",
    "habitat": "forest",
    "substrate": "soil",
    "ecology": "mycorrhizal",
    "season": [
        "spring",
        "summer"
    ],
    "distribution": "Europe, in calcareous beech and lime woodland",
    "regions": [
        "europe"
    ],
    "description": "A pale, fibrous-capped mushroom that reddens or bruises pinkish-red with age and handling. Contains high levels of muscarine and is one of the most dangerous Inocybe species -- ingestion causes severe muscarinic poisoning (excessive sweating, salivation, blurred vision) that can be fatal without prompt atropine treatment.",
    "lookalikes": [
        {
            "name": "Calocybe gambosa (St. George's mushroom)",
            "distinguish": "Also fruits in spring in similar woodland but has a white spore print and no reddening/pinkish bruising."
        },
        {
            "name": "Other Inocybe species",
            "distinguish": "Most Inocybe species are also toxic to some degree; the whole genus is best avoided entirely."
        }
    ],
    "fun_fact": "Its reddening flesh gives it the alternate name 'red-staining inocybe' and is one of the clues used to separate it from edible spring mushrooms it can be mistaken for.",
    "host_trees": [
        "oak",
        "beech",
        "hardwoods"
    ]
},
{
    "id": "clitocybe-nuda",
    "name": "Wood Blewit",
    "scientific_name": "Clitocybe nuda",
    "aliases": [
        "blewit",
        "lepista nuda"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "purple",
            "lilac",
            "brown"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "purple",
            "lilac"
        ]
    },
    "stem": {
        "colors": [
            "purple",
            "lilac"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "pinkish-cream",
    "habitat": "forest",
    "substrate": "leaf litter",
    "ecology": "saprotrophic",
    "season": [
        "autumn",
        "winter"
    ],
    "distribution": "Widespread in Europe and North America",
    "regions": [
        "europe",
        "north-america"
    ],
    "description": "A striking violet-to-lilac mushroom found in leaf litter and compost piles in autumn. Edible and popular in Europe, but must be well cooked (raw or undercooked specimens can cause gastrointestinal upset) and correctly distinguished from purple Cortinarius species.",
    "lookalikes": [
        {
            "name": "Cortinarius species",
            "distinguish": "Some purple Cortinarius are toxic; Cortinarius has a rusty-brown spore print and a cobweb-like partial veil, unlike the pinkish-cream spores of blewit."
        },
        {
            "name": "Mycena pura",
            "distinguish": "Smaller, thinner, radish-scented purple mushroom, mildly toxic; blewit is much larger and meatier."
        }
    ],
    "fun_fact": "The name 'blewit' comes from its blue-violet coloring, and it was historically often sold in British markets alongside cultivated button mushrooms."
},
{
    "id": "pholiota-squarrosa",
    "name": "Shaggy Scalycap",
    "scientific_name": "Pholiota squarrosa",
    "aliases": [
        "shaggy pholiota"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "bell"
        ],
        "colors": [
            "yellow",
            "tan",
            "brown"
        ],
        "diameter_cm": [
            3,
            12
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "close",
        "colors": [
            "yellow",
            "brown",
            "rust"
        ]
    },
    "stem": {
        "colors": [
            "yellow",
            "brown"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "brown",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "autumn"
    ],
    "distribution": "Widespread in temperate Northern Hemisphere",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "Densely shaggy, upturned scales cover the yellow-brown cap and stem of this dense, clustering wood-rotter. Once considered edible, it is now regarded as poisonous by many authorities, especially in combination with alcohol, and causes gastrointestinal upset.",
    "lookalikes": [
        {
            "name": "Armillaria mellea (honey mushroom)",
            "distinguish": "Also grows in dense clusters at tree bases; honey mushroom lacks the shaggy upturned scales and has a white spore print."
        },
        {
            "name": "Pholiota species (edible)",
            "distinguish": "Other Pholiota can be edible but require careful microscopy; best avoided as a genus for beginners."
        }
    ],
    "fun_fact": "Its rough, shaggy cap scales resemble roof shingles and give the whole genus the common name 'scalycap'."
},
{
    "id": "mycena-haematopus",
    "name": "Bleeding Fairy Helmet",
    "scientific_name": "Mycena haematopus",
    "aliases": [
        "bleeding mycena",
        "burgundydrop bonnet"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "conical",
            "bell"
        ],
        "colors": [
            "red",
            "brown",
            "pink"
        ],
        "diameter_cm": [
            1,
            3
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "close",
        "colors": [
            "pink",
            "white"
        ]
    },
    "stem": {
        "colors": [
            "red",
            "brown"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Widespread in Northern Hemisphere",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "A small, delicate reddish-brown mushroom found in clusters on rotting hardwood logs. Named for the dark red-purple latex ('blood') that oozes when the stem is cut or broken. Too small and insubstantial to be worth eating.",
    "lookalikes": [
        {
            "name": "Mycena sanguinolenta",
            "distinguish": "Also bleeds red latex but is smaller and grows on needle litter rather than wood."
        },
        {
            "name": "Other Mycena species",
            "distinguish": "Many small Mycena look similar; the bleeding reaction when cut is the key diagnostic feature."
        }
    ],
    "fun_fact": "The red 'blood' it exudes is a defining field character shared by only a handful of the hundreds of Mycena species."
},
{
    "id": "coprinellus-micaceus",
    "name": "Mica Cap",
    "scientific_name": "Coprinellus micaceus",
    "aliases": [
        "glistening inkcap",
        "mica inkcap"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "conical",
            "bell"
        ],
        "colors": [
            "tan",
            "brown",
            "orange"
        ],
        "diameter_cm": [
            2,
            5
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "cream",
            "brown",
            "black"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "black",
    "habitat": "urban",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "spring",
        "summer",
        "autumn"
    ],
    "distribution": "Worldwide, common in cities and gardens",
    "regions": [
        "global"
    ],
    "description": "A common, tightly clustered mushroom that grows explosively from buried wood and stumps, often right through pavement cracks. Named for the glistening mica-like granules that dust the young cap. Edible when young and fresh, but like other inkcaps it dissolves into black liquid ('deliquesces') within hours as it ages.",
    "lookalikes": [
        {
            "name": "Coprinus comatus (shaggy mane)",
            "distinguish": "Much larger, shaggy white cylindrical cap; mica cap is smaller and tan-brown."
        },
        {
            "name": "Coprinopsis atramentaria (tippler's bane)",
            "distinguish": "Similar clustering habit but causes severe reaction with alcohol; mica cap does not have this effect."
        }
    ],
    "fun_fact": "Its glistening cap surface, caused by tiny mineral-like veil remnants, dissolves with the first rain or touch, giving the species its name."
},
{
    "id": "xerula-radicata",
    "name": "Rooting Shank",
    "scientific_name": "Xerula radicata",
    "aliases": [
        "oudemansiella radicata",
        "rooted collybia"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan",
            "olive"
        ],
        "diameter_cm": [
            3,
            8
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "distant",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "brown"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "buried wood",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Widespread in Europe and North America",
    "regions": [
        "europe",
        "north-america"
    ],
    "description": "A slender mushroom with a wrinkled, greasy brown cap and a long, deeply rooting stem that tapers underground to buried wood or roots -- the root can be as long as the visible mushroom itself. Edible but thin-fleshed and not highly regarded.",
    "lookalikes": [
        {
            "name": "Xerula furfuracea",
            "distinguish": "Very similar rooting species with a slightly scurfy stem; distinguishing them reliably needs microscopy."
        },
        {
            "name": "Armillaria species",
            "distinguish": "Also wood-associated but grow in dense clusters without a single deep taproot-like base."
        }
    ],
    "fun_fact": "Digging up the entire rooting stem intact can require excavating 10+ cm of soil to reach the buried wood it's attached to."
},
{
    "id": "agaricus-augustus",
    "name": "The Prince",
    "scientific_name": "Agaricus augustus",
    "aliases": [
        "the prince"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "gold",
            "tan"
        ],
        "diameter_cm": [
            10,
            25
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "pink",
            "brown"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "brown",
    "habitat": "forest edge",
    "substrate": "soil",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Widespread in Europe and North America",
    "regions": [
        "europe",
        "north-america"
    ],
    "description": "A large, robust Agaricus with a golden-brown, scaly cap and a pleasant almond-like smell. One of the most prized wild Agaricus species for the table, with firm flesh and rich flavor superior to the common button mushroom.",
    "lookalikes": [
        {
            "name": "Agaricus xanthodermus (yellow stainer)",
            "distinguish": "Toxic lookalike that stains bright chrome-yellow at the stem base and smells of ink/phenol rather than almond."
        },
        {
            "name": "Amanita species",
            "distinguish": "Always check for free gills, a ring, and a brown spore print (not white) to rule out deadly Amanita."
        }
    ],
    "fun_fact": "Its pleasant almond or marzipan scent is one of the most reliable field clues that separate it from its poisonous, chemical-smelling relative the yellow stainer."
},
{
    "id": "boletus-luridiformis",
    "name": "Scarletina Bolete",
    "scientific_name": "Boletus luridiformis",
    "aliases": [
        "neoboletus erythropus",
        "dotted stem bolete"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex"
        ],
        "colors": [
            "brown",
            "olive",
            "orange"
        ],
        "diameter_cm": [
            6,
            20
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "close",
        "colors": [
            "orange",
            "red"
        ]
    },
    "stem": {
        "colors": [
            "yellow",
            "red"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "olive-brown",
    "habitat": "forest",
    "substrate": "soil",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Europe, in both coniferous and broadleaf woodland",
    "regions": [
        "europe"
    ],
    "description": "A stout bolete with an olive-brown cap, orange-red pores, and a yellow stem covered in small red dots. All cut or bruised surfaces instantly turn dark blue. Edible and popular once cooked, but must never be eaten raw -- it causes gastrointestinal upset uncooked.",
    "lookalikes": [
        {
            "name": "Boletus satanas (Satan's bolete)",
            "distinguish": "Also blues and has red pores but has a pale, whitish-gray cap rather than olive-brown, and is toxic."
        },
        {
            "name": "Boletus edulis (porcini)",
            "distinguish": "Does not blue when cut and has white-to-yellow pores rather than orange-red."
        }
    ],
    "fun_fact": "The instant, dramatic blue-black bruising of its flesh is one of the fastest color-change reactions of any bolete.",
    "host_trees": [
        "oak",
        "birch",
        "beech",
        "spruce"
    ]
},
{
    "id": "amanita-pantherina",
    "name": "Panther Cap",
    "scientific_name": "Amanita pantherina",
    "aliases": [
        "panther amanita"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            5,
            12
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "close",
        "colors": [
            "white"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": True,
        "volva": True
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "soil",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Europe, temperate Asia",
    "regions": [
        "asia",
        "europe"
    ],
    "description": "A brown-capped Amanita covered in small white warts, closely related to fly agaric and sharing its ibotenic acid/muscimol toxin profile. Causes serious neurotoxic poisoning -- confusion, delirium, and potential coma -- and has caused fatalities, especially when confused with edible brown-capped mushrooms.",
    "lookalikes": [
        {
            "name": "Amanita muscaria (fly agaric)",
            "distinguish": "Usually red or orange-capped rather than brown, though pale forms overlap; both share ibotenic acid toxicity."
        },
        {
            "name": "Amanita rubescens (blusher)",
            "distinguish": "Edible when cooked; flesh reddens/blushes when cut, unlike panther cap, and has a less prominent basal cup."
        }
    ],
    "fun_fact": "Despite the danger, its neurotoxins produce a distinctly different, more sedative intoxication than psilocybin mushrooms and it has a long history of recreational misuse in parts of Europe.",
    "host_trees": [
        "oak",
        "pine",
        "birch",
        "beech",
        "spruce"
    ]
},
{
    "id": "cortinarius-violaceus",
    "name": "Violet Webcap",
    "scientific_name": "Cortinarius violaceus",
    "aliases": [
        "violet cort"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex"
        ],
        "colors": [
            "purple",
            "violet"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "distant",
        "colors": [
            "purple",
            "rust"
        ]
    },
    "stem": {
        "colors": [
            "purple"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "rusty-brown",
    "habitat": "forest",
    "substrate": "soil",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere conifer and birch forests",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "A strikingly deep violet-purple mushroom covered in fine velvety scales, from cap to gills to stem. Technically edible and non-toxic, but its beauty and slow growth mean it is rarely collected for the table and is better appreciated in the woods.",
    "lookalikes": [
        {
            "name": "Cortinarius rubellus (deadly webcap)",
            "distinguish": "DEADLY; orange-brown rather than violet, and causes fatal kidney failure -- always double-check any purple Cortinarius under this genus's broad toxic reputation."
        },
        {
            "name": "Lepista nuda (wood blewit)",
            "distinguish": "Also purple but has a pinkish-cream (not rusty-brown) spore print and lacks the cobweb-like cortina veil."
        }
    ],
    "fun_fact": "Its intense violet color comes from pigments so striking that entire mushroom-hunting trips have been organized around finding it, even though it's rarely eaten.",
    "host_trees": [
        "birch",
        "beech",
        "hardwoods",
        "conifers"
    ]
},
{
    "id": "russula-virescens",
    "name": "Green-Cracking Russula",
    "scientific_name": "Russula virescens",
    "aliases": [
        "quilted green russula",
        "green brittlegill"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "green"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "close",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "soil",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Europe, North America, Asia",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "A distinctive mottled green Russula with a cracked, quilted-looking cap surface, easy to identify among the notoriously difficult Russula genus. One of the few Russulas widely considered a choice, safe edible.",
    "lookalikes": [
        {
            "name": "Amanita phalloides (death cap)",
            "distinguish": "DEADLY; can appear greenish but has free gills, a ring, and a volva at the base, none of which Russula virescens has."
        },
        {
            "name": "Other green Russula species",
            "distinguish": "Some greenish Russulas are mildly toxic; the cracked, patchwork cap texture is the key ID feature for this species."
        }
    ],
    "fun_fact": "Its cracked, jigsaw-puzzle cap pattern is unique enough among green mushrooms that it helps rule out confusion with the deadly death cap, which has a smooth cap.",
    "host_trees": [
        "oak",
        "beech",
        "hardwoods"
    ]
},
{
    "id": "polyporus-squamosus",
    "name": "Dryad's Saddle",
    "scientific_name": "Polyporus squamosus",
    "aliases": [
        "pheasant back mushroom",
        "cerioporus squamosus"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "fan",
            "flat"
        ],
        "colors": [
            "tan",
            "brown",
            "cream"
        ],
        "diameter_cm": [
            10,
            40
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "close",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "brown",
            "black"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "spring",
        "summer"
    ],
    "distribution": "Widespread in Northern Hemisphere",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "A large shelf-forming polypore with tan feather-like scales resembling a pheasant's back, and a smell often compared to watermelon rind. Edible when young and tender, becoming tough and woody with age; best sliced thin and cooked.",
    "lookalikes": [
        {
            "name": "Polyporus tuberaster",
            "distinguish": "Similar scaly bracket but smaller and grows from a hard underground sclerotium; overall much less common."
        },
        {
            "name": "Cerioporus mori",
            "distinguish": "Similar honeycombed cap texture; typically smaller pore size distinguishes it under magnification."
        }
    ],
    "fun_fact": "Its common name 'pheasant back' comes from the feathered, scaly pattern on its cap, which closely resembles pheasant plumage."
},
{
    "id": "lycoperdon-pyriforme",
    "name": "Pear-Shaped Puffball",
    "scientific_name": "Lycoperdon pyriforme",
    "aliases": [
        "apioperdon pyriforme",
        "stump puffball"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "round"
        ],
        "colors": [
            "white",
            "tan",
            "brown"
        ],
        "diameter_cm": [
            1,
            4
        ]
    },
    "gills": {
        "attachment": "none",
        "spacing": "none",
        "colors": []
    },
    "stem": {
        "colors": [
            "white",
            "tan"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "olive-brown",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn",
        "winter"
    ],
    "distribution": "Worldwide on rotting wood",
    "regions": [
        "global"
    ],
    "description": "A small, pear-shaped puffball that grows in large clustered troops directly on decaying logs and stumps -- the only common puffball that fruits on wood rather than soil. Edible while the internal flesh is still pure white and firm throughout.",
    "lookalikes": [
        {
            "name": "Scleroderma citrinum (common earthball)",
            "distinguish": "Toxic; earthball has a thick, tough rind and dark purple-black spore mass, unlike the thin skin and pale flesh of pear puffball."
        },
        {
            "name": "Young Amanita eggs",
            "distinguish": "DEADLY if mistaken; always slice puffballs in half to confirm uniform white flesh with no mushroom outline inside."
        }
    ],
    "fun_fact": "It is the only widespread puffball species that grows specifically on wood rather than in soil, making substrate alone a useful first clue to its identity."
},
{
    "id": "tremella-mesenterica",
    "name": "Witch's Butter",
    "scientific_name": "Tremella mesenterica",
    "aliases": [
        "yellow brain",
        "golden jelly fungus"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "irregular"
        ],
        "colors": [
            "yellow",
            "orange"
        ],
        "diameter_cm": [
            2,
            8
        ]
    },
    "gills": {
        "attachment": "none",
        "spacing": "none",
        "colors": []
    },
    "stem": {
        "colors": [],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "parasitic",
    "season": [
        "autumn",
        "winter",
        "spring"
    ],
    "distribution": "Worldwide on hardwood branches",
    "regions": [
        "global"
    ],
    "description": "A brain-like, gelatinous yellow-orange fungus that swells up plump and jelly-like after rain and shrivels to a hard orange flake in dry weather. It is actually a mycoparasite, feeding on other wood-decay fungi within the branch rather than the wood itself. Edible but flavorless, used mainly for texture in soups.",
    "lookalikes": [
        {
            "name": "Dacrymyces chrysospermus (orange jelly)",
            "distinguish": "Similar orange gelatinous blob on conifer wood rather than hardwood; smaller and firmer overall."
        },
        {
            "name": "Tremella aurantia",
            "distinguish": "Nearly identical yellow jelly fungus that specifically parasitizes Stereum hirsutum rather than other Tremella hosts."
        }
    ],
    "fun_fact": "It isn't decomposing the wood it grows on at all -- it's actually parasitizing other crust fungi living inside the branch, making it a fungus that eats fungus."
},
{
    "id": "agaricus-silvicola",
    "name": "Wood Mushroom",
    "scientific_name": "Agaricus silvicola",
    "aliases": [
        "silvicola",
        "alder wood mushroom"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "white",
            "cream",
            "tan"
        ],
        "diameter_cm": [
            5,
            12
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "pink",
            "brown",
            "chocolate"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "brown",
    "habitat": "forest",
    "substrate": "litter",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere woodlands",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "A pale, mild woodland Agaricus with a smooth cream cap and pink-then-chocolate gills. A good edible, milder than the shop button mushroom, but only foragers who can rule out the yellow-staining toxic lookalikes.",
    "lookalikes": [
        {
            "name": "Agaricus xanthodermus (yellow stainer)",
            "distinguish": "Bruises bright yellow at the base and smells of phenol/ink; poisonous -- the key danger to exclude."
        },
        {
            "name": "Agaricus arvensis (horse mushroom)",
            "distinguish": "Larger, grows in grassland rather than woods; also edible."
        }
    ],
    "fun_fact": "Closely related to the cultivated button mushroom but picked from the forest floor."
},
{
    "id": "agaricus-subrufescens",
    "name": "Almond Mushroom",
    "scientific_name": "Agaricus subrufescens",
    "aliases": [
        "almond portobello",
        "agaricus blazei",
        "himematsutake"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "white",
            "pink",
            "brown"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "brown",
    "habitat": "cultivated",
    "substrate": "soil",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Cultivated worldwide; native to Brazil/USA",
    "regions": [
        "global"
    ],
    "description": "A meaty, almond-scented Agaricus grown commercially for both eating and traditional medicine (popular in Brazil and Japan as 'Himematsutake'). Mild, nutty, and a reliable choice edible.",
    "lookalikes": [
        {
            "name": "Agaricus bisporus (button/portobello)",
            "distinguish": "Nearly identical cultivated cousin; both edible."
        },
        {
            "name": "Agaricus xanthodermus (yellow stainer)",
            "distinguish": "Wild toxic double that bruises yellow and smells of phenol."
        }
    ],
    "fun_fact": "Sold as a supplement more often than it is cooked, thanks to its medicinal reputation."
},
{
    "id": "bisporella-citrina",
    "name": "Lemon Disco",
    "scientific_name": "Bisporella citrina",
    "aliases": [
        "citron disco",
        "yellow fairy cups"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "cup",
            "sessile"
        ],
        "colors": [
            "yellow",
            "lemon"
        ],
        "diameter_cm": [
            0,
            1
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn",
        "winter"
    ],
    "distribution": "Worldwide on hardwood",
    "regions": [
        "global"
    ],
    "description": "Tiny brilliant-yellow cups that clamp onto decaying hardwood like little dropped lemons. Far too small to be worth eating, but unmistakable and a favourite of macro photographers.",
    "lookalikes": [
        {
            "name": "Other yellow Discomycetes (e.g. Octospora)",
            "distinguish": "Similar tiny cups; identification to species needs a microscope."
        }
    ],
    "fun_fact": "The 'disco' name is literal -- these are little saucers of pure lemon yellow."
},
{
    "id": "calocybe-carnea",
    "name": "Pinkfairing",
    "scientific_name": "Calocybe carnea",
    "aliases": [
        "pink clitocybe",
        "meadow puff"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "pink",
            "lilac"
        ],
        "diameter_cm": [
            2,
            6
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "pink",
            "white"
        ]
    },
    "stem": {
        "colors": [
            "pink",
            "white"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "grassland",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "spring",
        "summer",
        "autumn"
    ],
    "distribution": "Europe, North America, Asia",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "A small pink-capped meadow mushroom with white (not pink) spores -- the white spore print is what separates it from the deadly pink-gilled Entoloma lookalikes.",
    "lookalikes": [
        {
            "name": "Entoloma species (pinkgill)",
            "distinguish": "Look almost identical but have PINK spores and several are deadly; always check the print."
        },
        {
            "name": "Clitocybe nuda (wood blewit)",
            "distinguish": "Larger, lilac all over, woodland not meadow; edible."
        }
    ],
    "fun_fact": "Its pink cap with a clean white spore drop is the safest quick tell against poisonous pinkgills."
},
{
    "id": "chlorophyllum-rhacodes",
    "name": "Shaggy Parasol",
    "scientific_name": "Chlorophyllum rhacodes",
    "aliases": [
        "razorstrop fungus",
        "lepiota rhacodes"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat",
            "umbonate"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "brown",
            "white"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "cream",
    "habitat": "grassland",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Europe, Asia, North America, Australia",
    "regions": [
        "europe",
        "asia",
        "north-america",
        "oceania"
    ],
    "description": "A shaggy brown parasol whose flesh turns orange-red where cut. Excellent eating for most people, but it can cause stomach upset in a sensitive minority -- try a small amount first.",
    "lookalikes": [
        {
            "name": "Chlorophyllum molybdites (green-spored parasol)",
            "distinguish": "DEADLY double with green spore print; same shaggy look -- never eat a parasol without checking spores."
        },
        {
            "name": "Macrolepiota procera (parasol)",
            "distinguish": "Larger, scaly stem with a snake-skin pattern; edible."
        }
    ],
    "fun_fact": "The instant orange blush when you slice it is the species' party trick."
},
{
    "id": "clitocybe-geotropa",
    "name": "Trooping Funnel",
    "scientific_name": "Clitocybe geotropa",
    "aliases": [
        "monks-head",
        "big funnel"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "funnel",
            "convex"
        ],
        "colors": [
            "buff",
            "tan",
            "cream"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "crowded",
        "colors": [
            "cream",
            "white"
        ]
    },
    "stem": {
        "colors": [
            "buff",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "cream",
    "habitat": "grassland",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "late summer",
        "autumn"
    ],
    "distribution": "Europe, North America, Asia",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "A large buff funnel that fruits in big arcs and fairy rings. Edible and good, but the genus holds some deadly small white funnels, so only experienced foragers should pick it.",
    "lookalikes": [
        {
            "name": "Clitocybe dealbata (ivory funnel)",
            "distinguish": "Smaller, deadly white funnel; the dangerous near-twin to avoid."
        },
        {
            "name": "Infundibulicybe gibba",
            "distinguish": "Similar grey funnel but smaller; edible."
        }
    ],
    "fun_fact": "A single troop can stretch metres across a field in a perfect arc."
},
{
    "id": "collybia-dryophila",
    "name": "Russet Toughshank",
    "scientific_name": "Collybia dryophila",
    "aliases": [
        "woodland toughshank",
        "oak-loving collybia"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "tan",
            "brown",
            "red-brown"
        ],
        "diameter_cm": [
            2,
            6
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "brown",
            "tan"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "litter",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Widespread in Northern Hemisphere",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "One of the commonest little brown mushrooms on the forest floor: a tan flexible cap on a tough stem. Technically edible but insubstantial; mainly useful as a 'this is a typical LBM' reference.",
    "lookalikes": [
        {
            "name": "Galerina marginata (deadly galerina)",
            "distinguish": "Grows on wood with a ring and brown spores; deadly -- never assume a small brown mushroom is safe."
        },
        {
            "name": "Marasmius oreades (fairy ring)",
            "distinguish": "Firmer, grows in rings in grass; edible."
        }
    ],
    "fun_fact": "'LBM' (little brown mushroom) is a mycologist's shorthand for this whole confusing crowd."
},
{
    "id": "coprinopsis-atramentaria",
    "name": "Common Inkcap",
    "scientific_name": "Coprinopsis atramentaria",
    "aliases": [
        "alcohol inkcap",
        "tippler's bane"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "oval",
            "bell"
        ],
        "colors": [
            "grey",
            "brown",
            "grey-brown"
        ],
        "diameter_cm": [
            3,
            7
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "grey",
            "black"
        ]
    },
    "stem": {
        "colors": [
            "grey",
            "white"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "black",
    "habitat": "urban",
    "substrate": "woodchip",
    "ecology": "saprotrophic",
    "season": [
        "spring",
        "summer",
        "autumn"
    ],
    "distribution": "Worldwide in disturbed ground",
    "regions": [
        "global"
    ],
    "description": "A grey capped inkcap that self-digests into black ink from the edge inward. The flesh is edible on its own but contains coprine, which blocks alcohol metabolism -- drinking even hours later causes a violent disulfiram-like poisoning.",
    "lookalikes": [
        {
            "name": "Coprinus comatus (shaggy mane)",
            "distinguish": "Edible, shaggier white cap; the safe cousin and a choice spring food."
        },
        {
            "name": "Coprinellus micaceus (mica cap)",
            "distinguish": "Tiny glittery brown caps on wood; edible but insubstantial."
        }
    ],
    "fun_fact": "Old name 'tippler's bane' -- it was used to keep alcoholics from drinking."
},
{
    "id": "crepidotus-mollis",
    "name": "Soft Slipper Toadstool",
    "scientific_name": "Crepidotus mollis",
    "aliases": [
        "peeling oysterling",
        "mollis"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "fan",
            "shell",
            "sessile"
        ],
        "colors": [
            "cream",
            "tan",
            "brown"
        ],
        "diameter_cm": [
            2,
            6
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "cream",
            "tan"
        ]
    },
    "stem": {
        "colors": [],
        "ring": False,
        "volva": False
    },
    "spore_print": "rusty-brown",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Worldwide on hardwood",
    "regions": [
        "global"
    ],
    "description": "A stemless, fan-shaped bracket that lies flat on dead branches with rusty-brown gills underneath. Too thin and tough to eat; notable as a bracket-form gilled fungus.",
    "lookalikes": [
        {
            "name": "Pleurotus ostreatus (oyster)",
            "distinguish": "Edible oyster has WHITE spores and a thicker, meatier body."
        },
        {
            "name": "Trametes versicolor (turkey tail)",
            "distinguish": "Has pores, not gills, and is inedible."
        }
    ],
    "fun_fact": "It peels off wood like a soft little slipper -- hence the name."
},
{
    "id": "daedalea-quercina",
    "name": "Oak Mazegill",
    "scientific_name": "Daedalea quercina",
    "aliases": [
        "maze gill",
        "oak daedalea"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "shelf",
            "kidney"
        ],
        "colors": [
            "brown",
            "tan",
            "grey"
        ],
        "diameter_cm": [
            5,
            20
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "crowded",
        "colors": [
            "white",
            "tan",
            "brown"
        ]
    },
    "stem": {
        "colors": [],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "year-round"
    ],
    "distribution": "Northern Hemisphere on oak",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "A tough grey-brown shelf on oak whose pores are stretched into maze-like labyrinthines instead of neat tubes. A classic wood-decay fungus; far too hard to eat.",
    "lookalikes": [
        {
            "name": "Daedaleopsis confragosa",
            "distinguish": "Similar maze pores on non-oak hardwoods; also inedible."
        },
        {
            "name": "Trametes (bracket polypores)",
            "distinguish": "Round pores rather than a maze."
        }
    ],
    "fun_fact": "The maze pattern is where 'Daedalus' (the labyrinth builder of myth) lends the name."
},
{
    "id": "dacryopinax-spathularia",
    "name": "Spoon Jelly",
    "scientific_name": "Dacryopinax spathularia",
    "aliases": [
        "yellow fans",
        "spatula jelly"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "lobed",
            "jelly",
            "spatula"
        ],
        "colors": [
            "yellow",
            "orange"
        ],
        "diameter_cm": [
            1,
            4
        ]
    },
    "gills": {
        "attachment": "none",
        "spacing": "none",
        "colors": []
    },
    "stem": {
        "colors": [],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "parasitic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Worldwide in tropics and warm temperate",
    "regions": [
        "global"
    ],
    "description": "A small translucent yellow jelly fungus shaped like a tiny spatula or fan, found glued to dead wood. Edible but insubstantial; it's a mycoparasite that feeds on other fungi in the wood.",
    "lookalikes": [
        {
            "name": "Tremella fuciformis (snow fungus)",
            "distinguish": "White ruffled jelly; edible and cultivated."
        },
        {
            "name": "Dacrymyces (orange jelly)",
            "distinguish": "Brighter orange blobby jelly on conifer wood."
        }
    ],
    "fun_fact": "It shrivels to nothing in dry weather and plumps back up after rain."
},
{
    "id": "exidia-glandulosa",
    "name": "Witches' Butter",
    "scientific_name": "Exidia glandulosa",
    "aliases": [
        "black jelly",
        "jet ear",
        "black witch's butter"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "lobed",
            "jelly",
            "brain-like"
        ],
        "colors": [
            "black",
            "dark brown"
        ],
        "diameter_cm": [
            2,
            8
        ]
    },
    "gills": {
        "attachment": "none",
        "spacing": "none",
        "colors": []
    },
    "stem": {
        "colors": [],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "parasitic",
    "season": [
        "autumn",
        "winter"
    ],
    "distribution": "Worldwide on hardwood",
    "regions": [
        "global"
    ],
    "description": "A shiny black, rubbery jelly that bulges out of dead branches like cooled tar. Edible but tasteless; it's a mycoparasite on other wood-decay fungi and famously revives from bone-dry to plump after a single rain.",
    "lookalikes": [
        {
            "name": "Auricularia auricula-judae (wood ear)",
            "distinguish": "Brown ear-shaped jelly; edible and cultivated."
        },
        {
            "name": "Exidia nigricans",
            "distinguish": "Nearly identical smooth black jelly; lumped with this species by many."
        }
    ],
    "fun_fact": "The 'witches' butter' name comes from the old belief it was smeared on doors by witches."
},
{
    "id": "hypholoma-capnoides",
    "name": "Conifer Tuft",
    "scientific_name": "Hypholoma capnoides",
    "aliases": [
        "smoky tuft",
        "capnoides"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "yellow",
            "brown",
            "yellow-brown"
        ],
        "diameter_cm": [
            2,
            6
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "lilac",
            "grey",
            "grey-brown"
        ]
    },
    "stem": {
        "colors": [
            "yellow",
            "brown"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "purple-brown",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere conifer forests",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "A sulphur-free cluster mushroom on conifer stumps, with smoky lilac-grey gills and a purple-brown spore print. A safe, choice edible and the edible sibling of the poisonous sulfur tuft.",
    "lookalikes": [
        {
            "name": "Hypholoma fasciculare (sulfur tuft)",
            "distinguish": "DEADLY; identical clumps but with bright YELLOW gills and a bitter taste."
        },
        {
            "name": "Galerina marginata (deadly galerina)",
            "distinguish": "Brown gills and a ring; deadly."
        }
    ],
    "fun_fact": "If the gills are grey-lilac not yellow, you've likely got the safe one -- but verify the spore print."
},
{
    "id": "ischnoderma-resinosum",
    "name": "Resinous Polypore",
    "scientific_name": "Ischnoderma resinosum",
    "aliases": [
        "late-fall polypore",
        "resinous polyporus"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "shelf",
            "kidney"
        ],
        "colors": [
            "brown",
            "tan",
            "grey-brown"
        ],
        "diameter_cm": [
            5,
            20
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream",
            "brown"
        ]
    },
    "stem": {
        "colors": [],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "late summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere hardwoods",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "A velvety brown shelf that oozes clear resinous droplets when young, ageing to a black crusty conk. Inedible and woody, but a striking late-season bracket.",
    "lookalikes": [
        {
            "name": "Ganoderma lucidum (reishi)",
            "distinguish": "Lacquered red-brown shelf; also inedible but medicinal."
        },
        {
            "name": "Fomes fomentarius (hoof fungus)",
            "distinguish": "Grey hoof shape, no resin droplets."
        }
    ],
    "fun_fact": "The sticky droplets on young caps are where 'resinous' comes from."
},
{
    "id": "laccaria-amethystina",
    "name": "Amethyst Deceiver",
    "scientific_name": "Laccaria amethystina",
    "aliases": [
        "lilac laccaria",
        "amethyst laccaria"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat",
            "umbilicate"
        ],
        "colors": [
            "lilac",
            "violet",
            "purple"
        ],
        "diameter_cm": [
            1,
            6
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "distant",
        "colors": [
            "lilac",
            "violet"
        ]
    },
    "stem": {
        "colors": [
            "lilac",
            "violet"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "litter",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "An all-lilac mushroom that fades toward brown as it dries or ages, which is why it 'deceives' on identification. Edible but small and insubstantial; white spores confirm the ID.",
    "lookalikes": [
        {
            "name": "Laccaria laccata (deceiver)",
            "distinguish": "Same shape but tan/red, not lilac."
        },
        {
            "name": "Clitocybe nuda (wood blewit)",
            "distinguish": "Larger lilac mushroom in leaf litter; edible."
        }
    ],
    "fun_fact": "Its colour bleaches out in dry weather, fooling novice collectors -- hence 'deceiver'.",
    "host_trees": [
        "oak",
        "birch",
        "beech",
        "hardwoods"
    ]
},
{
    "id": "laccaria-laccata",
    "name": "Deceiver",
    "scientific_name": "Laccaria laccata",
    "aliases": [
        "tawny laccaria",
        "reddish laccaria"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat",
            "umbilicate"
        ],
        "colors": [
            "tan",
            "red-brown",
            "orange-brown"
        ],
        "diameter_cm": [
            1,
            6
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "distant",
        "colors": [
            "tan",
            "pinkish",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "tan",
            "red-brown"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "litter",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn",
        "winter"
    ],
    "distribution": "Widespread, nearly worldwide",
    "regions": [
        "global"
    ],
    "description": "An extremely variable little tan-to-reddish cap whose shape and colour shift with weather -- the original 'deceiver'. Edible but tiny; white spores and distant gills are the reliable ID marks.",
    "lookalikes": [
        {
            "name": "Laccaria amethystina",
            "distinguish": "Lilac version of the same genus."
        },
        {
            "name": "Inocybe species",
            "distinguish": "Some small brown Inocybe are deadly; check spores and habitat."
        }
    ],
    "fun_fact": "No two seem to look alike, which is the whole point of the name.",
    "host_trees": [
        "oak",
        "pine",
        "birch",
        "hardwoods",
        "conifers"
    ]
},
{
    "id": "lactarius-quietus",
    "name": "Oak Milkcap",
    "scientific_name": "Lactarius quietus",
    "aliases": [
        "truffle milkcap",
        "oak lactarius"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "flat",
            "convex",
            "umbilicate"
        ],
        "colors": [
            "red-brown",
            "chestnut",
            "dark brown"
        ],
        "diameter_cm": [
            4,
            10
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "crowded",
        "colors": [
            "cream",
            "tan"
        ]
    },
    "stem": {
        "colors": [
            "red-brown",
            "tan"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "cream",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Europe, introduced in North America",
    "regions": [
        "europe",
        "north-america"
    ],
    "description": "A dry, concentric-zoned brown milkcap under oaks that smells strongly of tainted truffles or latex when crushed. Edible but mediocre and slightly acrid; the truffle-like scent is the giveaway.",
    "lookalikes": [
        {
            "name": "Lactarius deliciosus (saffron milkcap)",
            "distinguish": "Orange with carrot-orange latex; choice edible."
        },
        {
            "name": "Lactarius piperatus (peppery milkcap)",
            "distinguish": "White, fierce hot taste; edible but needs treatment."
        }
    ],
    "fun_fact": "The odd 'truffle' perfume is why Europeans once called it the truffle milkcap.",
    "host_trees": [
        "oak"
    ]
},
{
    "id": "leucoagaricus-leucothites",
    "name": "Smooth Parasol",
    "scientific_name": "Leucoagaricus leucothites",
    "aliases": [
        "white parasol",
        "smooth lepiota"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat",
            "umbonate"
        ],
        "colors": [
            "white",
            "cream"
        ],
        "diameter_cm": [
            4,
            12
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "white",
            "pink",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "grassland",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Worldwide in grassy/disturbed areas",
    "regions": [
        "global"
    ],
    "description": "A clean white parasol with a movable ring and white (not green) spores. A good edible, but it must be separated from deadly Amanitas, which differ by having a cup (volva) at the base.",
    "lookalikes": [
        {
            "name": "Amanita phalloides (death cap)",
            "distinguish": "DEADLY; has a volva cup at the base and a different stem ring -- never eat a white parasol without checking the base."
        },
        {
            "name": "Macrolepiota procera (parasol)",
            "distinguish": "Larger, scaly stem; edible."
        }
    ],
    "fun_fact": "White-spored parasols are the safe ones; green- or dark-spored parasols are the killers."
},
{
    "id": "macrolepiota-excoriata",
    "name": "Small Parasol",
    "scientific_name": "Macrolepiota excoriata",
    "aliases": [
        "meadow parasol",
        "little parasol"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat",
            "umbonate"
        ],
        "colors": [
            "buff",
            "tan",
            "cream"
        ],
        "diameter_cm": [
            4,
            10
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "tan"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "grassland",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Europe, North America, Asia",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "A miniature version of the giant parasol: a scaly buff cap with a snake-skin patterned stem and a movable ring. A choice edible from meadows, smaller and less likely to be confused with toxic species than its big relative.",
    "lookalikes": [
        {
            "name": "Macrolepiota procera (parasol)",
            "distinguish": "Same but much larger; both edible."
        },
        {
            "name": "Chlorophyllum molybdites (green-spored parasol)",
            "distinguish": "DEADLY; green spores, woodland/lawn edges."
        }
    ],
    "fun_fact": "If the parasol fits in your palm, this is usually the one."
},
{
    "id": "marasmius-scorodonius",
    "name": "Garlic Parachute",
    "scientific_name": "Marasmius scorodonius",
    "aliases": [
        "garlic mushroom",
        "onus"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat",
            "umbilicate"
        ],
        "colors": [
            "red-brown",
            "tan",
            "orange-brown"
        ],
        "diameter_cm": [
            1,
            3
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "distant",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "red-brown",
            "brown"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "litter",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "A tiny parachute-shaped mushroom that smells and tastes strongly of garlic. Too small to be a meal but dried and crumbled as a seasoning; the scent survives drying.",
    "lookalikes": [
        {
            "name": "Marasmius oreades (fairy ring)",
            "distinguish": "Bigger, grows in grass rings, faintly mealy not garlicky; edible."
        },
        {
            "name": "Mycena species",
            "distinguish": "Many small Mycena lack the garlic smell and some are toxic."
        }
    ],
    "fun_fact": "Foragers dry it like a spice pod -- one cap will garlic-up a whole pot."
},
{
    "id": "meripilus-giganteus",
    "name": "Giant Polypore",
    "scientific_name": "Meripilus giganteus",
    "aliases": [
        "giant cauliflower fungus"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "shelf",
            "rosette",
            "fan"
        ],
        "colors": [
            "brown",
            "tan",
            "grey"
        ],
        "diameter_cm": [
            10,
            60
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream",
            "yellow"
        ]
    },
    "stem": {
        "colors": [],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "parasitic",
    "season": [
        "late summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere at tree bases",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "A huge rosette of brown fan-shaped caps at the base of living oaks and other hardwoods, which stains black where handled. Inedible and causes tree decay, but easily confused with the prized edible hen of the woods.",
    "lookalikes": [
        {
            "name": "Grifola frondosa (hen of the woods)",
            "distinguish": "EDIBLE choice; grey, not brown, and does NOT stain black."
        },
        {
            "name": "Laetiporus sulphureus (chicken of the woods)",
            "distinguish": "Bright orange shelf; edible."
        }
    ],
    "fun_fact": "The black thumbprint you leave on it is the fastest way to tell it from the edible hen."
},
{
    "id": "mycena-galericulata",
    "name": "Common Bonnet",
    "scientific_name": "Mycena galericulata",
    "aliases": [
        "felted bonnet",
        "grey bonnet"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "conical",
            "bell",
            "umbonate"
        ],
        "colors": [
            "grey",
            "brown-grey",
            "tan"
        ],
        "diameter_cm": [
            1,
            4
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "grey",
            "white"
        ]
    },
    "stem": {
        "colors": [
            "grey",
            "brown"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "spring",
        "summer",
        "autumn",
        "winter"
    ],
    "distribution": "Worldwide on wood",
    "regions": [
        "global"
    ],
    "description": "A small grey bell-cap with a central bump, fruiting in troops on sticks and stumps almost year-round. Inedible and one of dozens of lookalike Mycenas; a standard 'little grey mushroom on wood' reference.",
    "lookalikes": [
        {
            "name": "Mycena haematopus (bleeding fairy helmet)",
            "distinguish": "Bleeds red latex when cut; inedible."
        },
        {
            "name": "Panaeolus (mottled gills)",
            "distinguish": "Dark mottled gills and a different habitat; some psychoactive."
        }
    ],
    "fun_fact": "If it's a tiny grey cone on a twig, odds are it's a Mycena -- there are hundreds."
},
{
    "id": "neolentinus-lepideus",
    "name": "Scaly Sawgill",
    "scientific_name": "Neolentinus lepideus",
    "aliases": [
        "train wrecker",
        "strawberry shelf"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "fan",
            "shelf"
        ],
        "colors": [
            "white",
            "cream",
            "tan"
        ],
        "diameter_cm": [
            4,
            12
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "distant",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "tan"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Worldwide on conifer/treated timber",
    "regions": [
        "global"
    ],
    "description": "A tough white fan with a scaly cap and serrated (toothed) gills that smells faintly of anise or lemon. Famously rots railway sleepers and treated timber; far too woody to eat.",
    "lookalikes": [
        {
            "name": "Pleurotus ostreatus (oyster)",
            "distinguish": "Edible oyster is softer with smooth gills and white spores."
        },
        {
            "name": "Lentinula edodes (shiitake)",
            "distinguish": "Cultivated edible with a shaggy umbrella cap."
        }
    ],
    "fun_fact": "Its taste for creosote-treated wood earned it the nickname 'train wrecker'."
},
{
    "id": "panus-neostrigosus",
    "name": "Velet Tooth",
    "scientific_name": "Panus neostrigosus",
    "aliases": [
        "hairy panus",
        "woolly panus"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "fan",
            "shelf"
        ],
        "colors": [
            "tan",
            "brown",
            "buff"
        ],
        "diameter_cm": [
            2,
            8
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "crowded",
        "colors": [
            "tan",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "brown",
            "tan"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Americas and beyond on hardwood",
    "regions": [
        "north-america",
        "south-america",
        "global"
    ],
    "description": "A hairy, leathery tan fan on dead branches with decurrent gills and a fuzzy stem. Too tough to eat; a typical tough bracket-form gilled fungus of warm regions.",
    "lookalikes": [
        {
            "name": "Pleurotus (oysters)",
            "distinguish": "Softer, edible, smooth not hairy."
        },
        {
            "name": "Lentinellus (toothed gills)",
            "distinguish": "Has actual tooth-like spines under the cap."
        }
    ],
    "fun_fact": "The velvety fuzz is why old books called it the 'woolly panus'."
},
{
    "id": "pholiota-aurivella",
    "name": "Golden Pholiota",
    "scientific_name": "Pholiota aurivella",
    "aliases": [
        "hemlock pholiota",
        "golden scale"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "gold",
            "orange-brown",
            "yellow-brown"
        ],
        "diameter_cm": [
            4,
            12
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "brown",
            "rusty",
            "olive"
        ]
    },
    "stem": {
        "colors": [
            "brown",
            "yellow"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "rusty-brown",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "late summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere on conifers",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "A slimy golden-brown scaly cap on living or dead conifers, with a ring and rusty-brown spores. Inedible and not choice; the showy cousin of the shaggy scalycap.",
    "lookalikes": [
        {
            "name": "Pholiota squarrosa (shaggy scalycap)",
            "distinguish": "Same genus, shaggier, on hardwood; inedible."
        },
        {
            "name": "Armillaria mellea (honey fungus)",
            "distinguish": "Honey-brown, edible when cooked, on wood in clusters."
        }
    ],
    "fun_fact": "After rain the gold cap turns slick and shiny like a lacquered coin."
},
{
    "id": "pleurotus-cornucopiae",
    "name": "Branch Oyster",
    "scientific_name": "Pleurotus cornucopiae",
    "aliases": [
        "cornucopia oyster",
        "funnel oyster"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "funnel",
            "fan",
            "shell"
        ],
        "colors": [
            "cream",
            "tan",
            "buff"
        ],
        "diameter_cm": [
            4,
            12
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "lilac-gray",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "spring",
        "autumn"
    ],
    "distribution": "Worldwide on hardwood",
    "regions": [
        "global"
    ],
    "description": "A funnel-shaped oyster relative with a lilac-grey spore print and deeply decurrent gills running down a short off-centre stem. A choice edible and a common cultivated species alongside the standard oyster.",
    "lookalikes": [
        {
            "name": "Pleurotus ostreatus (oyster)",
            "distinguish": "Same genus, flatter shell shape; edible."
        },
        {
            "name": "Clitocybe (funnel caps)",
            "distinguish": "Deadly white funnels have white spores, not lilac-grey."
        }
    ],
    "fun_fact": "Its horn-of-plenty shape is the 'cornucopia' in the name."
},
{
    "id": "pseudohydnum-gelatinosum",
    "name": "Tooth Jelly",
    "scientific_name": "Pseudohydnum gelatinosum",
    "aliases": [
        "jelly tooth",
        "cat's tongue"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "fan",
            "lobed",
            "jelly"
        ],
        "colors": [
            "white",
            "grey",
            "translucent"
        ],
        "diameter_cm": [
            2,
            8
        ]
    },
    "gills": {
        "attachment": "none",
        "spacing": "none",
        "colors": []
    },
    "stem": {
        "colors": [
            "white",
            "grey"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere conifers",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "A translucent grey-white jelly fungus whose underside is covered in soft tooth-like spines instead of gills -- a gelatinous take on a hedgehog fungus. Edible but insubstantial; squishy and revives after rain.",
    "lookalikes": [
        {
            "name": "Hydnum repandum (hedgehog fungus)",
            "distinguish": "Edible tooth fungus but firm, not jelly."
        },
        {
            "name": "Tremella (jellies)",
            "distinguish": "Smooth jelly with no teeth underneath."
        }
    ],
    "fun_fact": "It feels exactly like a cat's tongue -- soft spines and all."
},
{
    "id": "ramaria-botrytis",
    "name": "Clustered Coral",
    "scientific_name": "Ramaria botrytis",
    "aliases": [
        "pink-tipped coral",
        "cauliflower coral"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "branched",
            "coral"
        ],
        "colors": [
            "buff",
            "cream",
            "pink"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [
            "white",
            "buff"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "ochre",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "A coral mushroom with creamy branches tipped in pink, fruiting on the forest floor under hardwoods. A choice edible for many, though it can upset sensitive stomachs; the pink tips are the field mark.",
    "lookalikes": [
        {
            "name": "Ramaria formosa (beautiful coral)",
            "distinguish": "POISONOUS; pinkish but lacks the clean cream base and causes vomiting."
        },
        {
            "name": "Ramaria stricta (strict coral)",
            "distinguish": "Yellow-tan, on wood, inedible."
        }
    ],
    "fun_fact": "The pink tips are the 'botrytis' (grape-like) clue that this is the good one.",
    "host_trees": [
        "oak",
        "beech",
        "hardwoods"
    ]
},
{
    "id": "tremiscus-helvelloides",
    "name": "Apricot Jelly",
    "scientific_name": "Tremiscus helvelloides",
    "aliases": [
        "orange jelly",
        "apricot jelly fungus"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "lobed",
            "jelly",
            "cup"
        ],
        "colors": [
            "apricot",
            "orange",
            "salmon"
        ],
        "diameter_cm": [
            2,
            10
        ]
    },
    "gills": {
        "attachment": "none",
        "spacing": "none",
        "colors": []
    },
    "stem": {
        "colors": [],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "An apricot-orange lobed jelly that drapes over dead wood like a soft Sea anemone. Edible but insubstantial; the larger, more colourful cousin of witch's butter.",
    "lookalikes": [
        {
            "name": "Tremella mesenterica (witch's butter)",
            "distinguish": "Bright yellow jelly, smaller; edible but insubstantial."
        },
        {
            "name": "Calocera (staghorn jelly)",
            "distinguish": "Branched yellow-orange antler shapes, not lobed."
        }
    ],
    "fun_fact": "It goes from rock-hard to plump and jiggly within an hour of rain."
},
{
    "id": "auricularia-cornea",
    "name": "Cloud Ear",
    "scientific_name": "Auricularia cornea",
    "aliases": [
        "tree ear",
        "black fungus (cultivated)"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "ear",
            "shell",
            "sessile"
        ],
        "colors": [
            "brown",
            "dark brown",
            "black"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "none",
        "spacing": "none",
        "colors": []
    },
    "stem": {
        "colors": [],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "year-round"
    ],
    "distribution": "Cultivated and wild in warm regions",
    "regions": [
        "asia",
        "global"
    ],
    "description": "The cultivated 'cloud ear' of Chinese cooking: a thin, wrinkled, ear-shaped brown jelly with a crunchy texture. Wild on subtropical hardwood, but mostly met as a dried supermarket ingredient; edible and mild.",
    "lookalikes": [
        {
            "name": "Auricularia auricula-judae (wood ear)",
            "distinguish": "The wild European sibling; both edible jellies."
        },
        {
            "name": "Exidia glandulosa (witches' butter)",
            "distinguish": "Shiny black blobby jelly, not ear-shaped."
        }
    ],
    "fun_fact": "It's sold dried by the kilo and rehydrates to a crunchy, flavour-soaking ear."
},
{
    "id": "psilocybe-ovoideocystidiata",
    "name": "Woodlover",
    "scientific_name": "Psilocybe ovoideocystidiata",
    "aliases": [
        "ovo"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "bell"
        ],
        "colors": [
            "brown",
            "tan",
            "olive"
        ],
        "diameter_cm": [
            1,
            5
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "purple-brown",
            "brown"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "brown"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "purple-brown",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "spring",
        "summer"
    ],
    "distribution": "eastern North America",
    "regions": [
        "na"
    ],
    "potency": "moderate",
    "description": "A wood-loving psilocybin species that bruises blue and fruits on wood chips and decaying hardwood, often along rivers. Psychoactive and controlled; listed for education and harm reduction.",
    "lookalikes": [
        {
            "name": "Galerina marginata",
            "distinguish": "DEADLY; rusty-brown spores and no blue bruising."
        },
        {
            "name": "Psilocybe cynescens (wavy cap)",
            "distinguish": "Also bluing, wood-loving, but wavy cap margin and larger."
        }
    ],
    "fun_fact": "One of the few psilocybes that fruits in spring rather than autumn, and is notorious for appearing in landscaped wood-chip beds."
},
{
    "id": "psilocybe-stuntzii",
    "name": "Stuntz's Blue Legs",
    "scientific_name": "Psilocybe stuntzii",
    "aliases": [
        "blue legs",
        "stuntzii"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "bell"
        ],
        "colors": [
            "brown",
            "olive",
            "yellow-brown"
        ],
        "diameter_cm": [
            1,
            5
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "purple-brown",
            "brown"
        ]
    },
    "stem": {
        "colors": [
            "blue",
            "brown",
            "white"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "purple-brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "autumn"
    ],
    "distribution": "Pacific Northwest (USA/Canada)",
    "regions": [
        "na"
    ],
    "potency": "moderate",
    "description": "A bluing, psilocybin-containing species of the PNW that grows in lawns, wood chips and moss. Psychoactive and controlled; education/harm reduction only.",
    "lookalikes": [
        {
            "name": "Galerina marginata",
            "distinguish": "DEADLY; no blue bruising, rusty-brown spores."
        },
        {
            "name": "Psilocybe cyanescens",
            "distinguish": "Also bluing but wavy cap, stronger potency, no persistent ring."
        }
    ],
    "fun_fact": "Named after mycologist Daniel Stuntz; the blue-staining stem is the giveaway that earned it the nickname 'blue legs'."
},
{
    "id": "psilocybe-allenii",
    "name": "Allen's",
    "scientific_name": "Psilocybe allenii",
    "aliases": [
        "allenii"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "hemispheric"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            1,
            5
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "purple-brown",
            "brown"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "brown"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "purple-brown",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "autumn",
        "winter"
    ],
    "distribution": "Pacific Coast USA (urban WA/OR)",
    "regions": [
        "na"
    ],
    "potency": "moderate",
    "description": "A recently described (2009) wood-rotting psilocybe of the PNW that bruises blue on all parts. Psychoactive and controlled; listed for education/harm reduction.",
    "lookalikes": [
        {
            "name": "Psilocybe cyanescens",
            "distinguish": "Both bluing woodlovers; cyanescens has a wavy cap and stronger potency."
        },
        {
            "name": "Galerina marginata",
            "distinguish": "DEADLY; rusty spores, no blue stain."
        }
    ],
    "fun_fact": "Discovered in Seattle's mulch beds and named for ethnomycologist John Allen; it's one of the few psilocybes described in the 21st century."
},
{
    "id": "psilocybe-weraroa",
    "name": "Weraroa",
    "scientific_name": "Psilocybe weraroa",
    "aliases": [
        "blue meanies (NZ)",
        "weraroa"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "rounded"
        ],
        "colors": [
            "brown",
            "tan",
            "olive"
        ],
        "diameter_cm": [
            1,
            4
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "purple-brown",
            "brown"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "yellow-brown",
            "blue"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "purple-brown",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "autumn",
        "winter"
    ],
    "distribution": "New Zealand",
    "regions": [
        "oceania"
    ],
    "potency": "moderate",
    "description": "New Zealand's endemic psilocybin species, slow to bruise blue-green when injured. Psychoactive and controlled; education/harm reduction only.",
    "lookalikes": [
        {
            "name": "Psilocybe subaeruginosa",
            "distinguish": "The other NZ 'gold top'; also bluing but more robust."
        },
        {
            "name": "Galerina species",
            "distinguish": "DEADLY; no blue bruising, rusty spores."
        }
    ],
    "fun_fact": "Often called 'blue meanies' in NZ, though that nickname also refers to Panaeolus cyanescens elsewhere - a naming clash that trips up travelers."
},
{
    "id": "panaeolus-cinctulus",
    "name": "Weed Panaeolus",
    "scientific_name": "Panaeolus cinctulus",
    "aliases": [
        "banded mottlegill",
        "subbs",
        "weed panaeolus"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "bell"
        ],
        "colors": [
            "brown",
            "tan",
            "gray"
        ],
        "diameter_cm": [
            1,
            4
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "gray",
            "black",
            "mottled"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "gray"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "black",
    "habitat": "grassland",
    "substrate": "dung",
    "ecology": "saprotrophic",
    "season": [
        "spring",
        "summer",
        "autumn"
    ],
    "distribution": "cosmopolitan (lawns, gardens, dung)",
    "regions": [
        "global"
    ],
    "potency": "low",
    "description": "A very common psilocybin-containing lawn and dung mushroom; contains psilocybin unlike its harmless lookalike P. foenisecii. Psychoactive and controlled; education/harm reduction only.",
    "lookalikes": [
        {
            "name": "Panaeolus foenisecii",
            "distinguish": "Looks near-identical but contains NO psilocybin - the key safety difference."
        },
        {
            "name": "Panaeolus species (non-active)",
            "distinguish": "Many lack psilocybin; spore print and chemistry differ."
        }
    ],
    "fun_fact": "The 'weed' in its name is literal: it turns up in flowerbeds and mown grass worldwide, one of the most widespread psychoactive mushrooms."
},
{
    "id": "panaeolus-cinctulus-foenisecii",
    "name": "Hay Mushroom",
    "scientific_name": "Panaeolus foenisecii",
    "aliases": [
        "haymaker's mushroom",
        "lawnmower's mushroom",
        "mower's mushroom"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "convex",
            "bell"
        ],
        "colors": [
            "brown",
            "tan",
            "gray"
        ],
        "diameter_cm": [
            1,
            3
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "gray",
            "black",
            "mottled"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "gray"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "black",
    "habitat": "grassland",
    "substrate": "dung",
    "ecology": "saprotrophic",
    "season": [
        "spring",
        "summer",
        "autumn"
    ],
    "distribution": "cosmopolitan (lawns worldwide)",
    "regions": [
        "global"
    ],
    "potency": "none",
    "description": "One of the most common lawn mushrooms on earth. Long listed as psychoactive, but it contains only trace psilocybin and produces no noticeable effects. Not edible.",
    "lookalikes": [
        {
            "name": "Panaeolus cinctulus",
            "distinguish": "Near-identical but DOES contain psilocybin - the dangerous confusion is assuming this one is active."
        },
        {
            "name": "Panaeolina species",
            "distinguish": "Similar mottled gills; not considered edible."
        }
    ],
    "fun_fact": "The classic 'is this a magic mushroom?' lawn species - almost always a False alarm, since it carries no real psychoactivity despite the old field-guide myth."
},
{
    "id": "cordyceps-militaris",
    "name": "Cordyceps",
    "scientific_name": "Cordyceps militaris",
    "aliases": [
        "orange cordyceps",
        "caterpillar fungus (cultivated)"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "clavate",
            "club"
        ],
        "colors": [
            "orange",
            "yellow"
        ],
        "diameter_cm": [
            1,
            6
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [
            "orange"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "n/a",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "parasitic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "temperate worldwide (cultivated commercially)",
    "regions": [
        "global"
    ],
    "description": "A bright orange, club-shaped fungus that parasitizes insect pupae. Widely cultivated and used as a functional food / supplement (cordycepin); edible when cooked.",
    "lookalikes": [
        {
            "name": "Ophiocordyceps sinensis",
            "distinguish": "The wild 'caterpillar fungus' - endangered, not club-shaped, far more expensive."
        },
        {
            "name": "Clavaria / Ramaria corals",
            "distinguish": "Branched, not single clubs; not parasitic."
        }
    ],
    "fun_fact": "The 'zombie-ant' fungus's edible cousin - same genus strategy, but C. militaris is farmed by the ton for its cordycepin, not for drama."
},
{
    "id": "ophiocordyceps-sinensis",
    "name": "Caterpillar Fungus",
    "scientific_name": "Ophiocordyceps sinensis",
    "aliases": [
        "yartsa gunbu",
        "keera jhar",
        "dong chong xia cao"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "clavate",
            "club"
        ],
        "colors": [
            "brown",
            "tan",
            "olive"
        ],
        "diameter_cm": [
            4,
            12
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [
            "brown",
            "olive"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "n/a",
    "habitat": "alpine",
    "substrate": "insect",
    "ecology": "parasitic",
    "season": [
        "spring",
        "summer"
    ],
    "distribution": "Tibetan Plateau / Himalaya",
    "regions": [
        "asia"
    ],
    "description": "The famous parasitic fungus that mummifies ghost moth caterpillars, leaving a twisted 'worm with a grass-like stalk.' Revered in traditional medicine and among the world's most valuable biological commodities. Edible / medicinal; wild harvest is endangered.",
    "lookalikes": [
        {
            "name": "Cordyceps militaris",
            "distinguish": "Cultivated orange club; same family, far cheaper, not caterpillar-based."
        },
        {
            "name": "Other Cordyceps spp.",
            "distinguish": "Many parasitize different insects; only O. sinensis is 'yartsa gunbu'."
        }
    ],
    "fun_fact": "By weight it has out-sold gold in parts of Asia; a single mummified caterpillar can fetch more than the labourer who dug it up earns in a week."
},
{
    "id": "inonotus-obliquus",
    "name": "Chaga",
    "scientific_name": "Inonotus obliquus",
    "aliases": [
        "birch conk",
        "black mass",
        "clinker polypore"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "irregular",
            "encrusting"
        ],
        "colors": [
            "black",
            "charcoal"
        ],
        "diameter_cm": [
            5,
            40
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "n/a",
        "colors": [
            "brown"
        ]
    },
    "stem": {
        "colors": [],
        "ring": False,
        "volva": False
    },
    "spore_print": "brown",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "parasitic",
    "season": [
        "all"
    ],
    "distribution": "boreal (birch forests, N. hemisphere)",
    "regions": [
        "na",
        "europe",
        "asia"
    ],
    "description": "A charcoal-black sterile conk on living birch, prized in traditional medicine for antioxidants and beta-glucans. Not eaten as food (wooden, indigestible) - used as a tea / extract.",
    "lookalikes": [
        {
            "name": "Other birch conks (Fomitopsis, Piptoporus)",
            "distinguish": "Chaga's cracked charcoal exterior over rusty-orange interior is distinctive."
        }
    ],
    "fun_fact": "The 'rusty' interior revealed when you break a chunk is the part people simmer for 'chaga tea' - the black crust is basically fossilized mycelium."
},
{
    "id": "wolfiporia-cocos",
    "name": "Tuckahoe",
    "scientific_name": "Wolfiporia cocos",
    "aliases": [
        "fuling",
        "poria",
        "hoelen",
        "China root"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "sclerotium",
            "rounded"
        ],
        "colors": [
            "white",
            "tan",
            "brown"
        ],
        "diameter_cm": [
            5,
            30
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "all"
    ],
    "distribution": "East Asia (pine forests)",
    "regions": [
        "asia"
    ],
    "description": "A subterranean sclerotium (not a typical mushroom) growing on pine roots, used in Chinese medicine for 2,000+ years as 'fuling.' Edible as a mild, starchy medicinal ingredient.",
    "lookalikes": [
        {
            "name": "Truffles (Tuber spp.)",
            "distinguish": "Also underground; truffles are ascocarps with different texture and aroma."
        },
        {
            "name": "Other subterranean sclerotia",
            "distinguish": "Few are edible/medicinal; ID by host (pine) and white interior."
        }
    ],
    "fun_fact": "It's so un-mushroom-like that for centuries people argued whether fuling was a root, a stone, or a fungus - it's a buried ball of mycelium."
},
{
    "id": "claviceps-purpurea",
    "name": "Ergot",
    "scientific_name": "Claviceps purpurea",
    "aliases": [
        "ergot of rye",
        "corn smut (old)",
        "mother of rye"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "sclerotium",
            "horn"
        ],
        "colors": [
            "purple",
            "black",
            "violet"
        ],
        "diameter_cm": [
            1,
            5
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [],
        "ring": False,
        "volva": False
    },
    "spore_print": "n/a",
    "habitat": "grassland",
    "substrate": "grass",
    "ecology": "parasitic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "temperate worldwide (cereals & grasses)",
    "regions": [
        "global"
    ],
    "description": "A fungus that replaces rye/grass kernels with hard purple-black sclerotia full of ergot alkaloids. Causes ergotism (St. Anthony's Fire) and is the natural source of LSD. Highly toxic - never consume.",
    "lookalikes": [
        {
            "name": "Grain kernels",
            "distinguish": "Ergot sclerotia look like dark, swollen, curved 'seeds' mixed into grain - must be sieved out."
        },
        {
            "name": "Ustilago smut",
            "distinguish": "Also a cereal pathogen but sooty black powder, not solid purple horns."
        }
    ],
    "fun_fact": "Ergot alkaloids gave us both medieval poisonings AND modern migraine and labour-inducing drugs - and Albert Hofmann's first LSD came from its chemistry."
},
{
    "id": "amanita-jacksonii",
    "name": "American Caesar's Mushroom",
    "scientific_name": "Amanita jacksonii",
    "aliases": [
        "Jackson's slender amanita",
        "eastern Caesar's"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "red",
            "orange",
            "scarlet"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "yellow",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "yellow",
            "orange"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "eastern North America",
    "regions": [
        "na"
    ],
    "description": "One of the few Amanita that is a celebrated choice edible - the North American counterpart to Caesar's mushroom, with a red cap and all-yellow stem. Still: only for experts.",
    "lookalikes": [
        {
            "name": "Amanita muscaria (fly agaric)",
            "distinguish": "POISONOUS; has white warts on the cap and a volva, not an all-yellow stem."
        },
        {
            "name": "Amanita caesarea (European Caesar's)",
            "distinguish": "The Old-World original; jacksonii is the NA version."
        }
    ],
    "fun_fact": "In a genus where most relatives can kill you, jacksonii is the rare Amanita that gourmets actively seek - and it still demands an expert ID.",
    "host_trees": [
        "oak",
        "pine"
    ]
},
{
    "id": "cantharellus-lateritius",
    "name": "Smooth Chanterelle",
    "scientific_name": "Cantharellus lateritius",
    "aliases": [
        "smooth chanterelle",
        "egg-yolk chanterelle"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "convex",
            "vase"
        ],
        "colors": [
            "orange",
            "yellow"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "crowded",
        "colors": [
            "orange",
            "yellow"
        ]
    },
    "stem": {
        "colors": [
            "orange",
            "yellow"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "pale yellow",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "eastern North America (oaks)",
    "regions": [
        "na"
    ],
    "description": "A choice edible chanterelle with a smooth to shallowly wrinkled undersurface (no True gills) and a strong apricot odour. Prized like its golden cousin.",
    "lookalikes": [
        {
            "name": "Cantharellus cibarius (golden chanterelle)",
            "distinguish": "Very similar; lateritius has smoother undersurface and pinkish hue."
        },
        {
            "name": "Omphalotus olearius (jack-o'-lantern)",
            "distinguish": "POISONOUS; True gills (not wrinkles) and grows in clusters on wood."
        }
    ],
    "fun_fact": "Smell is the shortcut: a chanterelle smells like apricots, while its poisonous 'False chanterelle' impostors smell of nothing or decay.",
    "host_trees": [
        "oak",
        "hickory",
        "hardwoods"
    ]
},
{
    "id": "lepiota-cristata",
    "name": "Stinking Dapperling",
    "scientific_name": "Lepiota cristata",
    "aliases": [
        "stinking parasol"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "umbonate"
        ],
        "colors": [
            "brown",
            "tan",
            "white"
        ],
        "diameter_cm": [
            2,
            6
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "brown"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "cosmopolitan",
    "regions": [
        "global"
    ],
    "description": "A small, common toadstool with a coal-gas/rubber smell. Suspected poisonous (many small Lepiota are toxic, some amatoxin); not edible.",
    "lookalikes": [
        {
            "name": "Lepiota brunneoincarnata (deadly parasol)",
            "distinguish": "DEADLY; similar small parasol - another reason not to eat mini Lepiotas."
        },
        {
            "name": "Lepiota lilacea",
            "distinguish": "Toxic; purple-brown tones vs cristata's brown."
        }
    ],
    "fun_fact": "Its stink is the warning label: the rubber/coal-gas odour is why foragers call it the 'stinking dapperling' and leave it alone."
},
{
    "id": "clitocybe-nebularis",
    "name": "Clouded Funnel",
    "scientific_name": "Clitocybe nebularis",
    "aliases": [
        "clouded agaric",
        "trooping funnel"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "gray",
            "brown",
            "tan"
        ],
        "diameter_cm": [
            5,
            20
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "gray"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "autumn"
    ],
    "distribution": "temperate northern hemisphere",
    "regions": [
        "na",
        "europe",
        "asia"
    ],
    "description": "A large gray funnel that fruits in troops. Technically reported as edible but causes gastric upset in many people; treated as inedible here for safety.",
    "lookalikes": [
        {
            "name": "Clitocybe gibba / other funnels",
            "distinguish": "Similar shape; most are edible/inedible, none should be eaten casually."
        },
        {
            "name": "Infundibulicybe / Lepista species",
            "distinguish": "Some edible (e.g. wood blewit) - careful ID needed."
        }
    ],
    "fun_fact": "Big enough to fill a pan, but the 'edible for some, havoc for others' record is why cautious guides file it under 'not worth the risk'.",
    "host_trees": [
        "hardwoods",
        "conifers"
    ]
},
{
    "id": "hygrophorus-russula",
    "name": "Pinkmottle Woodwax",
    "scientific_name": "Hygrophorus russula",
    "aliases": [
        "False russula",
        "russula-like waxy cap"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "red",
            "pink",
            "purple"
        ],
        "diameter_cm": [
            4,
            12
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "distant",
        "colors": [
            "white",
            "pink"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "pink"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "temperate northern hemisphere (oaks)",
    "regions": [
        "na",
        "europe",
        "asia"
    ],
    "description": "A striking pink-mottled waxy cap with thick, widely spaced gills. Considered a choice or good edible where it occurs.",
    "lookalikes": [
        {
            "name": "Russula species",
            "distinguish": "Looks russula-like but has waxy (not brittle) gills; many Russula are edible, some not."
        },
        {
            "name": "Hygrophorus pudorinus",
            "distinguish": "Similar pink woodwax; both edible."
        }
    ],
    "fun_fact": "Despite the 'False russula' nickname, its gills are waxy and flexible - the real tell that it's a Hygrophorus, not a brittle-gilled Russula.",
    "host_trees": [
        "oak",
        "beech",
        "hardwoods"
    ]
},
{
    "id": "boletus-variipes",
    "name": "Variable Bolete",
    "scientific_name": "Boletus variipes",
    "aliases": [
        "variipes bolete"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "tan",
            "brown",
            "gray"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "n/a",
        "colors": [
            "white",
            "yellow",
            "olive"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "brown"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "olive-brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "eastern North America (oaks)",
    "regions": [
        "na"
    ],
    "description": "A mild, edible bolete with a netted stem and whitish pores that don't stain blue. Good eating; confirm ID and avoid lookalikes.",
    "lookalikes": [
        {
            "name": "Boletus edulis (king bolete)",
            "distinguish": "Edible relative; variipes is smaller with a more netted stem."
        },
        {
            "name": "Tylopilus / bitter boletes",
            "distinguish": "Some are inedible-bitter; check taste cautiously and spore colour."
        }
    ],
    "fun_fact": "The name 'variipes' (variable foot) nods to its stem, which ranges from smooth to strongly netted across individuals.",
    "host_trees": [
        "oak",
        "beech",
        "hickory"
    ]
},
{
    "id": "hypomyces-lactifluorum",
    "name": "Lobster Mushroom",
    "scientific_name": "Hypomyces lactifluorum",
    "aliases": [
        "lobster fungus"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "irregular",
            "contorted"
        ],
        "colors": [
            "orange",
            "red-orange",
            "lobster-red"
        ],
        "diameter_cm": [
            5,
            20
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": [
            "orange"
        ]
    },
    "stem": {
        "colors": [
            "orange",
            "red-orange"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "parasitic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "North America",
    "regions": [
        "north-america"
    ],
    "description": "Not a freestanding mushroom — a bright orange-red parasitic mold that hijacks Russula and Lactarius hosts and turns them into firm, seafood-scented 'lobster' flesh. White interior, pimpled orange exterior, no free gills. Choice edible when the host is fully colonized and firm; avoid soft or foul-smelling specimens. Educational reference only — never eat a wild mushroom based on an app.",
    "lookalikes": [
        {
            "name": "Chanterelle",
            "distinguish": "Chanterelles grow free from soil with False gills; lobster is a contorted orange parasite on another mushroom."
        },
        {
            "name": "Other Hypomyces species",
            "distinguish": "Other Hypomyces colors differ (white, yellow, green); H. lactifluorum is distinctly lobster-orange/red."
        }
    ],
    "fun_fact": "The 'mushroom' is two fungi at once — a host plus a parasitic ascomycete that paints it lobster-red and gives it a seafood aroma."
},
{
    "id": "hericium-americanum",
    "name": "Bear's Head Tooth",
    "scientific_name": "Hericium americanum",
    "aliases": [
        "bear's head",
        "bear's-head tooth"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "branched",
            "tooth"
        ],
        "colors": [
            "white",
            "cream"
        ],
        "diameter_cm": [
            10,
            30
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "late summer",
        "autumn"
    ],
    "distribution": "Eastern North America hardwoods",
    "regions": [
        "north-america"
    ],
    "description": "A cascading white mass of long spines hanging from branched arms — more open and 'beard-like' than Lion's Mane. Grows on dead or wounded hardwood. Choice edible with a mild seafood-like flavor when young and pure white; no poisonous lookalikes share this tooth-fungus form. Educational reference only — never eat a wild mushroom based on an app.",
    "lookalikes": [
        {
            "name": "Hericium erinaceus (Lion's Mane)",
            "distinguish": "Lion's Mane is a single compact pom-pom of spines; Bear's Head is branched and cascading."
        },
        {
            "name": "Hericium coralloides",
            "distinguish": "More finely coral-branched with shorter spines; also edible."
        }
    ],
    "fun_fact": "Described as new to science only in 1984 — one of the 'newer' common edibles in North American field guides."
},
{
    "id": "lactarius-rubidus",
    "name": "Candy Cap",
    "scientific_name": "Lactarius rubidus",
    "aliases": [
        "candy cap milkcap"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "convex",
            "depressed"
        ],
        "colors": [
            "orange-brown",
            "rusty-brown",
            "reddish-brown"
        ],
        "diameter_cm": [
            2,
            8
        ]
    },
    "gills": {
        "attachment": "adnate",
        "spacing": "close",
        "colors": [
            "pale orange",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "orange-brown",
            "brown"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "cream",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "autumn",
        "winter"
    ],
    "distribution": "Western North America (esp. California coastal forests)",
    "regions": [
        "north-america"
    ],
    "description": "Small rusty-brown milkcap famous for a maple-syrup / fenugreek scent that intensifies when dried. Latex is watery-white. Used almost exclusively as a dessert flavoring (cookies, ice cream, custards), not a savory saute. Confirm the dried maple aroma — lookalikes lack it. Educational reference only — never eat a wild mushroom based on an app.",
    "lookalikes": [
        {
            "name": "Other small brown Lactarius",
            "distinguish": "Only True candy caps develop a strong maple/fenugreek smell when dried; do not rely on color alone."
        },
        {
            "name": "Lactarius camphoratus",
            "distinguish": "Related 'curry milkcap' of Europe/elsewhere; similar scent chemistry but different range."
        }
    ],
    "fun_fact": "The maple-syrup smell comes from sotolon — the same compound behind fenugreek and artificial maple flavoring.",
    "host_trees": [
        "oak",
        "douglas-fir",
        "tanoak",
        "madrone"
    ]
},
{
    "id": "hydnum-repandum",
    "name": "Hedgehog Mushroom",
    "scientific_name": "Hydnum repandum",
    "aliases": [
        "sweet tooth",
        "wood hedgehog",
        "pig's trotter"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "convex",
            "irregular"
        ],
        "colors": [
            "cream",
            "pale orange",
            "buff"
        ],
        "diameter_cm": [
            3,
            15
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": [
            "cream",
            "pale orange"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe",
        "asia"
    ],
    "description": "Cream to pale-orange mushroom with soft spines (teeth) under the cap instead of gills or pores — the key ID feature. Firm, slightly peppery when raw, excellent sauteed. Essentially no dangerous lookalikes share the tooth underside + pale cap combo, which is why beginners love it. Educational reference only — never eat a wild mushroom based on an app.",
    "lookalikes": [
        {
            "name": "Hydnum rufescens / other Hydnum",
            "distinguish": "Smaller or more orange relatives; also edible."
        },
        {
            "name": "Chanterelle",
            "distinguish": "Chanterelles have False gills (ridges), not soft downward spines."
        }
    ],
    "fun_fact": "One of the few choice edibles that almost never gets confused with anything deadly — a classic 'safe beginner' species.",
    "host_trees": [
        "oak",
        "pine",
        "birch",
        "beech",
        "fir",
        "spruce"
    ]
},
{
    "id": "lactarius-indigo",
    "name": "Indigo Milk Cap",
    "scientific_name": "Lactarius indigo",
    "aliases": [
        "blue milk mushroom",
        "indigo milky",
        "blue lactarius"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "depressed",
            "funnel"
        ],
        "colors": [
            "blue",
            "indigo",
            "silvery-blue"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "adnate",
        "spacing": "close",
        "colors": [
            "blue",
            "indigo"
        ]
    },
    "stem": {
        "colors": [
            "blue",
            "indigo"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "cream",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Eastern and southern North America, Central America, East Asia",
    "regions": [
        "north-america",
        "asia"
    ],
    "description": "Unmistakable solid-blue milkcap that bleeds deep indigo latex when cut. Cap often zoned and funneling with age. Edible and mild; latex can stain food blue-green. Color alone makes confusion with deadly species unlikely, but always confirm milkcap traits (brittle flesh, latex). Educational reference only — never eat a wild mushroom based on an app.",
    "lookalikes": [
        {
            "name": "Lactarius chelidonium / other blue-staining milkcaps",
            "distinguish": "Usually only partly blue or stain blue rather than being solid indigo throughout."
        },
        {
            "name": "Cortinarius species with blue tones",
            "distinguish": "Cortinarius has a cobweb veil and rusty-brown spores; no blue milk."
        }
    ],
    "fun_fact": "One of the only mushrooms that is truly blue in the field — the pigment is a azulene compound rare in fungi.",
    "host_trees": [
        "oak",
        "pine"
    ]
},
{
    "id": "entoloma-abortivum",
    "name": "Shrimp of the Woods",
    "scientific_name": "Entoloma abortivum",
    "aliases": [
        "aborted entoloma",
        "shrimp mushroom"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "irregular",
            "aborted lump"
        ],
        "colors": [
            "gray",
            "gray-brown",
            "white",
            "pinkish"
        ],
        "diameter_cm": [
            2,
            10
        ]
    },
    "gills": {
        "attachment": "adnate",
        "spacing": "close",
        "colors": [
            "gray",
            "pink"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "gray"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "pink",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "parasitic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Eastern North America",
    "regions": [
        "north-america"
    ],
    "description": "Two forms: a normal gray gilled Entoloma, and the prized 'aborted' white-pink lumpy form created when it parasitizes Armillaria (honey fungus). Aborted blobs have a firm, shrimp-like texture and mild flavor when cooked thoroughly. Pink spore print on the gilled form. Only eat clearly aborted, firm specimens from known grounds. Educational reference only — never eat a wild mushroom based on an app.",
    "lookalikes": [
        {
            "name": "Puffballs",
            "distinguish": "Puffballs are pure white inside with no chambered/mottled tissue; aborted Entoloma shows marbled pink-white interior."
        },
        {
            "name": "Other Entoloma species",
            "distinguish": "Many Entoloma are poisonous; do not eat the normal gilled form unless expertly ID'd — the aborted form is the usual culinary target."
        }
    ],
    "fun_fact": "The 'shrimp' lumps are a three-way drama: honey fungus vs. Entoloma vs. you with a frying pan."
},
{
    "id": "pluteus-cervinus",
    "name": "Deer Mushroom",
    "scientific_name": "Pluteus cervinus",
    "aliases": [
        "deer shield",
        "fawn mushroom"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "gray-brown",
            "fawn"
        ],
        "diameter_cm": [
            4,
            12
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "close",
        "colors": [
            "white",
            "pink"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "fibrous brown"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "pink",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "spring",
        "summer",
        "autumn"
    ],
    "distribution": "Widespread Northern Hemisphere",
    "regions": [
        "north-america",
        "europe",
        "asia"
    ],
    "description": "Common brown wood-rotting mushroom with free gills that start white and turn pink, and a pink spore print. Cap is smooth to faintly radially streaked; stem lacks a ring and volva. Edible when cooked but mediocre and easy to confuse with less desirable Pluteus and Entoloma — not a beginner target. Educational reference only — never eat a wild mushroom based on an app.",
    "lookalikes": [
        {
            "name": "Entoloma species",
            "distinguish": "Entoloma gills are attached (not free) and many are poisonous; check attachment carefully."
        },
        {
            "name": "Amanita species (young)",
            "distinguish": "Amanitas have a volva and often a ring; Pluteus has neither."
        }
    ],
    "fun_fact": "Named 'cervinus' for the fawn-brown cap — one of the most frequently photographed 'mystery browns' on dead logs."
},
{
    "id": "cantharellus-cinnabarinus",
    "name": "Cinnabar Chanterelle",
    "scientific_name": "Cantharellus cinnabarinus",
    "aliases": [
        "red chanterelle",
        "cinnabar red chanterelle"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "funnel",
            "wavy"
        ],
        "colors": [
            "cinnabar-red",
            "pink-red",
            "orange-red"
        ],
        "diameter_cm": [
            1,
            5
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "distant",
        "colors": [
            "pink-red",
            "cinnabar"
        ]
    },
    "stem": {
        "colors": [
            "cinnabar-red",
            "pink-red"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "pinkish-cream",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Eastern North America",
    "regions": [
        "north-america"
    ],
    "description": "Small, vivid cinnabar-red chanterelle with False gills (ridges) running down a matching red stem. Smaller and redder than golden chanterelles. Choice edible with classic fruity chanterelle aroma. Color + False gills separate it from most lookalikes. Educational reference only — never eat a wild mushroom based on an app.",
    "lookalikes": [
        {
            "name": "Hygrocybe / waxcaps",
            "distinguish": "Waxcaps have True thin gills and a waxy texture, not blunt False-gill ridges."
        },
        {
            "name": "Cantharellus texensis / other red chanterelles",
            "distinguish": "Regional red chanterelles; treat similarly but confirm local species."
        }
    ],
    "fun_fact": "Its pigment is a carotenoid — the same chemical family that makes carrots orange and flamingos pink.",
    "host_trees": [
        "oak",
        "beech",
        "hardwoods"
    ]
},
{
    "id": "pleurotus-citrinopileatus",
    "name": "Golden Oyster",
    "scientific_name": "Pleurotus citrinopileatus",
    "aliases": [
        "yellow oyster",
        "tamogitake"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "funnel",
            "fan"
        ],
        "colors": [
            "bright yellow",
            "golden"
        ],
        "diameter_cm": [
            2,
            8
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "crowded",
        "colors": [
            "white",
            "pale yellow"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "pale yellow"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "lilac-gray",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "spring",
        "summer",
        "autumn"
    ],
    "distribution": "East Asia (native); widely cultivated and naturalizing elsewhere",
    "regions": [
        "asia",
        "north-america",
        "europe"
    ],
    "description": "Brilliant yellow oyster that fruits in dense clusters on hardwood. Caps are thin, often funneling; flavor is nutty and more fragile than gray oysters. Extremely common in grow kits and farmers markets. Same free/no-volva oyster anatomy as P. ostreatus. Educational reference only — never eat a wild mushroom based on an app.",
    "lookalikes": [
        {
            "name": "Omphalotus (jack-o'-lantern)",
            "distinguish": "Jack-o'-lantern is orange (not pure yellow), has True gills to a central/eccentric stem cluster on wood, and is poisonous."
        },
        {
            "name": "Other Pleurotus",
            "distinguish": "Color is the giveaway — golden oysters are neon yellow when fresh."
        }
    ],
    "fun_fact": "Native to East Asia but now pops up wild near cities from spore escapes off grow kits — a culinary invasive of sorts."
},
{
    "id": "stereum-ostrea",
    "name": "False Turkey Tail",
    "scientific_name": "Stereum ostrea",
    "aliases": [
        "golden curtain crust",
        "False turkey-tail"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "shelf",
            "fan"
        ],
        "colors": [
            "orange",
            "brown",
            "buff",
            "zoned"
        ],
        "diameter_cm": [
            1,
            7
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": [
            "smooth orange-buff"
        ]
    },
    "stem": {
        "colors": [],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "year-round"
    ],
    "distribution": "Widespread",
    "regions": [
        "global"
    ],
    "description": "Thin, zoned, multicolored crust fungus often mistaken for turkey tail. Underside is smooth (no pores) — the critical tell versus True turkey tail (Trametes versicolor), which has visible pores. Tough and inedible; sometimes used in natural dyeing. Educational reference only.",
    "lookalikes": [
        {
            "name": "Trametes versicolor (Turkey Tail)",
            "distinguish": "True turkey tail has a white pore surface with tiny visible pores; Stereum is smooth underneath."
        },
        {
            "name": "Other Stereum species",
            "distinguish": "Similar smooth undersides; field separation often needs close look at zones and substrate."
        }
    ],
    "fun_fact": "If you flip a 'turkey tail' and see no pores, you've found the classic beginner trap — False turkey tail."
},
{
    "id": "ganoderma-applanatum",
    "name": "Artist's Conk",
    "scientific_name": "Ganoderma applanatum",
    "aliases": [
        "artist's bracket",
        "artist conk"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "shelf",
            "hoof"
        ],
        "colors": [
            "brown",
            "gray-brown",
            "zoned"
        ],
        "diameter_cm": [
            10,
            60
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": [
            "white pores"
        ]
    },
    "stem": {
        "colors": [],
        "ring": False,
        "volva": False
    },
    "spore_print": "brown",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "year-round"
    ],
    "distribution": "Cosmopolitan",
    "regions": [
        "global"
    ],
    "description": "Large perennial woody bracket with a brown top and white pore surface that bruises brown when scratched — people literally draw on it, hence 'artist's conk'. Inedible (woody). Related to reishi but dull-surfaced, not lacquered. Educational reference only.",
    "lookalikes": [
        {
            "name": "Ganoderma lucidum / tsugae (reishi group)",
            "distinguish": "Reishi have a shiny lacquered cap; artist's conk is matte and dusty-brown."
        },
        {
            "name": "Fomes fomentarius",
            "distinguish": "Hoof-shaped tinder fungus with gray zones; pore surface does not draw as cleanly."
        }
    ],
    "fun_fact": "The white pore surface is a natural sketchpad — scratches oxidize brown and become permanent 'ink'."
},
{
    "id": "ganoderma-tsugae",
    "name": "Hemlock Reishi",
    "scientific_name": "Ganoderma tsugae",
    "aliases": [
        "hemlock varnish shelf"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "shelf",
            "kidney"
        ],
        "colors": [
            "red",
            "reddish-brown",
            "orange",
            "varnished"
        ],
        "diameter_cm": [
            5,
            30
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": [
            "white pores"
        ]
    },
    "stem": {
        "colors": [
            "red",
            "reddish-brown"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "brown",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern North America on hemlock and other conifers",
    "regions": [
        "north-america"
    ],
    "description": "North America's lacquered red reishi-like polypore, typically on hemlock. Shiny varnish, white pores, woody flesh — used in teas/extracts traditionally but not eaten as food (too tough). Distinct from True Asian G. lucidum / G. lingzhi by host and genetics. Educational reference only — never consume wild medicinals based on an app.",
    "lookalikes": [
        {
            "name": "Ganoderma lucidum / sessile / curtisii",
            "distinguish": "Host tree and geography matter; G. tsugae prefers hemlock/conifer in the north."
        },
        {
            "name": "Ganoderma applanatum",
            "distinguish": "Artist's conk is dull brown, not lacquered red."
        }
    ],
    "fun_fact": "If you find a shiny red shelf on a hemlock stump in the Northeast or Great Lakes, this is usually the one — not imported Asian reishi."
},
{
    "id": "fomitopsis-betulina",
    "name": "Birch Polypore",
    "scientific_name": "Fomitopsis betulina",
    "aliases": [
        "birch bracket",
        "razor strop",
        "Piptoporus betulinus"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "hoof",
            "kidney"
        ],
        "colors": [
            "white",
            "pale brown",
            "grayish"
        ],
        "diameter_cm": [
            5,
            25
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": [
            "white pores"
        ]
    },
    "stem": {
        "colors": [],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "year-round"
    ],
    "distribution": "Northern Hemisphere on birch",
    "regions": [
        "north-america",
        "europe",
        "asia"
    ],
    "description": "Common pale hoof-shaped bracket almost exclusive to birch. Soft when young, corky later; historically used as a razor strop and folk medicine. Inedible as food. Famous from Otzi the Iceman's kit. Educational reference only.",
    "lookalikes": [
        {
            "name": "Other white brackets on birch",
            "distinguish": "Birch polypore's smooth pale cap + exclusive birch host is distinctive."
        },
        {
            "name": "Fomes fomentarius",
            "distinguish": "Harder, gray-zoned hoof; not soft/pale like young birch polypore."
        }
    ],
    "fun_fact": "Otzi the Iceman carried birch polypore 5,000+ years ago — likely as tinder or medicine."
},
{
    "id": "xylaria-polymorpha",
    "name": "Dead Man's Fingers",
    "scientific_name": "Xylaria polymorpha",
    "aliases": [
        "dead mans fingers"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "club",
            "finger"
        ],
        "colors": [
            "black",
            "dark brown",
            "white-tipped when young"
        ],
        "diameter_cm": [
            1,
            8
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [
            "black"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "black",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "year-round"
    ],
    "distribution": "Cosmopolitan",
    "regions": [
        "global"
    ],
    "description": "Eerie black club-shaped fruitbodies rising in clusters from buried hardwood — looking uncannily like charred fingers. Interior is white with a black outer crust. Inedible. A favorite of photographers and Halloween hike leaders. Educational reference only.",
    "lookalikes": [
        {
            "name": "Xylaria hypoxylon (candlesnuff)",
            "distinguish": "Thinner, antler-like, often powdery white at tips."
        },
        {
            "name": "Dead man's foot (Pisolithus)",
            "distinguish": "A powdery earthball mass, not upright black clubs."
        }
    ],
    "fun_fact": "Young 'fingers' are pale and powdery with asexual spores before they blacken into the classic corpse-hand look."
},
{
    "id": "morchella-importuna",
    "name": "Landscape Morel",
    "scientific_name": "Morchella importuna",
    "aliases": [
        "mulch morel",
        "landscape morel"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "conical",
            "pitted"
        ],
        "colors": [
            "gray",
            "brown",
            "dark brown"
        ],
        "diameter_cm": [
            4,
            15
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "cream",
    "habitat": "urban",
    "substrate": "woodchips",
    "ecology": "saprotrophic",
    "season": [
        "spring"
    ],
    "distribution": "North America (urban landscaping); described 2012",
    "regions": [
        "north-america"
    ],
    "description": "Blackish morel that fruits prolifically in woodchip beds, gardens, and landscaped areas in spring. Cap is attached to the stem with deep pits and ridges (True morel, hollow throughout). Choice edible when cooked thoroughly — raw morels cause GI distress. Must be distinguished from False morels (Gyromitra/Verpa). Educational reference only — never eat a wild mushroom based on an app.",
    "lookalikes": [
        {
            "name": "Gyromitra (False morels)",
            "distinguish": "Brain-like wrinkled caps, not honeycomb pits; many contain gyromitrin and are dangerous."
        },
        {
            "name": "Verpa species",
            "distinguish": "Cap hangs free around the stem like a thimble; morel caps are fused to the stem and fully hollow."
        }
    ],
    "fun_fact": "Described as a distinct species only in 2012 — the 'mulch morel' city foragers had been picking for years finally got a name."
},
{
    "id": "lactarius-volemus",
    "name": "Weeping Milk Cap",
    "scientific_name": "Lactarius volemus",
    "aliases": [
        "bradley",
        "weeping milkcap",
        "Lactifluus volemus"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "orange-brown",
            "tawny",
            "apricot"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "adnate",
        "spacing": "close",
        "colors": [
            "cream",
            "pale yellow"
        ]
    },
    "stem": {
        "colors": [
            "orange-brown",
            "tawny"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere hardwoods",
    "regions": [
        "north-america",
        "europe",
        "asia"
    ],
    "description": "Stout orange-brown milkcap that gushes abundant white latex and smells strongly fishy (or shellfish-like) when mature — the scent is diagnostic, not a spoilage sign. Choice edible in many regions despite the odor, which mellows with cooking. Brittle russula-like flesh. Educational reference only — never eat a wild mushroom based on an app.",
    "lookalikes": [
        {
            "name": "Other orange Lactarius / Lactifluus",
            "distinguish": "Copious latex + strong fishy odor is the classic volemus combo."
        },
        {
            "name": "Lactarius corrugis",
            "distinguish": "Closely related 'corrugated-cap' bradley; also edible where known."
        }
    ],
    "fun_fact": "Now often placed in Lactifluus, not Lactarius — taxonomy moved, the fishy perfume did not.",
    "host_trees": [
        "oak",
        "beech",
        "hardwoods"
    ]
},
{
    "id": "cortinarius-caperatus",
    "name": "The Gypsy",
    "scientific_name": "Cortinarius caperatus",
    "aliases": [
        "gypsy mushroom",
        "wrinkled cort",
        "Rozites caperata"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "wrinkled"
        ],
        "colors": [
            "ochre",
            "tan",
            "pale brown"
        ],
        "diameter_cm": [
            5,
            12
        ]
    },
    "gills": {
        "attachment": "adnate",
        "spacing": "close",
        "colors": [
            "lilac",
            "clay",
            "brown"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "pale ochre"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "rusty-brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "late summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere conifer and mixed woods",
    "regions": [
        "north-america",
        "europe",
        "asia"
    ],
    "description": "One of the few Cortinarius traditionally eaten. Ochre wrinkled cap, cobweb cortina that leaves a ring zone, and rusty-brown spores. Still: Cortinarius as a genus contains deadly species (orellanus group) — only experts should collect any cort. Listed here as educational context, not a recommendation. Educational reference only — never eat a wild mushroom based on an app.",
    "lookalikes": [
        {
            "name": "Deadly Cortinarius (orellanus / rubellus group)",
            "distinguish": "Often more orange-brown/rusty; never eat corts unless identity is certain — orellanine poisoning is delayed and severe."
        },
        {
            "name": "Other wrinkled-cap browns",
            "distinguish": "Rusty spore print + cortina remnants point to Cortinarius."
        }
    ],
    "fun_fact": "Long filed as Rozites caperata before DNA stuffed it back into Cortinarius — still the 'friendly' face of a dangerous genus.",
    "host_trees": [
        "pine",
        "birch",
        "spruce",
        "conifers"
    ]
},
{
    "id": "pholiota-nameko",
    "name": "Nameko",
    "scientific_name": "Pholiota nameko",
    "aliases": [
        "butterscotch mushroom",
        "Pholiota microspora"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "convex",
            "sticky"
        ],
        "colors": [
            "amber",
            "orange-brown",
            "butterscotch"
        ],
        "diameter_cm": [
            2,
            6
        ]
    },
    "gills": {
        "attachment": "adnate",
        "spacing": "close",
        "colors": [
            "yellow",
            "brown"
        ]
    },
    "stem": {
        "colors": [
            "amber",
            "brown"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "brown",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "autumn"
    ],
    "distribution": "East Asia (native); widely cultivated",
    "regions": [
        "asia"
    ],
    "description": "Small amber-brown mushroom with a glossy gelatinous cap coating — the signature nameko slime that thickens soups. Staple of Japanese cuisine (miso soup, nabemono). Almost always encountered cultivated rather than wild outside Asia. Educational reference only — never eat a wild Pholiota based on an app (some wild Pholiota are poor edibles or GI irritants).",
    "lookalikes": [
        {
            "name": "Other Pholiota (e.g. P. aurivella, P. squarrosa)",
            "distinguish": "Scalier caps, different slime profile; not all Pholiota are good edibles."
        },
        {
            "name": "Galerina / deadly little browns",
            "distinguish": "Never casually ID small brown wood mushrooms — Galerina marginata is deadly."
        }
    ],
    "fun_fact": "That glossy slime isn't a flaw — it's the point. Nameko's mucilage is what gives Japanese soups their silky body."
},
{
    "id": "agaricus-bitorquis",
    "name": "Pavement Mushroom",
    "scientific_name": "Agaricus bitorquis",
    "aliases": [
        "torq",
        "spring agaric",
        "urban agaricus",
        "banded agaric"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "white",
            "cream"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "pink",
            "brown",
            "dark brown"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "dark brown",
    "habitat": "urban",
    "substrate": "soil",
    "ecology": "saprotrophic",
    "season": [
        "spring",
        "summer",
        "autumn"
    ],
    "distribution": "Widespread in urban areas worldwide",
    "regions": [
        "global"
    ],
    "description": "Stocky white Agaricus that fruits along sidewalks, hard-packed paths, and roadsides — sometimes pushing up asphalt. Double ring on the stem is a namesake trait. Choice edible like a firm button mushroom, but urban specimens may bioaccumulate roadside pollutants — many foragers skip city picks. Must be separated from yellow-staining toxic Agaricus. Educational reference only — never eat a wild mushroom based on an app.",
    "lookalikes": [
        {
            "name": "Agaricus xanthodermus (Yellow Stainer)",
            "distinguish": "Chrome-yellow staining at stem base and phenolic/ink smell; causes GI upset."
        },
        {
            "name": "Amanita (white species)",
            "distinguish": "Amanitas have a volva (sac) at the base and white spore print; Agaricus has dark brown spores and no volva."
        }
    ],
    "fun_fact": "Famous for fruiting under pavement and cracking sidewalks — mycological street art with dinner potential."
},
{
    "id": "mutinus-elegans",
    "name": "Elegant Stinkhorn",
    "scientific_name": "Mutinus elegans",
    "aliases": [
        "devil's dipstick",
        "headless stinkhorn",
        "dog stinkhorn relative"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "spindle",
            "tapered"
        ],
        "colors": [
            "orange",
            "pink-orange",
            "red-orange"
        ],
        "diameter_cm": [
            1,
            3
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [
            "white",
            "pink",
            "orange"
        ],
        "ring": False,
        "volva": True
    },
    "spore_print": "olive-brown",
    "habitat": "garden",
    "substrate": "woodchips",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Eastern North America; introduced elsewhere",
    "regions": [
        "north-america"
    ],
    "description": "Slender orange-pink stinkhorn without a separate cap — the foul olive spore slime coats the tapered tip directly. Erupts from a white egg in mulch and gardens, then reeks to attract flies. Not considered edible (and the smell settles the debate). Educational reference only.",
    "lookalikes": [
        {
            "name": "Mutinus caninus (Dog Stinkhorn)",
            "distinguish": "Usually smaller/paler with a more distinct darker tip zone."
        },
        {
            "name": "Phallus species",
            "distinguish": "Have a distinct honeycombed or ridged cap separate from the stalk."
        }
    ],
    "fun_fact": "Also called devil's dipstick — a name that needs no further explanation once you've smelled one in July mulch."
},
{
    "id": "bondarzewia-berkeleyi",
    "name": "Berkeley's Polypore",
    "scientific_name": "Bondarzewia berkeleyi",
    "aliases": [
        "stump blossoms",
        "Berkeley's polypore"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "rosette",
            "shelf"
        ],
        "colors": [
            "cream",
            "tan",
            "pale yellow"
        ],
        "diameter_cm": [
            20,
            100
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": [
            "white pores"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "roots",
    "ecology": "parasitic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Eastern North America",
    "regions": [
        "north-america"
    ],
    "description": "Massive cream-colored polypore rosette at the base of oaks and other hardwoods — individual caps radiate from a central core and can span a meter. Young tender edges are edible when cooked; mature flesh turns woody and bitter. Often confused with hen-of-the-woods at a glance but has pores, not a gilled underside. Educational reference only — never eat a wild mushroom based on an app.",
    "lookalikes": [
        {
            "name": "Grifola frondosa (Hen of the Woods)",
            "distinguish": "Hen has many smaller gray-brown fronds; Berkeley's is cream/tan with larger fan lobes and tougher flesh."
        },
        {
            "name": "Meripilus sumstinei (Black-staining polypore)",
            "distinguish": "Bruises black quickly; Berkeley's does not."
        }
    ],
    "fun_fact": "One of eastern North America's largest fleshy fungi — single rosettes can weigh more than a bowling ball."
},
{
    "id": "calvatia-cyathiformis",
    "name": "Purple-spored Puffball",
    "scientific_name": "Calvatia cyathiformis",
    "aliases": [
        "purple spore puffball"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "spherical",
            "pear",
            "cup remnant"
        ],
        "colors": [
            "white",
            "tan",
            "purple-brown"
        ],
        "diameter_cm": [
            5,
            20
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [
            "white",
            "tan"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "purple-brown",
    "habitat": "grassland",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "North America grasslands and lawns",
    "regions": [
        "north-america"
    ],
    "description": "Large terrestrial puffball whose interior starts pure white (edible stage) and matures to distinctive purple-brown spore mass; old specimens leave a purple-stained cup in the grass. Only eat when interior is flawless white throughout — any yellow/purple means too old, and never confuse with Amanita 'eggs' (which show a developing mushroom outline when sectioned). Educational reference only — never eat a wild mushroom based on an app.",
    "lookalikes": [
        {
            "name": "Amanita buttons (destroying angel etc.)",
            "distinguish": "Slice vertically: Amanita eggs show cap/gills/stem outline; True puffballs are homogeneous white."
        },
        {
            "name": "Scleroderma (earthballs)",
            "distinguish": "Interior is dark purple-black early and firm; often toxic GI irritants."
        }
    ],
    "fun_fact": "After the spores blow away, the leftover purple cup looks like a tiny ceramic bowl glued in the lawn."
},
{
    "id": "geastrum-triplex",
    "name": "Collared Earthstar",
    "scientific_name": "Geastrum triplex",
    "aliases": [
        "saucered earthstar",
        "triple earthstar"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "star",
            "spherical spore sac"
        ],
        "colors": [
            "tan",
            "brown",
            "beige"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [],
        "ring": False,
        "volva": False
    },
    "spore_print": "brown",
    "habitat": "forest",
    "substrate": "leaf litter",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Widespread worldwide",
    "regions": [
        "global"
    ],
    "description": "Classic earthstar: outer rays peel back into a star and often form a raised collar around the central spore sac, which puffs brown spores from an apical hole when rain hits. Inedible. Common in leaf litter under hardwoods. Educational reference only.",
    "lookalikes": [
        {
            "name": "Other Geastrum species",
            "distinguish": "Collar/saucer around the spore sac is the triplex hallmark when well developed."
        },
        {
            "name": "Astraeus hygrometricus",
            "distinguish": "Rays are hygroscopic (open/close with humidity) and surface is rougher/cracked."
        }
    ],
    "fun_fact": "Earthstars are nature's spore catapults — raindrops hit the sac like a drumhead and jet spores into the air."
},
{
    "id": "omphalotus-illudens",
    "name": "Eastern Jack-o'-lantern",
    "scientific_name": "Omphalotus illudens",
    "aliases": [
        "jack-o-lantern",
        "jack o lantern",
        "omphalotus illudens"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "flat",
            "funnel"
        ],
        "colors": [
            "orange",
            "yellow"
        ],
        "diameter_cm": [
            5,
            20
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "close",
        "colors": [
            "orange",
            "yellow"
        ]
    },
    "stem": {
        "colors": [
            "orange",
            "yellow"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "cream",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Eastern North America",
    "regions": [
        "north-america"
    ],
    "description": "Bright orange gilled mushroom growing in dense clusters on hardwood stumps and buried roots. A classic toxic chanterelle lookalike. Gills and mycelium can glow greenish at night (bioluminescence). Causes severe GI poisoning if eaten — never for food.",
    "lookalikes": [
        {
            "name": "Cantharellus cibarius (Golden Chanterelle)",
            "distinguish": "True chanterelles have blunt, forked ridges (not sharp gills), usually grow singly/scattered on soil, and do not glow."
        },
        {
            "name": "Laetiporus sulphureus (Chicken of the Woods)",
            "distinguish": "Polypore shelves without True gills; different growth form."
        }
    ],
    "fun_fact": "Its ghostly night glow is one of the easiest foxfire displays to spot in eastern North American woods.",
    "bioluminescent": True
},
{
    "id": "omphalotus-olivascens",
    "name": "Western Jack-o'-lantern",
    "scientific_name": "Omphalotus olivascens",
    "aliases": [
        "western jack o lantern",
        "olive jack-o-lantern"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "flat",
            "funnel"
        ],
        "colors": [
            "orange",
            "olive",
            "yellow"
        ],
        "diameter_cm": [
            5,
            25
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "close",
        "colors": [
            "orange",
            "olive"
        ]
    },
    "stem": {
        "colors": [
            "orange",
            "olive"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "pale yellow",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "autumn",
        "winter"
    ],
    "distribution": "Western North America, especially California",
    "regions": [
        "north-america"
    ],
    "description": "West-coast relative of the jack-o'-lantern complex: large orange to olive clusters on hardwood (often oak). Toxic and bioluminescent. Commonly confused with chanterelles by beginners.",
    "lookalikes": [
        {
            "name": "Cantharellus formosus (Pacific Golden Chanterelle)",
            "distinguish": "Chanterelles have blunt ridges, fruity apricot odor, grow on soil under conifers/oaks — not dense stump clusters with sharp gills."
        },
        {
            "name": "Omphalotus olearius",
            "distinguish": "European/Mediterranean jack-o'-lantern; similar toxicity and glow, different range."
        }
    ],
    "fun_fact": "Olive tones in the cap and gills help separate it from the brighter eastern O. illudens.",
    "bioluminescent": True
},
{
    "id": "omphalotus-nidiformis",
    "name": "Ghost Fungus",
    "scientific_name": "Omphalotus nidiformis",
    "aliases": [
        "ghost fungus",
        "australian ghost fungus"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "funnel",
            "flat"
        ],
        "colors": [
            "white",
            "cream",
            "brown",
            "purple"
        ],
        "diameter_cm": [
            5,
            25
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "close",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "autumn",
        "winter",
        "spring"
    ],
    "distribution": "Australia (and nearby regions)",
    "regions": [
        "oceania"
    ],
    "description": "Striking Australian Omphalotus that can appear pale, brown, or lilac-tinged. Famous for intense green bioluminescence of the gills at night. Toxic if eaten — educational glow species, not food.",
    "lookalikes": [
        {
            "name": "Pleurotus ostreatus (Oyster Mushroom)",
            "distinguish": "Oysters lack the strong night glow of ghost fungus and differ in ecology/range; never rely on glow alone for ID."
        }
    ],
    "fun_fact": "One of the brightest large bioluminescent mushrooms — night photos often look unreal.",
    "bioluminescent": True
},
{
    "id": "omphalotus-japonicus",
    "name": "Tsukiyotake",
    "scientific_name": "Omphalotus japonicus",
    "aliases": [
        "tsukiyotake",
        "moon-night mushroom",
        "lampteromyces japonicus"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "olive",
            "purple"
        ],
        "diameter_cm": [
            5,
            20
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "close",
        "colors": [
            "cream",
            "yellow"
        ]
    },
    "stem": {
        "colors": [
            "brown",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "autumn"
    ],
    "distribution": "Japan and East Asia",
    "regions": [
        "asia"
    ],
    "description": "East Asian jack-o'-lantern relative (formerly Lampteromyces). Causes serious GI poisoning and is a known dangerous lookalike of edible wood-dwellers in Japan. Gills can luminesce. Not for consumption.",
    "lookalikes": [
        {
            "name": "Lentinula edodes (Shiitake)",
            "distinguish": "Shiitake has white gills that are not decurrent the same way, different odor/texture, and is cultivated on logs — do not confuse wild lookalikes."
        },
        {
            "name": "Pleurotus ostreatus (Oyster Mushroom)",
            "distinguish": "Oysters are typically paler-gilled shelf clusters without the toxic Omphalotus chemistry."
        }
    ],
    "fun_fact": "The Japanese name roughly nods to 'moonlight' — a tip to its night glow.",
    "bioluminescent": True
},
{
    "id": "panellus-stipticus",
    "name": "Bitter Oyster",
    "scientific_name": "Panellus stipticus",
    "aliases": [
        "luminescent panellus",
        "astringent panus",
        "bitter oysterling"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "kidney",
            "fan",
            "convex"
        ],
        "colors": [
            "tan",
            "brown",
            "cream"
        ],
        "diameter_cm": [
            1,
            4
        ]
    },
    "gills": {
        "attachment": "adnate",
        "spacing": "close",
        "colors": [
            "cream",
            "tan"
        ]
    },
    "stem": {
        "colors": [
            "tan"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn",
        "winter",
        "year-round"
    ],
    "distribution": "Northern Hemisphere, widespread on hardwood",
    "regions": [
        "north-america",
        "europe",
        "asia"
    ],
    "description": "Small, tough, kidney-shaped oysterling on dead hardwood. Very bitter/astringent and not eaten. Famous because North American populations often show strong green gill bioluminescence in the dark.",
    "lookalikes": [
        {
            "name": "Schizophyllum commune (Split Gill)",
            "distinguish": "Split gill has fuzzy, longitudinally split gill folds and different texture."
        },
        {
            "name": "Crepidotus species",
            "distinguish": "Usually browner spore prints and lack the classic bitter-oyster luminescence story."
        }
    ],
    "fun_fact": "A go-to species for demonstrating foxfire — bring a dark box and give your eyes a few minutes.",
    "bioluminescent": True
},
{
    "id": "mycena-chlorophos",
    "name": "Green Pepe",
    "scientific_name": "Mycena chlorophos",
    "aliases": [
        "glowing mushroom",
        "green pepe",
        "phosphorescent mycena"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "conical",
            "bell",
            "convex"
        ],
        "colors": [
            "brown",
            "gray",
            "white"
        ],
        "diameter_cm": [
            1,
            3
        ]
    },
    "gills": {
        "attachment": "adnate",
        "spacing": "close",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "brown"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn",
        "summer"
    ],
    "distribution": "Subtropical Asia and Pacific islands; locally famous in Japan/Taiwan etc.",
    "regions": [
        "asia",
        "oceania"
    ],
    "description": "Delicate Mycena whose fruit bodies emit a clear green glow in darkness, especially in humid subtropical forests. Too small and fragile for food use; treated as inedible. A flagship bioluminescent mushroom in popular science and tourism night walks.",
    "lookalikes": [
        {
            "name": "Other small Mycena species",
            "distinguish": "Most Mycena do not glow; night observation and local range matter. Never eat tiny white-spored woodland mushrooms."
        }
    ],
    "fun_fact": "Often featured in night-forest tourism — the glow is brightest on fresh, moist caps.",
    "bioluminescent": True
},
{
    "id": "neonothopanus-nambi",
    "name": "Neonothopanus nambi",
    "scientific_name": "Neonothopanus nambi",
    "aliases": [
        "nambi neonothopanus",
        "bioluminescent neonothopanus"
    ],
    "edibility": "unknown",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "yellow",
            "orange"
        ],
        "diameter_cm": [
            2,
            8
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "close",
        "colors": [
            "cream",
            "yellow"
        ]
    },
    "stem": {
        "colors": [
            "brown",
            "yellow"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "summer"
    ],
    "distribution": "Southeast Asia and tropical regions (reported widely in bioluminescence literature)",
    "regions": [
        "asia"
    ],
    "description": "Tropical bioluminescent mushroom used in modern fungal light research (including engineered glow plants/fungal enzyme work). Not a culinary species — educational/scientific interest only.",
    "lookalikes": [
        {
            "name": "Neonothopanus gardneri",
            "distinguish": "Different continent/range; both glow and should not be eaten casually."
        }
    ],
    "fun_fact": "Its luciferase system helped inspire high-profile 'glowing plant' and synthetic-biology glow projects.",
    "bioluminescent": True
},
{
    "id": "filoboletus-manipularis",
    "name": "Filoboletus manipularis",
    "scientific_name": "Filoboletus manipularis",
    "aliases": [
        "poroid mycena",
        "bioluminescent filoboletus"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "convex",
            "bell"
        ],
        "colors": [
            "white",
            "cream",
            "brown"
        ],
        "diameter_cm": [
            1,
            4
        ]
    },
    "gills": {
        "attachment": "adnate",
        "spacing": "close",
        "colors": [
            "white"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "summer"
    ],
    "distribution": "Tropical Asia, Australasia, and Pacific",
    "regions": [
        "asia",
        "oceania"
    ],
    "description": "Small tropical wood-roting mushroom (poroid/gill-like hymenium depending on treatment) known for bioluminescence. Too small and unestablished for food; enjoy as a night-forest curiosity.",
    "lookalikes": [
        {
            "name": "Mycena chlorophos",
            "distinguish": "Different fruit-body architecture and local species concepts; both may glow in tropical night forests."
        }
    ],
    "fun_fact": "Another reminder that fungal night-lights evolved multiple times across the tropics.",
    "bioluminescent": True
},
{
    "id": "mycena-luxaeterna",
    "name": "Eternal Light Mycena",
    "scientific_name": "Mycena luxaeterna",
    "aliases": [
        "eternal light",
        "lux aeterna mycena"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "conical",
            "bell"
        ],
        "colors": [
            "brown",
            "gray"
        ],
        "diameter_cm": [
            0.5,
            2
        ]
    },
    "gills": {
        "attachment": "adnate",
        "spacing": "close",
        "colors": [
            "white"
        ]
    },
    "stem": {
        "colors": [
            "brown",
            "yellow"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "summer"
    ],
    "distribution": "Atlantic Forest, Brazil (described from São Paulo state)",
    "regions": [
        "south-america"
    ],
    "description": "Minute Brazilian Mycena named for persistent glow ('eternal light'). Scientifically famous more than commonly encountered. Not edible.",
    "lookalikes": [
        {
            "name": "Other tiny Mycena",
            "distinguish": "Requires specialist keys and often microscopy; glow helps but is not unique to one species worldwide."
        }
    ],
    "fun_fact": "Described in the 2010s as part of a wave of newly documented Brazilian glowing Mycena.",
    "bioluminescent": True
},
{
    "id": "imleria-badia",
    "name": "Bay Bolete",
    "scientific_name": "Imleria badia",
    "aliases": [
        "boletus badius",
        "bay bolete",
        "xerocomus badius"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "bay",
            "chestnut"
        ],
        "diameter_cm": [
            4,
            15
        ]
    },
    "gills": {
        "attachment": "adnate",
        "spacing": "n/a",
        "colors": [
            "yellow",
            "olive"
        ]
    },
    "stem": {
        "colors": [
            "brown",
            "yellow"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "olive-brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Europe and Northern Hemisphere conifer/mixed woods",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "Popular edible bolete with a bay-brown cap and yellow pores that often blue slowly when bruised. Mycorrhizal with conifers and some hardwoods. Still confirm pores (not gills) and learn bitter/toxic bolete lookalikes before any meal.",
    "lookalikes": [
        {
            "name": "Tylopilus felleus (Bitter Bolete)",
            "distinguish": "Pinkish pores and intensely bitter taste — spit test on a tiny nibble of pore surface is a classic field check (do not swallow)."
        },
        {
            "name": "Boletus edulis (King Bolete)",
            "distinguish": "Usually thicker white netted stipe and milder pore bruising behavior."
        }
    ],
    "fun_fact": "Long filed under Boletus/Xerocomus; modern names settle it in Imleria.",
    "host_trees": [
        "oak",
        "pine",
        "beech",
        "spruce",
        "hardwoods",
        "conifers"
    ]
},
{
    "id": "strobilomyces-strobilaceus",
    "name": "Old Man of the Woods",
    "scientific_name": "Strobilomyces strobilaceus",
    "aliases": [
        "old man of the woods",
        "strobilomyces floccopus"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex"
        ],
        "colors": [
            "gray",
            "black",
            "brown"
        ],
        "diameter_cm": [
            4,
            15
        ]
    },
    "gills": {
        "attachment": "adnate",
        "spacing": "n/a",
        "colors": [
            "white",
            "gray",
            "black"
        ]
    },
    "stem": {
        "colors": [
            "gray",
            "black"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "blackish",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere hardwood/conifer woods",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "Unmistakable shaggy gray-black bolete with woolly scales and darkening flesh. Edible when young and properly cooked, but often skipped because of looks and variable quality. Great teaching species for bolete diversity.",
    "lookalikes": [
        {
            "name": "Other Strobilomyces species",
            "distinguish": "Several look similar regionally; check local keys for North American segregates."
        }
    ],
    "fun_fact": "The pinecone-like cap scales inspired both the common name and Strobilomyces ('pinecone fungus').",
    "host_trees": [
        "oak",
        "pine",
        "beech",
        "hardwoods"
    ]
},
{
    "id": "cyclocybe-aegerita",
    "name": "Pioppino",
    "scientific_name": "Cyclocybe aegerita",
    "aliases": [
        "pioppino",
        "piopparello",
        "black poplar mushroom",
        "agrodcybe aegerita",
        "cyclocybe cylindracea"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan",
            "white"
        ],
        "diameter_cm": [
            3,
            12
        ]
    },
    "gills": {
        "attachment": "adnate",
        "spacing": "close",
        "colors": [
            "white",
            "brown"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "brown"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "brown",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "spring",
        "autumn"
    ],
    "distribution": "Southern Europe, widely cultivated; related poplar-associated taxa elsewhere",
    "regions": [
        "europe",
        "asia",
        "global"
    ],
    "description": "Choice cultivated mushroom (pioppino) associated with poplar and other hardwoods. Firm texture and nutty flavor. Wild lookalikes exist — cultivated specimens are the safe culinary default.",
    "lookalikes": [
        {
            "name": "Kuehneromyces mutabilis (Sheathed Woodtuft)",
            "distinguish": "Smaller clustered woodtuft with different ring/stem hygrophany; careful ID needed in the wild."
        },
        {
            "name": "Galerina marginata (Funeral Bell)",
            "distinguish": "Deadly small brown wood mushroom — never casually eat little brown mushrooms on wood."
        }
    ],
    "fun_fact": "A staple of Italian markets long before it became a global specialty-cultivation crop."
},
{
    "id": "hypsizygus-tessellatus",
    "name": "Beech Mushroom",
    "scientific_name": "Hypsizygus tessellatus",
    "aliases": [
        "buna-shimeji",
        "beech mushroom",
        "brown beech",
        "hypsizygus marmoreus"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "convex"
        ],
        "colors": [
            "brown",
            "tan",
            "white"
        ],
        "diameter_cm": [
            2,
            7
        ]
    },
    "gills": {
        "attachment": "adnate",
        "spacing": "close",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "autumn"
    ],
    "distribution": "East Asia in the wild; globally cultivated",
    "regions": [
        "asia",
        "global"
    ],
    "description": "Popular cultivated 'shimeji' / beech mushroom with tight clusters and crisp texture when cooked. Mildly bitter raw — always cook. Wild Hypsizygus exist but grocery cultivated forms dominate kitchens.",
    "lookalikes": [
        {
            "name": "Hypsizygus ulmarius (Elm Oyster)",
            "distinguish": "Larger, often solitary/few on elm and other hardwoods; different market form."
        },
        {
            "name": "Lyophyllum decastes (Fried Chicken Mushroom)",
            "distinguish": "Grows in soil clusters, not the classic cultivated beech-mushroom look."
        }
    ],
    "fun_fact": "Brown and white beech mushrooms are among the most common specialty mushrooms in East Asian cuisine abroad."
},
{
    "id": "hypsizygus-ulmarius",
    "name": "Elm Oyster",
    "scientific_name": "Hypsizygus ulmarius",
    "aliases": [
        "elm oyster",
        "oyster mushroom lookalike",
        "lyophyllum ulmarium"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "white",
            "cream",
            "tan"
        ],
        "diameter_cm": [
            5,
            20
        ]
    },
    "gills": {
        "attachment": "adnate",
        "spacing": "close",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "autumn",
        "spring"
    ],
    "distribution": "Northern Hemisphere on hardwoods (classically elm)",
    "regions": [
        "north-america",
        "europe",
        "asia"
    ],
    "description": "Large pale wood-dwelling mushroom often compared to oysters but in Hypsizygus. Edible when young and well cooked; confirm ID carefully among white wood mushrooms.",
    "lookalikes": [
        {
            "name": "Pleurotus ostreatus (Oyster Mushroom)",
            "distinguish": "True oysters usually more clearly eccentric/lateral-stemmed shelves with decurrent gills."
        },
        {
            "name": "Pleurocybella porrigens (Angel Wings)",
            "distinguish": "Thinner pure-white shelves on conifers; associated with serious poisonings in some contexts — know your trees."
        }
    ],
    "fun_fact": "Despite the 'oyster' nickname, it is more closely allied with the beech-mushroom group than Pleurotus."
},
{
    "id": "pleurotus-djamor",
    "name": "Pink Oyster",
    "scientific_name": "Pleurotus djamor",
    "aliases": [
        "pink oyster",
        "salmon oyster",
        "flamingo oyster"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "fan",
            "shelf",
            "convex"
        ],
        "colors": [
            "pink",
            "salmon",
            "orange"
        ],
        "diameter_cm": [
            2,
            10
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "close",
        "colors": [
            "pink",
            "white"
        ]
    },
    "stem": {
        "colors": [
            "pink",
            "white"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "lilac-gray",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "year-round"
    ],
    "distribution": "Pantropical wild; globally cultivated",
    "regions": [
        "global",
        "asia",
        "south-america",
        "africa"
    ],
    "description": "Vivid pink cultivated oyster mushroom with a delicate shelf form and seafood-like aroma when cooked. Color fades with heat. Easy grower on straw and hardwood sawdust.",
    "lookalikes": [
        {
            "name": "Pleurotus ostreatus (Oyster Mushroom)",
            "distinguish": "Usually gray/tan/blue, not neon pink; same general oyster architecture."
        },
        {
            "name": "Omphalotus species (Jack-o'-lanterns)",
            "distinguish": "Toxic, typically deeper orange clusters on stumps with True gills that may glow — not cultivated pink oysters."
        }
    ],
    "fun_fact": "One of the most photogenic gourmet mushrooms — Instagram famous before dinner famous."
},
{
    "id": "laetiporus-cincinnatus",
    "name": "White-pored Chicken of the Woods",
    "scientific_name": "Laetiporus cincinnatus",
    "aliases": [
        "white pored chicken",
        "laetiporus cincinnatus",
        "chicken of the woods white pore"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "shelf",
            "rosette"
        ],
        "colors": [
            "orange",
            "salmon",
            "white"
        ],
        "diameter_cm": [
            10,
            40
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "orange"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Eastern North America, often at oak bases",
    "regions": [
        "north-america"
    ],
    "description": "Chicken-of-the-woods look with white pores and often a rosette at the base of hardwoods (especially oak). Choice edible for many when young and cooked thoroughly; some people still get GI upset — try a small portion first. Never eat from conifers or old crumbly specimens.",
    "lookalikes": [
        {
            "name": "Laetiporus sulphureus (Chicken of the Woods)",
            "distinguish": "Yellow pores and typically more bracket-like on trunks; still cook well and know host tree."
        },
        {
            "name": "Omphalotus illudens (Eastern Jack-o'-lantern)",
            "distinguish": "Has True gills, not pores — critical chicken vs jack separation."
        }
    ],
    "fun_fact": "Many eastern foragers consider the white-pored form the tastiest 'chicken'."
},
{
    "id": "craterellus-tubaeformis",
    "name": "Yellowfoot",
    "scientific_name": "Craterellus tubaeformis",
    "aliases": [
        "yellowfoot",
        "winter chanterelle",
        "funnel chanterelle",
        "cantharellus tubaeformis"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "funnel",
            "vase"
        ],
        "colors": [
            "brown",
            "yellow",
            "tan"
        ],
        "diameter_cm": [
            1,
            6
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "distant",
        "colors": [
            "gray",
            "yellow"
        ]
    },
    "stem": {
        "colors": [
            "yellow",
            "orange"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "pale yellow",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "autumn",
        "winter"
    ],
    "distribution": "Northern Hemisphere mossy conifer woods",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "Choice late-season chanterelle relative with a hollow yellow stem and brownish funnel cap. Excellent in sautés and soups. Learn the blunt ridge hymenium of the chanterelle group versus True gills.",
    "lookalikes": [
        {
            "name": "Craterellus cornucopioides (Black Trumpet)",
            "distinguish": "Much darker, thinner trumpet without the bright yellow foot."
        },
        {
            "name": "Toxic small brown mushrooms",
            "distinguish": "Anything with True sharp gills and without the hollow yellow foot/chanterelle ridges is out."
        }
    ],
    "fun_fact": "A winter-forager favorite — often still fruiting after frosts when summer mushrooms are long gone.",
    "host_trees": [
        "pine",
        "beech",
        "fir",
        "spruce",
        "hemlock"
    ]
},
{
    "id": "cantharellus-formosus",
    "name": "Pacific Golden Chanterelle",
    "scientific_name": "Cantharellus formosus",
    "aliases": [
        "pacific golden chanterelle",
        "northwest chanterelle"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "convex",
            "funnel",
            "wavy"
        ],
        "colors": [
            "orange",
            "yellow",
            "gold"
        ],
        "diameter_cm": [
            3,
            14
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "distant",
        "colors": [
            "yellow",
            "orange"
        ]
    },
    "stem": {
        "colors": [
            "yellow",
            "white"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "yellow",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "autumn",
        "winter"
    ],
    "distribution": "Pacific Northwest of North America",
    "regions": [
        "north-america"
    ],
    "description": "The iconic PNW golden chanterelle — choice edible with fruity aroma and blunt forked ridges. State mushroom of Oregon. Still separate carefully from western jack-o'-lanterns and other orange lookalikes.",
    "lookalikes": [
        {
            "name": "Omphalotus olivascens (Western Jack-o'-lantern)",
            "distinguish": "Sharp True gills, dense clusters on wood, can glow — not soil-growing chanterelle ridges."
        },
        {
            "name": "Turbinellus floccosus (Scaly Vase)",
            "distinguish": "Scaly vase chanterelle relative; different texture and often causes GI upset for many people."
        }
    ],
    "fun_fact": "Oregon made this species its official state mushroom.",
    "host_trees": [
        "fir",
        "spruce",
        "hemlock",
        "douglas-fir"
    ]
},
{
    "id": "hypholoma-lateritium",
    "name": "Brick Cap",
    "scientific_name": "Hypholoma lateritium",
    "aliases": [
        "brick cap",
        "brick tuft",
        "hypholoma sublateritium"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "red",
            "brick",
            "orange",
            "brown"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "adnate",
        "spacing": "close",
        "colors": [
            "yellow",
            "olive",
            "purple-brown"
        ]
    },
    "stem": {
        "colors": [
            "yellow",
            "brown"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "purple-brown",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "autumn"
    ],
    "distribution": "Northern Hemisphere hardwood stumps and logs",
    "regions": [
        "north-america",
        "europe",
        "asia"
    ],
    "description": "Brick-red clustered wood mushroom. Considered edible when thoroughly cooked by some traditions, but easy to confuse with sulfur tuft and other wood-rotting LBMs — many guides urge caution or avoidance. Not a beginner edible.",
    "lookalikes": [
        {
            "name": "Hypholoma fasciculare (Sulfur Tuft)",
            "distinguish": "More greenish-yellow gills, very bitter, poisonous — do not eat."
        },
        {
            "name": "Galerina marginata (Funeral Bell)",
            "distinguish": "Deadly; smaller brown caps on wood with rusty spore print — never guess clustered brown wood mushrooms."
        }
    ],
    "fun_fact": "The brick-red cap color is the field clue in the name — still not enough alone for a meal."
},
{
    "id": "paxillus-involutus",
    "name": "Brown Roll-rim",
    "scientific_name": "Paxillus involutus",
    "aliases": [
        "brown roll rim",
        "common roll-rim",
        "poison pax"
    ],
    "edibility": "deadly",
    "cap": {
        "shape": [
            "convex",
            "flat",
            "funnel"
        ],
        "colors": [
            "brown",
            "tan",
            "olive"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "close",
        "colors": [
            "yellow",
            "brown"
        ]
    },
    "stem": {
        "colors": [
            "brown",
            "tan"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere, common with birch and other trees",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "Once eaten in parts of Europe after boiling, now recognized as dangerously toxic: can trigger immune-mediated hemolysis after repeated meals, sometimes fatal. Inrolled cap margin and brown staining gills are classic. Do not eat — ever.",
    "lookalikes": [
        {
            "name": "Lactarius / milkcaps",
            "distinguish": "Milkcaps exude latex; roll-rim does not."
        },
        {
            "name": "Other brown decurrent terrestrial mushrooms",
            "distinguish": "Spore print, lack of milk, and inrolled margin help — but the safety rule is simple: do not eat Paxillus."
        }
    ],
    "fun_fact": "A textbook case of 'traditional edible' overturned by modern toxicology.",
    "host_trees": [
        "oak",
        "pine",
        "birch",
        "poplar",
        "willow"
    ]
},
{
    "id": "tylopilus-felleus",
    "name": "Bitter Bolete",
    "scientific_name": "Tylopilus felleus",
    "aliases": [
        "bitter bolete",
        "bitter tylopilus",
        "boletus felleus"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan",
            "gray"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "adnate",
        "spacing": "n/a",
        "colors": [
            "white",
            "pink"
        ]
    },
    "stem": {
        "colors": [
            "brown",
            "tan"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "pinkish brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere woods",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "King-bolete lookalike with pink pores (with age) and a strongly bitter taste that ruins a dish. Not considered poisonous in the classic sense, but inedible and a notorious porcini trap. Taste a tiny pore scrap and spit — bitterness is diagnostic.",
    "lookalikes": [
        {
            "name": "Boletus edulis (King Bolete)",
            "distinguish": "Mild/nutty taste, white pores when young becoming olive — not pink and not bitter."
        },
        {
            "name": "Imleria badia (Bay Bolete)",
            "distinguish": "Yellow pores that blue; not intensely bitter."
        }
    ],
    "fun_fact": "One bitter fruit body can spoil an entire pan of mixed boletes — veterans always check.",
    "host_trees": [
        "oak",
        "pine",
        "beech",
        "hemlock",
        "hardwoods",
        "conifers"
    ]
},
{
    "id": "clitopilus-prunulus",
    "name": "The Miller",
    "scientific_name": "Clitopilus prunulus",
    "aliases": [
        "the miller",
        "sweetbread mushroom",
        "clitopilus prunulus"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat",
            "wavy"
        ],
        "colors": [
            "white",
            "gray",
            "cream"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "close",
        "colors": [
            "white",
            "pink"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "pink",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Europe and other temperate regions",
    "regions": [
        "europe",
        "north-america"
    ],
    "description": "Edible pale mushroom with a strong farinaceous (mealy/cucumber-flour) odor — the 'miller' scent. Pink spore print and decurrent gills. Mistakes with white Clitocybe / other pale mushrooms can be dangerous; odor + spore print matter.",
    "lookalikes": [
        {
            "name": "Clitocybe rivulosa / dealbata group",
            "distinguish": "Toxic white grassland clitocybes; different habitat/odor and white spore print."
        },
        {
            "name": "Entoloma species",
            "distinguish": "Many Entoloma are toxic; pink spores alone are not a green light."
        }
    ],
    "fun_fact": "The mealy 'fresh flour' smell is so distinctive that old field guides treat it as a primary key character."
},
{
    "id": "polyozellus-multiplex",
    "name": "Blue Chanterelle",
    "scientific_name": "Polyozellus multiplex",
    "aliases": [
        "blue chanterelle",
        "clustered blue chanterelle",
        "polyozellus"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "funnel",
            "clustered"
        ],
        "colors": [
            "blue",
            "purple",
            "black"
        ],
        "diameter_cm": [
            2,
            10
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "close",
        "colors": [
            "blue",
            "purple"
        ]
    },
    "stem": {
        "colors": [
            "blue",
            "purple"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Western and northern North America, East Asia; conifer forests",
    "regions": [
        "north-america",
        "asia"
    ],
    "description": "Deep blue-violet clustered chanterelle-like mushroom of conifer forests. Edible and choice for some, but uncommon enough that many foragers leave it. Confirm the clustered blue vases and white spores.",
    "lookalikes": [
        {
            "name": "Craterellus cornucopioides (Black Trumpet)",
            "distinguish": "Usually grayer/blacker trumpets without the rich blue-violet flesh tones."
        },
        {
            "name": "Gomphus clavatus (Pig's Ear)",
            "distinguish": "More violet-tan pig's-ear clubs, different structure."
        }
    ],
    "fun_fact": "One of the few truly blue-looking 'chanterelle-ish' mushrooms — a PNW and montane prize photo subject.",
    "host_trees": [
        "fir",
        "spruce",
        "hemlock",
        "conifers"
    ]
},
{
    "id": "gomphus-clavatus",
    "name": "Pig's Ear",
    "scientific_name": "Gomphus clavatus",
    "aliases": [
        "pig's ear",
        "violet chanterelle",
        "gomphus clavatus"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "funnel",
            "club",
            "vase"
        ],
        "colors": [
            "purple",
            "tan",
            "lilac"
        ],
        "diameter_cm": [
            4,
            15
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "close",
        "colors": [
            "purple",
            "lilac",
            "tan"
        ]
    },
    "stem": {
        "colors": [
            "tan",
            "purple"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "yellow-brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere conifer forests",
    "regions": [
        "north-america",
        "europe",
        "asia"
    ],
    "description": "Chunky violet-tan vase mushroom (pig's ear) related to chanterelles/gomphoids. Edible when young and clean, though quality varies and it can be buggy. Not as universally praised as True golden chanterelles.",
    "lookalikes": [
        {
            "name": "Turbinellus floccosus (Scaly Vase Chanterelle)",
            "distinguish": "Scaly orange vase; causes GI upset for many people."
        },
        {
            "name": "Polyozellus multiplex (Blue Chanterelle)",
            "distinguish": "Deeper blue-black clustered form."
        }
    ],
    "fun_fact": "The wrinkled, folded hymenium looks more like a wrinkled pig's ear than plate gills — hence the name.",
    "host_trees": [
        "fir",
        "spruce",
        "hemlock",
        "conifers"
    ]
},
{
    "id": "suillus-spraguei",
    "name": "Painted Suillus",
    "scientific_name": "Suillus spraguei",
    "aliases": [
        "painted bolete",
        "suillus pictus",
        "painted suillus"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex"
        ],
        "colors": [
            "red",
            "pink",
            "yellow"
        ],
        "diameter_cm": [
            3,
            12
        ]
    },
    "gills": {
        "attachment": "adnate",
        "spacing": "n/a",
        "colors": [
            "yellow"
        ]
    },
    "stem": {
        "colors": [
            "yellow",
            "red"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Eastern North America with white pine",
    "regions": [
        "north-america"
    ],
    "description": "Beautiful red-scaly suillus tied to eastern white pine. Edible after peeling the slimy/scaly cuticle for many cooks; like other Suillus, quality is best young. Confirm pine association and pore surface.",
    "lookalikes": [
        {
            "name": "Other Suillus species",
            "distinguish": "Host tree and cap scale pattern separate painted suillus from slippery jacks and friends."
        }
    ],
    "fun_fact": "A white-pine specialist — if there's no Pinus strobus around, rethink the ID.",
    "host_trees": [
        "pine"
    ]
},
{
    "id": "mycena-leaiana",
    "name": "Orange Mycena",
    "scientific_name": "Mycena leaiana",
    "aliases": [
        "orange mycena",
        "lea's mycena"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "convex",
            "bell"
        ],
        "colors": [
            "orange"
        ],
        "diameter_cm": [
            1,
            4
        ]
    },
    "gills": {
        "attachment": "adnate",
        "spacing": "close",
        "colors": [
            "orange",
            "yellow"
        ]
    },
    "stem": {
        "colors": [
            "orange"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "spring",
        "summer",
        "autumn"
    ],
    "distribution": "Eastern North America on hardwood logs",
    "regions": [
        "north-america"
    ],
    "description": "Vivid orange clustered Mycena on hardwood logs. Not considered edible (small, insubstantial, and Mycena as a group is a minefield). A favorite teaching and photography species.",
    "lookalikes": [
        {
            "name": "Mycena luxaeterna / other Mycena",
            "distinguish": "Most lack this intense pure orange; range and wood host help."
        },
        {
            "name": "Hygrocybe / waxcaps",
            "distinguish": "Usually terrestrial in grass/moss, not dense on hardwood logs."
        }
    ],
    "fun_fact": "One of the easiest Mycena to recognize from across a trail — a neon orange log beacon."
},
{
    "id": "volvariella-volvacea",
    "name": "Paddy Straw Mushroom",
    "scientific_name": "Volvariella volvacea",
    "aliases": [
        "straw mushroom",
        "paddy straw",
        "chinese mushroom"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "conical",
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "gray",
            "white"
        ],
        "diameter_cm": [
            4,
            12
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "close",
        "colors": [
            "white",
            "pink"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": False,
        "volva": True
    },
    "spore_print": "pink",
    "habitat": "grassland",
    "substrate": "other",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "summer"
    ],
    "distribution": "East and Southeast Asia; cultivated on rice straw worldwide in warm climates",
    "regions": [
        "asia",
        "global"
    ],
    "description": "Classic cultivated straw mushroom of Asian cuisine, sold fresh or canned. Has a volva and pink spores. Wild collection is risky because deadly Amanitas also have volvas — never treat a wild volva+free-gills mushroom as straw mushroom without expert certainty.",
    "lookalikes": [
        {
            "name": "Amanita phalloides (Death Cap)",
            "distinguish": "White spore print, usually different habitat, partial veil ring often present — deadly. Spore print color is critical."
        },
        {
            "name": "Amanita bisporigera (Destroying Angel)",
            "distinguish": "Pure white, white spores, deadly; not a straw-bed cultivated mushroom."
        }
    ],
    "fun_fact": "One of the few first-tier commercial mushrooms that still often appears in grocery stores only in canned form outside Asia."
},
{
    "id": "amanita-vaginata",
    "name": "Grisette",
    "scientific_name": "Amanita vaginata",
    "aliases": [
        "grisette",
        "grisette amanita"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat",
            "umbo"
        ],
        "colors": [
            "gray",
            "brown",
            "orange"
        ],
        "diameter_cm": [
            4,
            12
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "close",
        "colors": [
            "white"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "gray"
        ],
        "ring": False,
        "volva": True
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere (species complex)",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "Elegant ringless Amanita with a sac-like volva and often striate cap margin. Some traditional cuisines eat well-cooked grisettes, but Amanita eating is inherently high-risk and not recommended for beginners — deadly white Amanitas are in the same genus. Educational entry, not a beginner food green light.",
    "lookalikes": [
        {
            "name": "Amanita fulva (Tawny Grisette)",
            "distinguish": "Tawny-orange cap tones; same ringless volva pattern."
        },
        {
            "name": "Amanita bisporigera / phalloides group",
            "distinguish": "Usually with a ring (partial veil) when intact; still — never casual-eat white-spored volva mushrooms."
        }
    ],
    "fun_fact": "Grisettes are a whole complex — many regional names hide multiple look-alike species.",
    "host_trees": [
        "oak",
        "pine",
        "birch",
        "beech",
        "hardwoods"
    ]
},
{
    "id": "hygrocybe-conica",
    "name": "Witch's Hat",
    "scientific_name": "Hygrocybe conica",
    "aliases": [
        "witch's hat",
        "conical waxcap",
        "blackening waxcap"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "conical",
            "bell"
        ],
        "colors": [
            "red",
            "orange",
            "yellow",
            "black"
        ],
        "diameter_cm": [
            1,
            5
        ]
    },
    "gills": {
        "attachment": "adnexed",
        "spacing": "close",
        "colors": [
            "yellow",
            "orange",
            "white"
        ]
    },
    "stem": {
        "colors": [
            "yellow",
            "orange",
            "red"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "grassland",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Widespread in grasslands and mossy lawns, Northern Hemisphere and beyond",
    "regions": [
        "europe",
        "north-america",
        "asia",
        "oceania"
    ],
    "description": "Pointy waxcap that blackens with age or handling. Not considered a good edible (and waxcaps are often conservation-priority in unimproved grasslands). Leave for photos and habitat value.",
    "lookalikes": [
        {
            "name": "Other Hygrocybe waxcaps",
            "distinguish": "Color, blackening reaction, and ecology separate species; many are uncommon habitat specialists."
        }
    ],
    "fun_fact": "The dramatic blackening earned it a witchy common name across several languages."
},
{
    "id": "cortinarius-armillatus",
    "name": "Red-banded Webcap",
    "scientific_name": "Cortinarius armillatus",
    "aliases": [
        "bracelet cort",
        "red-banded cort",
        "bracelet cortinarius"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "orange",
            "brown",
            "rusty"
        ],
        "diameter_cm": [
            5,
            12
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "close",
        "colors": [
            "cinnamon",
            "rusty"
        ]
    },
    "stem": {
        "colors": [
            "pale",
            "brown",
            "orange"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "rusty-brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "late summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere birch and mixed woods",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "A stocky birch associate with a rusty-orange to brownish cap and one or more bright reddish-orange bands (bracelets) on the stem from the cortina veil. Sometimes listed as edible in older guides, but it contains mycotoxins, can be confused with deadly orellanine webcaps, and is treated here as poisonous — never eat Cortinarius on app-level ID.",
    "lookalikes": [
        {
            "name": "Cortinarius rubellus (Deadly Webcap)",
            "distinguish": "DEADLY orellanine species; usually more uniformly orange-rusty without clean red bracelet bands, and associated with conifers/birch in acidic ground — never gamble on banded corts."
        },
        {
            "name": "Cortinarius triumphans (Birch Webcap)",
            "distinguish": "Yellowish cap and yellow stem girdles rather than red-orange bracelets; also a birch associate and not a safe edible ID."
        }
    ],
    "fun_fact": "Those red stem 'bracelets' are leftover cortina veil tissue — the same cobweb that dusts young Cortinarius gills with rusty spores.",
    "host_trees": [
        "birch"
    ]
},
{
    "id": "cortinarius-semisanguineus",
    "name": "Surprise Webcap",
    "scientific_name": "Cortinarius semisanguineus",
    "aliases": [
        "red-gilled webcap",
        "surprise cort"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "ochre",
            "olive"
        ],
        "diameter_cm": [
            2,
            7
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "close",
        "colors": [
            "red",
            "blood-red",
            "rusty"
        ]
    },
    "stem": {
        "colors": [
            "yellow",
            "ochre",
            "brown"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "rusty-brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "late summer",
        "autumn"
    ],
    "distribution": "Northern conifer woods and plantations",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "A medium dermocybe-type webcap with a dull ochre to olive-brown cap that hides a shock of blood-red young gills — the 'surprise' in the common name. Mycorrhizal with conifers. Poisonous / not for the table; several red-gilled Cortinarius are toxic and the genus includes deadly species.",
    "lookalikes": [
        {
            "name": "Cortinarius sanguineus (Bloodred Webcap)",
            "distinguish": "Entire fruitbody is deep blood-red, not just the gills; same 'do not eat' rule."
        },
        {
            "name": "Cortinarius cinnamomeus (Cinnamon Webcap)",
            "distinguish": "More cinnamon-orange overall with yellow-orange (not blood-red) young gills."
        }
    ],
    "fun_fact": "Dyers prize this group: the red gills and flesh yield strong textile pigments even though the mushrooms themselves are not food.",
    "host_trees": [
        "pine",
        "spruce",
        "conifers"
    ]
},
{
    "id": "cortinarius-iodes",
    "name": "Spotted Cort",
    "scientific_name": "Cortinarius iodes",
    "aliases": [
        "viscid violet cort",
        "spotted cortinarius"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "convex",
            "bell"
        ],
        "colors": [
            "purple",
            "violet",
            "yellow"
        ],
        "diameter_cm": [
            2,
            6
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "close",
        "colors": [
            "violet",
            "rusty",
            "brown"
        ]
    },
    "stem": {
        "colors": [
            "purple",
            "violet",
            "lilac"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "rusty-brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Eastern and central North America; also reported in northern Asia",
    "regions": [
        "north-america",
        "asia"
    ],
    "description": "A small, slimy purple webcap that develops yellowish spots and streaks on the sticky cap as it ages — a classic eastern hardwood-forest Cortinarius. Gills start violet and rust over with spores. Inedible; bitter lookalikes exist and purple Cortinarius are never a beginner edible.",
    "lookalikes": [
        {
            "name": "Cortinarius iodeoides",
            "distinguish": "Very similar slimy purple cort; cap cuticle tastes distinctly bitter (C. iodes is mild to only slightly bitter)."
        },
        {
            "name": "Cortinarius violaceus (Violet Webcap)",
            "distinguish": "Dry, velvety deep violet (not slimy/spotted) and usually larger."
        },
        {
            "name": "Lepista nuda (Wood Blewit)",
            "distinguish": "Pinkish-buff spore print, no cortina, not slimy-spotted purple."
        }
    ],
    "fun_fact": "Those yellow freckles on a purple slimy cap are one of the few Cortinarius field marks beginners can actually remember.",
    "host_trees": [
        "oak",
        "hardwoods"
    ]
},
{
    "id": "cortinarius-traganus",
    "name": "Gassy Webcap",
    "scientific_name": "Cortinarius traganus",
    "aliases": [
        "lilac webcap",
        "lilac conifer cort",
        "gassy cort"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "lilac",
            "purple",
            "violet",
            "brown"
        ],
        "diameter_cm": [
            4,
            12
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "close",
        "colors": [
            "cinnamon",
            "rusty",
            "brown"
        ]
    },
    "stem": {
        "colors": [
            "lilac",
            "violet",
            "rusty"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "rusty-brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "late summer",
        "autumn"
    ],
    "distribution": "Northern conifer forests of Europe and North America",
    "regions": [
        "europe",
        "north-america"
    ],
    "description": "A lilac-to-violet webcap of conifer woods with rusty-brown mature gills and flesh that bruises or ages rusty-brown in the stem. Famous for a strong, unpleasant sweet-gassy odor (hence 'gassy webcap'). Poisonous and easily mixed with other purple Cortinarius — leave it.",
    "lookalikes": [
        {
            "name": "Cortinarius alboviolaceus (Silvery-violet Webcap)",
            "distinguish": "Silvery pale lilac, usually milder odor, often with hardwoods; still not edible."
        },
        {
            "name": "Cortinarius camphoratus",
            "distinguish": "Also foul-smelling lilac cort; odor is more camphorous/cheesy — microscopy/expert keys needed."
        }
    ],
    "fun_fact": "The 'gassy' smell is so distinctive that field guides treat nose-to-mushroom as a primary character — still not a reason to taste it.",
    "host_trees": [
        "pine",
        "spruce",
        "conifers"
    ]
},
{
    "id": "cortinarius-alboviolaceus",
    "name": "Silvery-violet Webcap",
    "scientific_name": "Cortinarius alboviolaceus",
    "aliases": [
        "pearly webcap",
        "silvery violet cort"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "convex",
            "bell"
        ],
        "colors": [
            "lilac",
            "violet",
            "silvery",
            "white"
        ],
        "diameter_cm": [
            3,
            9
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "close",
        "colors": [
            "lilac",
            "gray",
            "rusty"
        ]
    },
    "stem": {
        "colors": [
            "lilac",
            "silvery",
            "white"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "rusty-brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "late summer",
        "autumn"
    ],
    "distribution": "Europe and North America in mixed and hardwood woods",
    "regions": [
        "europe",
        "north-america"
    ],
    "description": "A pale silvery-lilac webcap with a silky to slightly shiny cap and a cortina that leaves faint rusty zones on the stem. Common under hardwoods (especially beech and birch) in autumn. Inedible; pale purple Cortinarius are a classic trap for blewit hunters who skip the spore print.",
    "lookalikes": [
        {
            "name": "Lepista nuda (Wood Blewit)",
            "distinguish": "Edible when correctly ID'd, but has pinkish-cream spores and no cobweb cortina leaving rusty stem bands."
        },
        {
            "name": "Cortinarius traganus (Gassy Webcap)",
            "distinguish": "Deeper lilac, strong gassy odor, conifer associate, rusty flesh in stem."
        }
    ],
    "fun_fact": "If your 'blewit' leaves a rusty-brown print or shows a cobweb veil, you found a Cortinarius — abort the meal plan.",
    "host_trees": [
        "beech",
        "birch",
        "hardwoods"
    ]
},
{
    "id": "cortinarius-collinitus",
    "name": "Belted Slimy Cort",
    "scientific_name": "Cortinarius collinitus",
    "aliases": [
        "blue-girdled webcap",
        "belted slimy cortinarius"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "orange",
            "brown",
            "yellow"
        ],
        "diameter_cm": [
            4,
            10
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "close",
        "colors": [
            "pale",
            "clay",
            "rusty"
        ]
    },
    "stem": {
        "colors": [
            "blue",
            "violet",
            "white",
            "orange"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "rusty-brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "late summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere conifer and mixed woods",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "A myxacium (slimy-capped) Cortinarius with a glutinous orange-brown cap and a stem banded by bluish to violet slimy veil zones — the 'belt' in the common name. Inedible. Slimy orange corts are a large, messy species complex; treat all as non-edible educational IDs only.",
    "lookalikes": [
        {
            "name": "Cortinarius mucosus (Orange Webcap)",
            "distinguish": "Also slimy orange; stem usually whiter/less blue-girdled and often under pines on sandy ground."
        },
        {
            "name": "Cortinarius elatior / stillatitius group",
            "distinguish": "Other slimy Phlegmacium/Myxacium corts — needs keys; none are beginner edibles."
        }
    ],
    "fun_fact": "In wet weather the whole cap can look like it was dipped in orange varnish — classic Myxacium vibes.",
    "host_trees": [
        "pine",
        "conifers",
        "hardwoods"
    ]
},
{
    "id": "cortinarius-sanguineus",
    "name": "Bloodred Webcap",
    "scientific_name": "Cortinarius sanguineus",
    "aliases": [
        "blood red cort",
        "bloodred cortinarius"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "red",
            "blood-red",
            "crimson"
        ],
        "diameter_cm": [
            2,
            6
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "close",
        "colors": [
            "red",
            "blood-red",
            "rusty"
        ]
    },
    "stem": {
        "colors": [
            "red",
            "blood-red"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "rusty-brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "late summer",
        "autumn"
    ],
    "distribution": "Northern conifer forests, especially mossy spruce and pine woods",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "A small dermocybe that is blood-red almost throughout — cap, gills, stem, and often the flesh. Mycorrhizal with conifers in mossy woods. Poisonous and not for food; famous among natural-dye makers for deep red pigments.",
    "lookalikes": [
        {
            "name": "Cortinarius semisanguineus (Surprise Webcap)",
            "distinguish": "Only the gills are blood-red; cap is dull brown/ochre."
        },
        {
            "name": "Cortinarius rubellus (Deadly Webcap)",
            "distinguish": "DEADLY; orange-rusty (not pure blood-red throughout) and larger — different toxin group, same genus-level do-not-eat rule."
        }
    ],
    "fun_fact": "Despite the vampire cosplay, foragers should walk past — dye pot yes, dinner plate no.",
    "host_trees": [
        "spruce",
        "pine",
        "conifers"
    ]
},
{
    "id": "cortinarius-bolaris",
    "name": "Dappled Webcap",
    "scientific_name": "Cortinarius bolaris",
    "aliases": [
        "red-flecked webcap",
        "dappled cort"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "pale",
            "yellow",
            "orange",
            "red"
        ],
        "diameter_cm": [
            3,
            8
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "close",
        "colors": [
            "pale",
            "yellow",
            "rusty"
        ]
    },
    "stem": {
        "colors": [
            "pale",
            "yellow",
            "orange",
            "red"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "rusty-brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "late summer",
        "autumn"
    ],
    "distribution": "Europe and eastern North America under hardwoods, especially beech and oak",
    "regions": [
        "europe",
        "north-america"
    ],
    "description": "A pale yellowish webcap freckled with coppery-red to orange scales on the cap and stem — the dappled look is the field mark. Hardwood associate. Poisonous (gastrointestinal and more serious reports in the literature); another Cortinarius that must stay off the plate.",
    "lookalikes": [
        {
            "name": "Cortinarius rubellus (Deadly Webcap)",
            "distinguish": "DEADLY; more uniformly orange-rusty without red scale freckling on a pale base."
        },
        {
            "name": "Tricholomopsis rutilans (Plums and Custard)",
            "distinguish": "Grows on conifer wood, purple-red on yellow, white spore print — not a ground mycorrhizal cort."
        }
    ],
    "fun_fact": "The red flecks look painted on with a dry brush — once you see a textbook specimen, the common name clicks forever.",
    "host_trees": [
        "beech",
        "oak",
        "hardwoods"
    ]
},
{
    "id": "cortinarius-triumphans",
    "name": "Birch Webcap",
    "scientific_name": "Cortinarius triumphans",
    "aliases": [
        "yellow girdled webcap",
        "birch cort",
        "Phlegmacium triumphans"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "yellow",
            "ochre",
            "brown"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "close",
        "colors": [
            "cream",
            "yellow",
            "rusty"
        ]
    },
    "stem": {
        "colors": [
            "yellow",
            "white",
            "ochre"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "rusty-brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "late summer",
        "autumn"
    ],
    "distribution": "Europe and parts of Asia with birch; limited or absent in much of North America",
    "regions": [
        "europe",
        "asia"
    ],
    "description": "A robust birch-associated webcap (often moved to Phlegmacium triumphans in newer taxonomy) with a yellow to ochre cap and distinctive yellow girdles on the stem from the veil. Some European traditions list it edible; others call it suspect and it can be confused with dangerous Cortinarius. Spore Drop Index marks it poisonous / do-not-eat — genus risk wins.",
    "lookalikes": [
        {
            "name": "Cortinarius armillatus (Red-banded Webcap)",
            "distinguish": "Red-orange stem bracelets rather than yellow girdles; also a birch associate."
        },
        {
            "name": "Cortinarius orellanus / rubellus (deadly webcaps)",
            "distinguish": "DEADLY orellanine species; usually more orange-rusty and lack tidy yellow stem girdles — still the reason yellow corts are not beginner food."
        }
    ],
    "fun_fact": "Taxonomists keep renaming big yellow Phlegmacium corts, but the birch + yellow stem belts combo is still how field people talk about this one.",
    "host_trees": [
        "birch"
    ]
},
{
    "id": "cortinarius-croceus",
    "name": "Saffron Webcap",
    "scientific_name": "Cortinarius croceus",
    "aliases": [
        "saffron cort",
        "yellow webcap"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "yellow",
            "orange",
            "olive"
        ],
        "diameter_cm": [
            2,
            6
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "close",
        "colors": [
            "yellow",
            "orange",
            "saffron",
            "rusty"
        ]
    },
    "stem": {
        "colors": [
            "yellow",
            "orange"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "rusty-brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "late summer",
        "autumn"
    ],
    "distribution": "Northern conifer and mixed woods across Europe, Asia, and North America",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "A small yellow-to-saffron dermocybe webcap with bright yellow-orange gills when young and a rusty-brown spore print. Common under conifers. Poisonous / not edible; part of the cinnamon-saffron Cortinarius complex that frustrates IDs and should never be eaten.",
    "lookalikes": [
        {
            "name": "Cortinarius cinnamomeus (Cinnamon Webcap)",
            "distinguish": "More cinnamon-brown cap tones; same complex and same do-not-eat rule — often needs microscopy to separate cleanly."
        },
        {
            "name": "Cortinarius semisanguineus (Surprise Webcap)",
            "distinguish": "Blood-red young gills rather than saffron-yellow."
        }
    ],
    "fun_fact": "Another dye-pot dermocybe: saffron yellows from these little corts show up in traditional mushroom-dye recipes.",
    "host_trees": [
        "pine",
        "spruce",
        "conifers"
    ]
},
{
    "id": "cortinarius-cinnamomeus",
    "name": "Cinnamon Webcap",
    "scientific_name": "Cortinarius cinnamomeus",
    "aliases": [
        "cinnamon cort",
        "cinnamon-colored webcap"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "cinnamon",
            "brown",
            "orange",
            "olive"
        ],
        "diameter_cm": [
            2,
            8
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "close",
        "colors": [
            "yellow",
            "orange",
            "cinnamon",
            "rusty"
        ]
    },
    "stem": {
        "colors": [
            "yellow",
            "cinnamon",
            "brown"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "rusty-brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "late summer",
        "autumn"
    ],
    "distribution": "Widespread in northern conifer forests",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "Namesake cinnamon-brown webcap of the dermocybe group: yellowish-cinnamon cap, yellow-to-cinnamon gills, rusty spores, mycorrhizal with conifers. Poisonous and frequently confused with neighboring yellow/red-gilled Cortinarius. Educational ID only.",
    "lookalikes": [
        {
            "name": "Cortinarius croceus (Saffron Webcap)",
            "distinguish": "Brighter saffron-yellow overall; species complex often requires expert keys."
        },
        {
            "name": "Cortinarius rubellus (Deadly Webcap)",
            "distinguish": "DEADLY orellanine webcap; usually more orange-rusty with a tapered stem — never sample cinnamon/orange corts."
        }
    ],
    "fun_fact": "Linnaeus-era 'cinnamon' naming stuck because the dry cap really does look like a stick of the spice — chemistry, sadly, does not.",
    "host_trees": [
        "pine",
        "spruce",
        "conifers"
    ]
},
{
    "id": "cortinarius-mucosus",
    "name": "Orange Webcap",
    "scientific_name": "Cortinarius mucosus",
    "aliases": [
        "orange slimy cort",
        "slimy webcap"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "orange",
            "brown",
            "yellow"
        ],
        "diameter_cm": [
            4,
            10
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "close",
        "colors": [
            "cream",
            "clay",
            "rusty"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "pale",
            "orange"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "rusty-brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "late summer",
        "autumn"
    ],
    "distribution": "Northern pine woods, often on sandy acidic soils",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "A glutinous orange-to-tawny myxacium Cortinarius typical of pine woods, with a slimy cap and a paler stem that may show faint rusty veil zones. Inedible. Orange slimy corts form a hard complex (including C. collinitus and allies); none are recommended edibles.",
    "lookalikes": [
        {
            "name": "Cortinarius collinitus (Belted Slimy Cort)",
            "distinguish": "Stem more distinctly blue/violet-girdled when fresh; same slimy-orange habit."
        },
        {
            "name": "Cortinarius rubellus (Deadly Webcap)",
            "distinguish": "DEADLY; dry to only slightly moist orange-rusty cap (not heavy pine-woods slime layer) — still reinforces: no orange Cortinarius for dinner."
        }
    ],
    "fun_fact": "Mucosus literally means 'slimy' — if your fingers come away glossy orange after a pinch of the cap, you're in Myxacium territory.",
    "host_trees": [
        "pine"
    ]
},
{
    "id": "gyroporus-castaneus",
    "name": "Chestnut Bolete",
    "scientific_name": "Gyroporus castaneus",
    "aliases": [
        "chestnut gyroporus",
        "Gyroporus castaneus"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan",
            "chestnut",
            "rust"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "n/a",
        "colors": [
            "white",
            "cream",
            "yellow"
        ]
    },
    "stem": {
        "colors": [
            "brown",
            "tan",
            "chestnut"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "pale-yellow",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Europe, Britain, eastern North America; rare in western North America; with oaks",
    "regions": [
        "europe",
        "north-america"
    ],
    "description": "A smallish white-pored bolete with a chestnut-brown cap and a brittle stem that is hollowed into chambers (cut it lengthwise). Unlike many True boletes, the flesh does not blue and the spore print is pale straw-yellow, not olive-brown. Usually mycorrhizal with oak. Choice edible when firm and free of insect tunnels — educational reference only; never eat a wild mushroom based on an app.",
    "lookalikes": [
        {
            "name": "Gyroporus cyanescens (cornflower bolete)",
            "distinguish": "Bruises an intense cornflower blue within seconds; castaneus does not blue."
        },
        {
            "name": "Gyroporus purpurinus (red gyroporus)",
            "distinguish": "Cap and stem are purple-red to burgundy rather than chestnut brown; eastern North America."
        },
        {
            "name": "Tylopilus felleus (bitter bolete)",
            "distinguish": "Pinkish pore mouths and intensely bitter taste; not chambered-hollow like Gyroporus."
        }
    ],
    "fun_fact": "Gyroporus means round pores; the brittle, chambered stem is a better field clue than pore shape alone.",
    "host_trees": [
        "oak"
    ]
},
{
    "id": "gyroporus-cyanescens",
    "name": "Cornflower Bolete",
    "scientific_name": "Gyroporus cyanescens",
    "aliases": [
        "bluing bolete",
        "bluing gyroporus",
        "cornflower bolete"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "yellow",
            "buff",
            "tan",
            "cream"
        ],
        "diameter_cm": [
            4,
            12
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "n/a",
        "colors": [
            "white",
            "cream",
            "yellow"
        ]
    },
    "stem": {
        "colors": [
            "yellow",
            "buff",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "pale-yellow",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Eurasia, eastern North America, and Australia; coniferous and mixed forests",
    "regions": [
        "europe",
        "asia",
        "north-america",
        "oceania"
    ],
    "description": "The classic bluing bolete of Gyroporaceae: a fibrous yellowish-buff cap, white to pale pores, and a thick chambered-hollow stem. Every part flashes intense cornflower blue within moments of bruising or cutting — from enzymatic oxidation of gyrocyanin. Edible despite the tough stem (many cooks discard it). A less common form bruises deep violet instead of blue. Educational only; never eat wild mushrooms from an app ID.",
    "lookalikes": [
        {
            "name": "Gyroporus castaneus (chestnut bolete)",
            "distinguish": "Chestnut-brown overall and does not blue; cyanescens is yellower and blues dramatically."
        },
        {
            "name": "Boletus luridiformis (scarletina bolete)",
            "distinguish": "True bolete with olive-brown spores, red pore mouths/stem flecking, and different stem anatomy — not chambered-brittle Gyroporus."
        },
        {
            "name": "Boletus satanas (devil's bolete)",
            "distinguish": "Pale cap with red pores and a swollen red-netted stem; poisonous. Not a Gyroporus."
        }
    ],
    "fun_fact": "The instant blue flash comes from gyrocyanin — same dramatic stain that makes this one hard to misplace in a field guide.",
    "host_trees": [
        "pine",
        "oak",
        "birch"
    ]
},
{
    "id": "gyroporus-purpurinus",
    "name": "Red Gyroporus",
    "scientific_name": "Gyroporus purpurinus",
    "aliases": [
        "purple gyroporus",
        "Gyroporus purpurinus"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "purple",
            "red",
            "burgundy",
            "brown"
        ],
        "diameter_cm": [
            2,
            8
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "n/a",
        "colors": [
            "white",
            "cream",
            "yellow"
        ]
    },
    "stem": {
        "colors": [
            "purple",
            "red",
            "burgundy"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "pale-yellow",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Eastern North America",
    "regions": [
        "north-america"
    ],
    "description": "A small eastern North American Gyroporus with purple-red to burgundy cap and stem, pale pores, and the genus's brittle chambered-hollow stipe. Long treated as a color form of the chestnut bolete complex before being validated as its own species. Generally listed as edible; still treat all wild boletes with caution and never eat based on an app alone.",
    "lookalikes": [
        {
            "name": "Gyroporus castaneus (chestnut bolete)",
            "distinguish": "Chestnut to rusty brown rather than purple-red/burgundy."
        },
        {
            "name": "Gyroporus cyanescens (cornflower bolete)",
            "distinguish": "Yellowish-buff and blues intensely; purpurinus is wine-colored and is not a strong bluer."
        },
        {
            "name": "Boletus bicolor (two-colored bolete)",
            "distinguish": "True bolete with yellow pores that blue, a red-and-yellow color split, and olive-brown spores — stem not chambered like Gyroporus."
        }
    ],
    "fun_fact": "Its name was only validly published in 2013 even though North American collectors had used it for decades.",
    "host_trees": [
        "oak"
    ]
},
{
    "id": "gyroporus-subalbellus",
    "name": "Pale Gyroporus",
    "scientific_name": "Gyroporus subalbellus",
    "aliases": [
        "whitish gyroporus",
        "Gyroporus subalbellus"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "white",
            "cream",
            "buff",
            "tan"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "n/a",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream",
            "buff"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "pale-yellow",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "North America",
    "regions": [
        "north-america"
    ],
    "description": "A pale, whitish to buff Gyroporus of North America with white pores and a brittle stem that becomes chambered-hollow. Part of the same False-bolete genus as the chestnut and cornflower boletes — pale spore print and hollow stem separate it from olive-spored True boletes. Listed as edible in standard references; educational only, never forage from an app ID.",
    "lookalikes": [
        {
            "name": "Gyroporus castaneus (chestnut bolete)",
            "distinguish": "Distinctly chestnut-brown cap and stem rather than whitish-buff."
        },
        {
            "name": "Gyroporus cyanescens (cornflower bolete)",
            "distinguish": "Strong instant blue bruising; subalbellus stays pale without a cornflower flash."
        },
        {
            "name": "Boletus edulis (king bolete)",
            "distinguish": "Much stockier with a finely netted solid stem, darker brown cap, and olive-brown spores — not chambered-hollow."
        }
    ],
    "fun_fact": "Described by W.A. Murrill in 1910 — one of the quieter North American members of a small but distinctive bolete family.",
    "host_trees": [
        "oak",
        "pine"
    ]
},
{
    "id": "gyroporus-borealis",
    "name": "Northern Gyroporus",
    "scientific_name": "Gyroporus borealis",
    "aliases": [
        "gyroporus borealis",
        "northern gyroporus"
    ],
    "edibility": "edible",
    "cap": {
        "colors": [
            "pale-brown",
            "tan",
            "ochre"
        ],
        "diameter_cm": [
            2,
            8
        ]
    },
    "gills": {
        "attachment": "pores",
        "colors": [
            "pale-yellow",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "pale-brown",
            "cream"
        ]
    },
    "spore_print": "pale-yellow",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "Northern species of Gyroporus with pale yellow pores and brittle, hollow stem. Mycorrhizal with conifers. Edible when young and firm.",
    "lookalikes": [],
    "fun_fact": "Part of the Gyroporus genus.",
    "host_trees": [
        "oak",
        "pine",
        "beech"
    ]
},
{
    "id": "gyroporus-lacteus",
    "name": "Milky Gyroporus",
    "scientific_name": "Gyroporus lacteus",
    "aliases": [
        "gyroporus lacteus",
        "milky gyroporus"
    ],
    "edibility": "edible",
    "cap": {
        "colors": [
            "white",
            "pale-cream",
            "ivory"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "pores",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ]
    },
    "spore_print": "pale-yellow",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "The 'milky' name refers to its white appearance. Pale pores and brittle hollow stem characteristic of Gyroporus. Edible.",
    "lookalikes": [],
    "fun_fact": "Part of the Gyroporus genus.",
    "host_trees": [
        "oak",
        "beech"
    ]
},
{
    "id": "gyroporus-longicystidiatus",
    "name": "Long-cystidia Gyroporus",
    "scientific_name": "Gyroporus longicystidiatus",
    "aliases": [
        "gyroporus longicystidiatus",
        "long-cystidia gyroporus"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "pale-yellow",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "Long-cystidia Gyroporus (Gyroporus longicystidiatus). Educational reference only.",
    "lookalikes": [],
    "fun_fact": "Part of the Gyroporus genus.",
    "host_trees": [
        "oak",
        "pine"
    ]
},
{
    "id": "gyroporus-mcnabbii",
    "name": "McNabb's Gyroporus",
    "scientific_name": "Gyroporus mcnabbii",
    "aliases": [
        "gyroporus mcnabbii",
        "mcnabb's gyroporus"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "pale-yellow",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "McNabb's Gyroporus (Gyroporus mcnabbii). Educational reference only.",
    "lookalikes": [],
    "fun_fact": "Part of the Gyroporus genus.",
    "host_trees": [
        "oak",
        "beech"
    ]
},
{
    "id": "gyroporus-phaeocyanescens",
    "name": "Dark-bluing Gyroporus",
    "scientific_name": "Gyroporus phaeocyanescens",
    "aliases": [
        "gyroporus phaeocyanescens",
        "dark-bluing gyroporus"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "pale-yellow",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "Dark-bluing Gyroporus (Gyroporus phaeocyanescens). Educational reference only.",
    "lookalikes": [],
    "fun_fact": "Part of the Gyroporus genus.",
    "host_trees": [
        "oak",
        "pine"
    ]
},
{
    "id": "russula-aeruginea",
    "name": "Green Russula",
    "scientific_name": "Russula aeruginea",
    "aliases": [
        "russula aeruginea",
        "green russula"
    ],
    "edibility": "edible",
    "cap": {
        "colors": [
            "green",
            "olive-green",
            "yellow-green"
        ],
        "diameter_cm": [
            4,
            12
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "Green-capped Russula with white gills. Mild taste, edible. Often found with birch.",
    "lookalikes": [
        {
            "name": "Russula emetica",
            "distinguish": "The Sickener has bright red cap and acrid taste"
        }
    ],
    "fun_fact": "Part of the Russula genus.",
    "host_trees": [
        "birch",
        "pine",
        "spruce"
    ]
},
{
    "id": "russula-albonigra",
    "name": "Black and White Russula",
    "scientific_name": "Russula albonigra",
    "aliases": [
        "russula albonigra",
        "black and white russula"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "Black and White Russula (Russula albonigra). Characteristic Russula brittleness. Educational reference only.",
    "lookalikes": [
        {
            "name": "Other Russula species",
            "distinguish": "Species-level ID critical - taste test often needed"
        }
    ],
    "fun_fact": "Part of the Russula genus.",
    "host_trees": [
        "oak",
        "beech",
        "pine"
    ]
},
{
    "id": "russula-aurata",
    "name": "Gilded Russula",
    "scientific_name": "Russula aurata",
    "aliases": [
        "russula aurata",
        "gilded russula"
    ],
    "edibility": "choice",
    "cap": {
        "colors": [
            "orange-red",
            "golden",
            "yellow"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "Gilded Russula with beautiful orange-gold cap. Edible and sought after in Europe.",
    "lookalikes": [
        {
            "name": "Other red-capped Russulas",
            "distinguish": "Lack the golden sheen and have different taste"
        }
    ],
    "fun_fact": "Part of the Russula genus.",
    "host_trees": [
        "oak",
        "beech",
        "hazel"
    ]
},
{
    "id": "russula-claroflava",
    "name": "Yellow Swamp Russula",
    "scientific_name": "Russula claroflava",
    "aliases": [
        "russula claroflava",
        "yellow swamp russula"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "Yellow Swamp Russula (Russula claroflava). Characteristic Russula brittleness. Educational reference only.",
    "lookalikes": [
        {
            "name": "Other Russula species",
            "distinguish": "Species-level ID critical - taste test often needed"
        }
    ],
    "fun_fact": "Part of the Russula genus.",
    "host_trees": [
        "birch"
    ]
},
{
    "id": "russula-crustosa",
    "name": "Crusted Russula",
    "scientific_name": "Russula crustosa",
    "aliases": [
        "russula crustosa",
        "crusted russula"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "Crusted Russula (Russula crustosa). Characteristic Russula brittleness. Educational reference only.",
    "lookalikes": [
        {
            "name": "Other Russula species",
            "distinguish": "Species-level ID critical - taste test often needed"
        }
    ],
    "fun_fact": "Part of the Russula genus.",
    "host_trees": [
        "oak",
        "beech",
        "birch"
    ]
},
{
    "id": "russula-decolorans",
    "name": "Graying Russula",
    "scientific_name": "Russula decolorans",
    "aliases": [
        "russula decolorans",
        "graying russula"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "Graying Russula (Russula decolorans). Characteristic Russula brittleness. Educational reference only.",
    "lookalikes": [
        {
            "name": "Other Russula species",
            "distinguish": "Species-level ID critical - taste test often needed"
        }
    ],
    "fun_fact": "Part of the Russula genus.",
    "host_trees": [
        "pine",
        "spruce"
    ]
},
{
    "id": "russula-delica",
    "name": "Milk-white Russula",
    "scientific_name": "Russula delica",
    "aliases": [
        "russula delica",
        "milk-white russula"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "Milk-white Russula (Russula delica). Characteristic Russula brittleness. Educational reference only.",
    "lookalikes": [
        {
            "name": "Other Russula species",
            "distinguish": "Species-level ID critical - taste test often needed"
        }
    ],
    "fun_fact": "Part of the Russula genus.",
    "host_trees": [
        "oak",
        "beech",
        "pine"
    ]
},
{
    "id": "russula-densifolia",
    "name": "Dense Russula",
    "scientific_name": "Russula densifolia",
    "aliases": [
        "russula densifolia",
        "dense russula"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "Dense Russula (Russula densifolia). Characteristic Russula brittleness. Educational reference only.",
    "lookalikes": [
        {
            "name": "Other Russula species",
            "distinguish": "Species-level ID critical - taste test often needed"
        }
    ],
    "fun_fact": "Part of the Russula genus.",
    "host_trees": [
        "oak",
        "beech",
        "pine"
    ]
},
{
    "id": "russula-foetens",
    "name": "Stinking Russula",
    "scientific_name": "Russula foetens",
    "aliases": [
        "russula foetens",
        "stinking russula"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "Stinking Russula (Russula foetens). Characteristic Russula brittleness. Educational reference only.",
    "lookalikes": [
        {
            "name": "Other Russula species",
            "distinguish": "Species-level ID critical - taste test often needed"
        }
    ],
    "fun_fact": "Part of the Russula genus.",
    "host_trees": [
        "oak",
        "beech",
        "birch",
        "pine"
    ]
},
{
    "id": "russula-fragilis",
    "name": "Fragile Russula",
    "scientific_name": "Russula fragilis",
    "aliases": [
        "russula fragilis",
        "fragile russula"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "Fragile Russula (Russula fragilis). Characteristic Russula brittleness. Educational reference only.",
    "lookalikes": [
        {
            "name": "Other Russula species",
            "distinguish": "Species-level ID critical - taste test often needed"
        }
    ],
    "fun_fact": "Part of the Russula genus.",
    "host_trees": [
        "birch",
        "oak"
    ]
},
{
    "id": "russula-grisea",
    "name": "Gray Russula",
    "scientific_name": "Russula grisea",
    "aliases": [
        "russula grisea",
        "gray russula"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "Gray Russula (Russula grisea). Characteristic Russula brittleness. Educational reference only.",
    "lookalikes": [
        {
            "name": "Other Russula species",
            "distinguish": "Species-level ID critical - taste test often needed"
        }
    ],
    "fun_fact": "Part of the Russula genus.",
    "host_trees": [
        "oak",
        "beech",
        "birch",
        "hazel"
    ]
},
{
    "id": "russula-heterophylla",
    "name": "Variable Russula",
    "scientific_name": "Russula heterophylla",
    "aliases": [
        "russula heterophylla",
        "variable russula"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "Variable Russula (Russula heterophylla). Characteristic Russula brittleness. Educational reference only.",
    "lookalikes": [
        {
            "name": "Other Russula species",
            "distinguish": "Species-level ID critical - taste test often needed"
        }
    ],
    "fun_fact": "Part of the Russula genus.",
    "host_trees": [
        "oak",
        "beech",
        "birch"
    ]
},
{
    "id": "russula-integra",
    "name": "Entire Russula",
    "scientific_name": "Russula integra",
    "aliases": [
        "russula integra",
        "entire russula"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "Entire Russula (Russula integra). Characteristic Russula brittleness. Educational reference only.",
    "lookalikes": [
        {
            "name": "Other Russula species",
            "distinguish": "Species-level ID critical - taste test often needed"
        }
    ],
    "fun_fact": "Part of the Russula genus.",
    "host_trees": [
        "spruce",
        "fir",
        "pine"
    ]
},
{
    "id": "russula-laurocerasi",
    "name": "Cherry-laurel Russula",
    "scientific_name": "Russula laurocerasi",
    "aliases": [
        "russula laurocerasi",
        "cherry-laurel russula"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "Cherry-laurel Russula (Russula laurocerasi). Characteristic Russula brittleness. Educational reference only.",
    "lookalikes": [
        {
            "name": "Other Russula species",
            "distinguish": "Species-level ID critical - taste test often needed"
        }
    ],
    "fun_fact": "Part of the Russula genus.",
    "host_trees": [
        "oak",
        "beech",
        "birch"
    ]
},
{
    "id": "russula-mustelina",
    "name": "Mustelina Russula",
    "scientific_name": "Russula mustelina",
    "aliases": [
        "russula mustelina",
        "mustelina russula"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "Mustelina Russula (Russula mustelina). Characteristic Russula brittleness. Educational reference only.",
    "lookalikes": [
        {
            "name": "Other Russula species",
            "distinguish": "Species-level ID critical - taste test often needed"
        }
    ],
    "fun_fact": "Part of the Russula genus.",
    "host_trees": [
        "spruce",
        "fir",
        "pine"
    ]
},
{
    "id": "russula-nigricans",
    "name": "Blackening Russula",
    "scientific_name": "Russula nigricans",
    "aliases": [
        "russula nigricans",
        "blackening russula"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "Blackening Russula (Russula nigricans). Characteristic Russula brittleness. Educational reference only.",
    "lookalikes": [
        {
            "name": "Other Russula species",
            "distinguish": "Species-level ID critical - taste test often needed"
        }
    ],
    "fun_fact": "Part of the Russula genus.",
    "host_trees": [
        "oak",
        "beech",
        "pine"
    ]
},
{
    "id": "russula-olivacea",
    "name": "Olive Russula",
    "scientific_name": "Russula olivacea",
    "aliases": [
        "russula olivacea",
        "olive russula"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "Olive Russula (Russula olivacea). Characteristic Russula brittleness. Educational reference only.",
    "lookalikes": [
        {
            "name": "Other Russula species",
            "distinguish": "Species-level ID critical - taste test often needed"
        }
    ],
    "fun_fact": "Part of the Russula genus.",
    "host_trees": [
        "beech",
        "oak"
    ]
},
{
    "id": "russula-paludosa",
    "name": "Marsh Russula",
    "scientific_name": "Russula paludosa",
    "aliases": [
        "russula paludosa",
        "marsh russula"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "Marsh Russula (Russula paludosa). Characteristic Russula brittleness. Educational reference only.",
    "lookalikes": [
        {
            "name": "Other Russula species",
            "distinguish": "Species-level ID critical - taste test often needed"
        }
    ],
    "fun_fact": "Part of the Russula genus.",
    "host_trees": [
        "pine",
        "spruce",
        "birch"
    ]
},
{
    "id": "russula-parazurea",
    "name": "Powdery-blue Russula",
    "scientific_name": "Russula parazurea",
    "aliases": [
        "russula parazurea",
        "powdery-blue russula"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "Powdery-blue Russula (Russula parazurea). Characteristic Russula brittleness. Educational reference only.",
    "lookalikes": [
        {
            "name": "Other Russula species",
            "distinguish": "Species-level ID critical - taste test often needed"
        }
    ],
    "fun_fact": "Part of the Russula genus.",
    "host_trees": [
        "oak",
        "beech",
        "birch"
    ]
},
{
    "id": "russula-queletii",
    "name": "Quelet's Russula",
    "scientific_name": "Russula queletii",
    "aliases": [
        "russula queletii",
        "quelet's russula"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "Quelet's Russula (Russula queletii). Characteristic Russula brittleness. Educational reference only.",
    "lookalikes": [
        {
            "name": "Other Russula species",
            "distinguish": "Species-level ID critical - taste test often needed"
        }
    ],
    "fun_fact": "Part of the Russula genus.",
    "host_trees": [
        "spruce",
        "fir",
        "pine"
    ]
},
{
    "id": "russula-risigallina",
    "name": "Chicken Russula",
    "scientific_name": "Russula risigallina",
    "aliases": [
        "russula risigallina",
        "chicken russula"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "Chicken Russula (Russula risigallina). Characteristic Russula brittleness. Educational reference only.",
    "lookalikes": [
        {
            "name": "Other Russula species",
            "distinguish": "Species-level ID critical - taste test often needed"
        }
    ],
    "fun_fact": "Part of the Russula genus.",
    "host_trees": [
        "oak",
        "beech",
        "birch"
    ]
},
{
    "id": "russula-romellii",
    "name": "Romell's Russula",
    "scientific_name": "Russula romellii",
    "aliases": [
        "russula romellii",
        "romell's russula"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "Romell's Russula (Russula romellii). Characteristic Russula brittleness. Educational reference only.",
    "lookalikes": [
        {
            "name": "Other Russula species",
            "distinguish": "Species-level ID critical - taste test often needed"
        }
    ],
    "fun_fact": "Part of the Russula genus.",
    "host_trees": [
        "beech",
        "oak"
    ]
},
{
    "id": "russula-sanguinaria",
    "name": "Bloody Russula",
    "scientific_name": "Russula sanguinaria",
    "aliases": [
        "russula sanguinaria",
        "bloody russula"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "Bloody Russula (Russula sanguinaria). Characteristic Russula brittleness. Educational reference only.",
    "lookalikes": [
        {
            "name": "Other Russula species",
            "distinguish": "Species-level ID critical - taste test often needed"
        }
    ],
    "fun_fact": "Part of the Russula genus.",
    "host_trees": [
        "pine",
        "spruce"
    ]
},
{
    "id": "russula-sardonia",
    "name": "Sardonic Russula",
    "scientific_name": "Russula sardonia",
    "aliases": [
        "russula sardonia",
        "sardonic russula"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "Sardonic Russula (Russula sardonia). Characteristic Russula brittleness. Educational reference only.",
    "lookalikes": [
        {
            "name": "Other Russula species",
            "distinguish": "Species-level ID critical - taste test often needed"
        }
    ],
    "fun_fact": "Part of the Russula genus.",
    "host_trees": [
        "pine",
        "spruce"
    ]
},
{
    "id": "russula-vesca",
    "name": "Bare-toothed Russula",
    "scientific_name": "Russula vesca",
    "aliases": [
        "russula vesca",
        "bare-toothed russula"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "Bare-toothed Russula (Russula vesca). Characteristic Russula brittleness. Educational reference only.",
    "lookalikes": [
        {
            "name": "Other Russula species",
            "distinguish": "Species-level ID critical - taste test often needed"
        }
    ],
    "fun_fact": "Part of the Russula genus.",
    "host_trees": [
        "oak",
        "beech",
        "birch"
    ]
},
{
    "id": "russula-violeipes",
    "name": "Violet-footed Russula",
    "scientific_name": "Russula violeipes",
    "aliases": [
        "russula violeipes",
        "violet-footed russula"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "Violet-footed Russula (Russula violeipes). Characteristic Russula brittleness. Educational reference only.",
    "lookalikes": [
        {
            "name": "Other Russula species",
            "distinguish": "Species-level ID critical - taste test often needed"
        }
    ],
    "fun_fact": "Part of the Russula genus.",
    "host_trees": [
        "oak",
        "beech",
        "birch"
    ]
},
{
    "id": "russula-xerampelina",
    "name": "Shrimp Russula",
    "scientific_name": "Russula xerampelina",
    "aliases": [
        "russula xerampelina",
        "shrimp russula"
    ],
    "edibility": "choice",
    "cap": {
        "colors": [
            "red",
            "purple-red",
            "brown"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere",
    "regions": [
        "north-america",
        "europe"
    ],
    "description": "Shrimp Russula - smells like seafood when mature. Choice edible with distinctive odor.",
    "lookalikes": [
        {
            "name": "Other red Russulas",
            "distinguish": "Lack the shrimp-like odor"
        }
    ],
    "fun_fact": "Part of the Russula genus.",
    "host_trees": [
        "pine",
        "spruce",
        "fir",
        "hemlock"
    ]
},
{
    "id": "boletus-aurantiacus",
    "name": "Orange Bolete",
    "scientific_name": "Boletus aurantiacus",
    "aliases": [
        "golden bolete",
        "orange bolete"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "convex",
            "broadly convex"
        ],
        "colors": [
            "orange",
            "yellow-orange",
            "golden-orange"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "n/a",
        "colors": [
            "yellow",
            "orange-yellow"
        ]
    },
    "stem": {
        "colors": [
            "yellow",
            "orange"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "olive-brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Eurasia; introduced in North America",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "Vibrant orange-capped bolete with yellow pores that stain olive-green when bruised. Stem has reticulated surface and prominent ring. Choice edible though must be thoroughly cooked.",
    "lookalikes": [
        {
            "name": "Suillus species (slippery jacks)",
            "distinguish": "Slimy cap, no stem reticulation, purely yellow pores."
        },
        {
            "name": "Tylopilus felleus (bitter bolete)",
            "distinguish": "Pink pores, intensely bitter taste. Not orange-capped."
        }
    ],
    "fun_fact": "Bright orange enough to light up any forest floor — you will see these long before porcini.",
    "host_trees": [
        "beech",
        "oak",
        "chestnut"
    ]
},
{
    "id": "clitocybe-rivulosa",
    "name": "Woolly Funnel",
    "scientific_name": "Clitocybe rivulosa",
    "aliases": [
        "deadly funnel",
        "fragrant clitocybe"
    ],
    "edibility": "deadly",
    "cap": {
        "shape": [
            "convex",
            "depressed",
            "funnel"
        ],
        "colors": [
            "white",
            "cream",
            "greyish-white"
        ],
        "diameter_cm": [
            3,
            8
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "crowded",
        "colors": [
            "white",
            "creamy-white"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "grassland",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Europe, North America; widely distributed",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "Small ghostly white funnel containing high concentrations of muscarine toxin. Causes intense sweating, tearing, salivation, abdominal cramps, blurred vision within minutes. Fragrant smell; found in grassy areas where confused with small white edibles.",
    "lookalikes": [
        {
            "name": "Leucoagaricus leucothites",
            "distinguish": "Edible, has free gills and ring. Clitocybe has decurrent gills and no ring."
        },
        {
            "name": "Agaricus campestris",
            "distinguish": "Dark brown spore print. Clitocybe has white spore print."
        }
    ],
    "fun_fact": "Tiny white harmless-looking mushroom — one specimen contains enough muscarine to kill several people."
},
{
    "id": "clitocybe-dialosa",
    "name": "Deadly Funnel",
    "scientific_name": "Clitocybe dialosa",
    "aliases": [
        "small white funnel",
        "lawn killer"
    ],
    "edibility": "deadly",
    "cap": {
        "shape": [
            "convex",
            "flat",
            "depressed"
        ],
        "colors": [
            "white",
            "pale tan"
        ],
        "diameter_cm": [
            2,
            6
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "crowded",
        "colors": [
            "white",
            "creamy-white"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "grassland",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "autumn"
    ],
    "distribution": "Europe, North America",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "Leading cause of fatal mushroom poisoning in Europe. Tiny white funnel on lawns/pastures, lethal doses of muscarine. More potent than C. rivulosa. Confusion with fairy-ring champignon common.",
    "lookalikes": [
        {
            "name": "Marasmius oreades (fairy ring champignon)",
            "distinguish": "Choice edible; smaller, tougher tan cap, fibrous stem."
        },
        {
            "name": "Panaeolus olivaceus",
            "distinguish": "Dark brown cap, black spore print."
        }
    ],
    "fun_fact": "The leading cause of fatal mushroom poisoning in Europe despite being tiny, common, and growing in suburban lawns."
},
{
    "id": "hypsizygus-marmoreus",
    "name": "White Shimeji",
    "scientific_name": "Hypsizygus marmoreus",
    "aliases": [
        "beech mushroom",
        "white button shimeji"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "convex",
            "bell",
            "broad"
        ],
        "colors": [
            "white",
            "cream",
            "tan"
        ],
        "diameter_cm": [
            2,
            6
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "autumn"
    ],
    "distribution": "East Asia; cultivated worldwide",
    "regions": [
        "asia",
        "global"
    ],
    "description": "One of most commercially important Asian mushrooms. White-capped cluster-growing fungus cultivated on beech wood. Nutty firm texture, subtle sweet flavor. Sold fresh in supermarkets across Asia and Western markets.",
    "lookalikes": [
        {
            "name": "Agaricus species",
            "distinguish": "Pink-then-brown gills, brown spore print. Hypsizygus has white gills and white spores."
        },
        {
            "name": "Pleurotus ostreatus",
            "distinguish": "Lilac-gray spore print, fan-shaped caps."
        }
    ],
    "fun_fact": "Japan second-most consumed cultivated mushroom after Shiitake. You have seen these in stir-fry at Asian restaurants."
},
{
    "id": "agrocybe-chaxingu",
    "name": "Black Paddy Straw Mushroom",
    "scientific_name": "Agrocybe chaxingu",
    "aliases": [
        "black straw mushroom",
        "dark paddy mushroom"
    ],
    "edibility": "unknown",
    "cap": {
        "shape": [
            "ovoid",
            "egg",
            "globular"
        ],
        "colors": [
            "brown",
            "dark brown",
            "blackish-brown"
        ],
        "diameter_cm": [
            3,
            8
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "cream",
            "pinkish-cream"
        ]
    },
    "stem": {
        "colors": [
            "brown",
            "dark brown"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "brown",
    "habitat": "cultivated",
    "substrate": "straw",
    "ecology": "saprotrophic",
    "season": [
        "year-round"
    ],
    "distribution": "East Asia; cultivated on rice straw",
    "regions": [
        "asia"
    ],
    "description": "Closely related to Volvariella volvacea (straw mushroom) but with distinctive dark brown to blackish coloring. Egg-shaped young opening into bell-cap. Darker form of tropical Asian 'straw mushrooms'.",
    "lookalikes": [
        {
            "name": "Volvariella volvacea",
            "distinguish": "White/cream, pink spore print, large volva at base. Agrocybe lacks volva."
        },
        {
            "name": "Galerina species on straw",
            "distinguish": "Rusty-brown spore print, possibly deadly. Check spore color."
        }
    ],
    "fun_fact": "Part of same family as globally cultivated straw mushroom, darker pigmentation variant."
},
{
    "id": "cantharellus-amethysteus",
    "name": "Amethyst Chanterelle",
    "scientific_name": "Cantharellus amethysteus",
    "aliases": [
        "purple chanterelle",
        "violet chanterelle"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "convex",
            "depressed",
            "funnel"
        ],
        "colors": [
            "violet",
            "amethyst-purple",
            "lavender"
        ],
        "diameter_cm": [
            2,
            6
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "False-gills",
        "colors": [
            "violet",
            "purple-lavender"
        ]
    },
    "stem": {
        "colors": [
            "violet",
            "purple"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "lavender",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "autumn"
    ],
    "distribution": "North America Pacific coast to inland",
    "regions": [
        "north-america"
    ],
    "description": "Stunning violet-purple chanterelle under Douglas-fir, hemlock mixed conifers along Pacific coast. Same trumpet shape with False gills as golden chanterelle but spectacularly colored. Fades to pale lavender or cream with age. Excellent edible with fruity apricot scent.",
    "lookalikes": [
        {
            "name": "Laccaria amethystina",
            "distinguish": "True attached gills not trumpet-shaped, white spore print."
        },
        {
            "name": "Cantharellus cibarius",
            "distinguish": "Golden-yellow not purple. Different habitat."
        }
    ],
    "fun_fact": "Nature version of magic eye contact lens — vivid purple in brown forest floor. Color fades with age so most spectacular specimens are youngest."
},
{
    "id": "trametes-gibbosa",
    "name": "False Turkey Tail",
    "scientific_name": "Trametes gibbosa",
    "aliases": [
        "cloud bracket",
        "witches butter"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "kidney",
            "fan",
            "semicircular"
        ],
        "colors": [
            "white",
            "silvery",
            "gray-white",
            "blotched-gray"
        ],
        "diameter_cm": [
            2,
            8
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "n/a",
        "colors": [
            "white",
            "blotchy"
        ]
    },
    "stem": {
        "colors": [],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "year-round"
    ],
    "distribution": "Northern Hemisphere on hardwoods",
    "regions": [
        "asia",
        "europe",
        "north-america"
    ],
    "description": "Thin soft bracket with irregular white-to-silvery zones on dead/dying hardwood logs. Superficially resembles Trametes versicolor but lacks concentric color bands. Too leathery to eat.",
    "lookalikes": [
        {
            "name": "Trametes versicolor (True turkey tail)",
            "distinguish": "Distinctive colorful concentric zones. T. gibbosa is monotone white/silvery."
        },
        {
            "name": "Stereum ostrea (False turkey tail)",
            "distinguish": "Smooth underside no pores. Both T. gibbosa and True turkey tail have pores."
        }
    ],
    "fun_fact": "Called witches butter because silvery-white bracket gleams eerily in moonlight on dark logs."
},
{
    "id": "boletus-badius",
    "name": "Crimson Bolete / Steinpilz",
    "scientific_name": "Boletus badius",
    "aliases": [
        "cep",
        "stanley bolete",
        "steinpilz"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "chestnut",
            "brown",
            "reddish-brown"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "n/a",
        "colors": [
            "yellow",
            "greenish-yellow"
        ]
    },
    "stem": {
        "colors": [
            "brown",
            "dark brown"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "olive-brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Europe, North America, Asia",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "Rich chestnut-brown bolete known as Steinpilz in German — prized culinary treasure. Unlike many brown-capped boletes it lacks King Bolete netting and has uniformly dark stem without ring. Pores turn greenish with age. Drying intensifies nutty aroma.",
    "lookalikes": [
        {
            "name": "Boletus edulis (king bolete)",
            "distinguish": "Lighter cap netted pale stem cream/yellow pores not greenish."
        },
        {
            "name": "Xerocomellus chrysenteron",
            "distinguish": "Blue-staining pores and stem gray-brown cap. Does NOT stain blue."
        }
    ],
    "fun_fact": "In Italy called ceppo (the root/stump) — top-shelf European foraging prize alongside porcino."
},
{
    "id": "psilocybe-serbica",
    "name": "Serbian Psilocybe",
    "scientific_name": "Psilocybe serbica",
    "aliases": [
        "serbian magic mushroom"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "bell"
        ],
        "colors": [
            "amber",
            "honey",
            "golden-brown"
        ],
        "diameter_cm": [
            2,
            5
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "purple-brown",
            "dark brown"
        ]
    },
    "stem": {
        "colors": [
            "yellow-brown",
            "blue-staining"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "dark purple-brown",
    "habitat": "grassland",
    "substrate": "dung",
    "ecology": "coprophilous",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Southeastern Europe dung habitats",
    "regions": [
        "europe"
    ],
    "description": "Psychoactive coprophilous psilocybe on herbivore dung. Amber-brown cap becoming viscid when moist, attached gills turning purple-brown to black, stem typically stains blue when bruised. Contains psilocybin and psilocin.",
    "lookalikes": [
        {
            "name": "Panaeolus cyanescens",
            "distinguish": "Blues faster/more intensely different gill attachment."
        },
        {
            "name": "Gymnopilus species",
            "distinguish": "Orange spore print not dark purple-brown. Stains blue on different substrates."
        }
    ],
    "fun_fact": "Named for Serbia but genus spans globe. All psilocybes share blue-staining trait when injured."
},
{
    "id": "pholiota-flammans",
    "name": "Flaming Pholiota",
    "scientific_name": "Pholiota flammans",
    "aliases": [
        "fiery scale",
        "flame pholiota"
    ],
    "edibility": "unknown",
    "cap": {
        "shape": [
            "convex",
            "bell",
            "hemispherical"
        ],
        "colors": [
            "bright orange-yellow",
            "golden-yellow",
            "scaly-orange"
        ],
        "diameter_cm": [
            3,
            8
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "yellow",
            "golden"
        ]
    },
    "stem": {
        "colors": [
            "yellow",
            "orange"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "brown",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "autumn"
    ],
    "distribution": "Northern Hemisphere on conifers and hardwoods",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "Startlingly bright golden-orange Pholiota covered in shiny scales growing in dense clusters on dead trees. Fiery coloration impossible to miss among browner wood-decayers. Scales golden-orange appressed. Generally inedible or unknown — best admired.",
    "lookalikes": [
        {
            "name": "Pholiota squarrosa",
            "distinguish": "Brownish cap strongly upcurving sharp spines not bright orange."
        },
        {
            "name": "Laetiporus sulphureus",
            "distinguish": "Shelf-forming not stacked clusters. No ring on stem."
        }
    ],
    "fun_fact": "So brightly colored it looks fluorescent against dark wood — traffic cone paint for fungi."
},
{
    "id": "tricholoma-saponaceum",
    "name": "Soap-Truss",
    "scientific_name": "Tricholoma saponaceum",
    "aliases": [
        "soap scented toadstool",
        "soapy knight"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "convex",
            "flat",
            "depressed"
        ],
        "colors": [
            "greenish-gray",
            "olive-gray",
            "dull green"
        ],
        "diameter_cm": [
            5,
            12
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "cream",
            "white",
            "pinkish"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "gray-green"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "autumn"
    ],
    "distribution": "Pacific Northwest Rocky Mountains Europe",
    "regions": [
        "north-america",
        "europe",
        "asia"
    ],
    "description": "Dull greenish-gray to olive-gray Tricholoma with distinct soap odor when crushed. Whitish to pinkish attached gills white spore print. Abundant in Pacific Northwest and Rocky Mountains. Tough texture soapy smell make it inedible.",
    "lookalikes": [
        {
            "name": "Tricholoma equestre",
            "distinguish": "Yellow cap and gills no soap odor sometimes considered poisonous."
        },
        {
            "name": "Other gray Tricholoma",
            "distinguish": "Only T. saponaceum has distinctive soap odor. Crush gills to check."
        }
    ],
    "fun_fact": "Smells like a bar of Dove soap sitting in rain — weirdly specific sensory detail separates it from every other gray forest mushroom."
},
{
    "id": "armillaria-nabsnona",
    "name": "Hemlock Honey Fungus",
    "scientific_name": "Armillaria nabsnona",
    "aliases": [
        "western honey mushroom",
        "hemlock honey mushroom",
        "Armillaria tsugae"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "honey",
            "yellow-brown",
            "tan"
        ],
        "diameter_cm": [
            3,
            10
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "brown",
            "yellow-brown"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "parasitic",
    "season": [
        "autumn"
    ],
    "distribution": "Western North America; often on hemlock and other hardwoods",
    "regions": [
        "north-america"
    ],
    "description": "A western honey mushroom (Armillaria nabsnona) frequently found on hemlock and other trees in the Pacific Northwest. Clustered honey-tan caps, white attached gills, ringed stem. Edible only when thoroughly cooked; deadly Galerina lookalikes share the same logs.",
    "lookalikes": [
        {
            "name": "Armillaria mellea",
            "distinguish": "Very similar clustered honey mushrooms; host and region help, microscopy/DNA confirm."
        },
        {
            "name": "Galerina marginata",
            "distinguish": "Smaller, rusty-brown spore print, on wood. Deadly. Never eat honey mushrooms without a white spore print."
        }
    ],
    "host_trees": [
        "hemlock"
    ],
    "fun_fact": "A western honey mushroom that often shows up on hemlock — cook thoroughly, and never skip the Galerina check.",
},
{
    "id": "sarcomyxa-serotina",
    "name": "Green Oyster Mushroom",
    "scientific_name": "Sarcomyxa serotina",
    "aliases": [
        "late fall oyster",
        "olive oysterling",
        "Panellus serotinus",
        "Pleurotus grueneri",
        "green oyster"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "fan",
            "shelf"
        ],
        "colors": [
            "olive-green",
            "green",
            "yellow-green"
        ],
        "diameter_cm": [
            3,
            12
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "close",
        "colors": [
            "yellow",
            "orange-yellow"
        ]
    },
    "stem": {
        "colors": [
            "yellow",
            "orange"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "yellow",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "autumn",
        "winter"
    ],
    "distribution": "Northern Hemisphere, late season on hardwoods",
    "regions": [
        "north-america",
        "europe",
        "asia"
    ],
    "description": "The late-fall / olive oysterling (Sarcomyxa serotina, formerly Panellus serotinus). Fan-shaped olive to green-yellow caps with yellow-orange gills on a short stubby stem, fruiting in cold weather on dead hardwood. Edible but often viscid and modest; cook well.",
    "lookalikes": [
        {
            "name": "Pleurotus ostreatus",
            "distinguish": "True oysters are usually grey/tan/white, not olive-green, and fruit on a broader season."
        },
        {
            "name": "Panellus stipticus",
            "distinguish": "Much smaller, tan, astringent, sometimes bioluminescent. Not an oyster substitute."
        }
    ],
    "fun_fact": "One of the last edible wood-lovers of the year — it shrugs off frost that shuts down true oysters."
},
{
    "id": "mycena-epipterygia",
    "name": "Green Mycena",
    "scientific_name": "Mycena epipterygia",
    "aliases": [
        "yellow-green mycena",
        "green bonnet",
        "Mycena virens"
    ],
    "edibility": "unknown",
    "cap": {
        "shape": [
            "bell",
            "conical",
            "convex"
        ],
        "colors": [
            "yellow-green",
            "olive-green",
            "pale green"
        ],
        "diameter_cm": [
            1,
            3
        ]
    },
    "gills": {
        "attachment": "adnate",
        "spacing": "close",
        "colors": [
            "white",
            "pale yellow"
        ]
    },
    "stem": {
        "colors": [
            "yellow-green",
            "yellow"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "autumn",
        "winter"
    ],
    "distribution": "Widespread in temperate forests",
    "regions": [
        "north-america",
        "europe",
        "asia"
    ],
    "description": "A small viscid yellow-green Mycena. The cap skin is peelable and slimy when wet; the stem is the same yellow-green. Common on mossy wood and debris. Not an eating mushroom — too small, and Mycena edibility is poorly established.",
    "lookalikes": [
        {
            "name": "Mycena chlorophos",
            "distinguish": "Bioluminescent tropical species; glows in the dark. Not yellow-green viscid like epipterygia."
        },
        {
            "name": "Mycena viscosa",
            "distinguish": "Also viscid; typically more brown-olive and less clearly yellow-green."
        }
    ],
    "fun_fact": "The whole cap cuticle peels off like a tiny wet sticker — a field trick for this species."
},
{
    "id": "amanita-flavoconia",
    "name": "Slender Amanita",
    "scientific_name": "Amanita flavoconia",
    "aliases": [
        "yellow patches",
        "yellow-dust Amanita",
        "Amanita tenuifolia"
    ],
    "edibility": "unknown",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "yellow",
            "orange-yellow",
            "ochre"
        ],
        "diameter_cm": [
            3,
            9
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "white",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "yellow",
            "yellow-white"
        ],
        "ring": True,
        "volva": True
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Eastern North America under hardwoods",
    "regions": [
        "north-america"
    ],
    "description": "Amanita flavoconia (yellow patches): yellow to orange-yellow cap with powdery yellow warts, a ring, and a volva. Treat every Amanita as not-for-eating.",
    "lookalikes": [
        {
            "name": "Amanita muscaria",
            "distinguish": "Typically red/orange with white warts, not yellow powder. Still toxic."
        },
        {
            "name": "Amanita phalloides",
            "distinguish": "Greenish-yellow, smoother cap, deadly. When in doubt, leave all Amanitas."
        }
    ],
    "fun_fact": "The yellow 'patches' are universal-veil dust that rubs off on your fingers."
},
{
    "id": "gliophorus-psittacinus",
    "name": "Purpling Waxy Cap",
    "scientific_name": "Gliophorus psittacinus",
    "aliases": [
        "parrot waxcap",
        "parrot toadstool",
        "Hygrocybe psittacina",
        "Hygrocybe purpurascens"
    ],
    "edibility": "unknown",
    "cap": {
        "shape": [
            "convex",
            "bell",
            "flat"
        ],
        "colors": [
            "green",
            "yellow",
            "pink",
            "purple"
        ],
        "diameter_cm": [
            1,
            4
        ]
    },
    "gills": {
        "attachment": "adnate",
        "spacing": "close",
        "colors": [
            "green",
            "yellow",
            "pink"
        ]
    },
    "stem": {
        "colors": [
            "green",
            "yellow"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "grassland",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "autumn"
    ],
    "distribution": "Grasslands and mossy lawns, widespread",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "Parrot waxcap (Gliophorus psittacinus): a slimy small waxcap that starts green and shifts through yellow, pink, and purplish as it ages. Waxy, flexible gills. Edibility is not well established — leave it.",
    "lookalikes": [
        {
            "name": "Hygrocybe conica",
            "distinguish": "Conical, blackens when bruised, not green-then-rainbow."
        },
        {
            "name": "Hygrocybe punicea",
            "distinguish": "Larger crimson waxcap, not viscid-green."
        }
    ],
    "fun_fact": "Named for parrots because a single cap can wear most of the rainbow before it fades."
},
{
    "id": "laccaria-bicolor",
    "name": "Double-spored Laccaria",
    "scientific_name": "Laccaria bicolor",
    "aliases": [
        "bicoloured deceiver",
        "two-colored deceiver",
        "Laccaria bijuncta"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "depressed"
        ],
        "colors": [
            "orange-brown",
            "pink-brown",
            "lilac"
        ],
        "diameter_cm": [
            2,
            6
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "distant",
        "colors": [
            "lilac",
            "purple",
            "pink"
        ]
    },
    "stem": {
        "colors": [
            "orange-brown",
            "lilac"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Temperate forests, often with pine and birch",
    "regions": [
        "north-america",
        "europe",
        "asia"
    ],
    "description": "Laccaria bicolor, the bicoloured deceiver: orange-brown cap with distinctly lilac/purple gills and often a lilac-fuzzy stem base. Mycorrhizal, common, edible but not choice.",
    "lookalikes": [
        {
            "name": "Laccaria amethystina",
            "distinguish": "Entirely vivid violet, not just the gills."
        },
        {
            "name": "Laccaria laccata",
            "distinguish": "Cinnamon-brown throughout, no lilac gills."
        }
    ],
    "fun_fact": "Forestry researchers use L. bicolor as a model mycorrhizal partner for tree seedlings."
},
{
    "id": "panaeolus-papilionaceus",
    "name": "Lapland Mottlegill",
    "scientific_name": "Panaeolus papilionaceus",
    "aliases": [
        "petticoat mottlegill",
        "hoop petticoat",
        "Panaeolus lapponicus"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "bell",
            "convex"
        ],
        "colors": [
            "grey-brown",
            "tan",
            "white-appendiculate"
        ],
        "diameter_cm": [
            1,
            4
        ]
    },
    "gills": {
        "attachment": "adnate",
        "spacing": "crowded",
        "colors": [
            "mottled grey",
            "black"
        ]
    },
    "stem": {
        "colors": [
            "grey",
            "brown"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "black",
    "habitat": "grassland",
    "substrate": "dung",
    "ecology": "saprotrophic",
    "season": [
        "spring",
        "summer",
        "autumn"
    ],
    "distribution": "Cosmopolitan on herbivore dung",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "Petticoat mottlegill (Panaeolus papilionaceus): bell-shaped cap with a fringed white veil remnant ('petticoat'), mottled black gills, on dung. Not a psychoactive lookalike of Panaeolus cinctulus / Psilocybe; inedible.",
    "lookalikes": [
        {
            "name": "Panaeolus cinctulus",
            "distinguish": "Often a darker band at the cap margin; some collections are psychoactive. Do not eat either."
        },
        {
            "name": "Panaeolus cyanescens",
            "distinguish": "Blues strongly, pale cap, tropical dung. Psychoactive and controlled."
        }
    ],
    "fun_fact": "The white jagged cap margin looks like a tiny lace petticoat — that's the leftover veil."
},
{
    "id": "pluteus-salicinus",
    "name": "Ink-pluteus",
    "scientific_name": "Pluteus salicinus",
    "aliases": [
        "willow pluteus",
        "Pluteus atramentarius"
    ],
    "edibility": "unknown",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "grey",
            "grey-green",
            "olive-grey"
        ],
        "diameter_cm": [
            3,
            8
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "white",
            "pink"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "grey"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "pink",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Temperate regions on decaying wood, often willow",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "Willow pluteus (Pluteus salicinus): grey to grey-green cap, free gills that turn pink, pink spore print, on wood. Some collections bruise blue-green and contain psilocybin. Not the true inky cap (Coprinopsis atramentaria), which deliquesces to black ink.",
    "lookalikes": [
        {
            "name": "Pluteus cervinus",
            "distinguish": "Larger brown deer mushroom, no green-grey tones, not typically blue-bruising."
        },
        {
            "name": "Coprinopsis atramentaria",
            "distinguish": "True inky cap: deliquesces to black ink, white spore print becoming black, not pink."
        }
    ],
    "fun_fact": "A wood-rotting Pluteus that can bruise blue — rare company outside the well-known Psilocybe group."
},
{
    "id": "lactarius-sanguifluus",
    "name": "Bleeding Tricholoma",
    "scientific_name": "Lactarius sanguifluus",
    "aliases": [
        "bloody milk cap",
        "saffron milk cap relative",
        "Tricholoma sanguifluum"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "convex",
            "depressed",
            "funnel"
        ],
        "colors": [
            "orange",
            "wine-red",
            "orange-brown"
        ],
        "diameter_cm": [
            5,
            12
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "crowded",
        "colors": [
            "orange",
            "wine-red"
        ]
    },
    "stem": {
        "colors": [
            "orange",
            "wine-red"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "cream",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "autumn"
    ],
    "distribution": "Southern Europe and Mediterranean under pine",
    "regions": [
        "europe"
    ],
    "description": "Bloody milk cap (Lactarius sanguifluus): orange-wine funnel with dark-red latex when cut. Choice edible in the Mediterranean, mycorrhizal with pine.",
    "lookalikes": [
        {
            "name": "Lactarius deliciosus",
            "distinguish": "Carrot-orange milk, not wine-red. Also a choice pine milk cap."
        },
        {
            "name": "Lactarius torminosus",
            "distinguish": "Pinkish bearded cap, white acrid milk, under birch. Not edible."
        }
    ],
    "fun_fact": "Cut the gills and they 'bleed' wine-red milk — the easiest field ID in the deliciousus group."
},
{
    "id": "hygrophoropsis-aurantiaca",
    "name": "False Chanterelle",
    "scientific_name": "Hygrophoropsis aurantiaca",
    "aliases": [
        "false chanterelle"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "funnel",
            "convex"
        ],
        "colors": [
            "orange",
            "yellow"
        ],
        "diameter_cm": [
            2,
            10
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "crowded",
        "colors": [
            "orange",
            "yellow"
        ]
    },
    "stem": {
        "colors": [
            "orange",
            "yellow"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere, especially conifer woods and woody debris",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "Orange funnel that fools chanterelle hunters. It has true, repeatedly forked gills (not blunt ridges), a softer flimsy cap, and a white spore print. Usually causes GI upset; never a substitute for Cantharellus.",
    "lookalikes": [
        {
            "name": "Cantharellus cibarius",
            "distinguish": "Blunt forked ridges, not true gills; apricot smell; firmer flesh; yellow-ochre spores."
        },
        {
            "name": "Omphalotus olearius",
            "distinguish": "Grows in clusters on wood, glows in the dark, and is more seriously poisonous."
        }
    ],
    "fun_fact": "The forked true gills are the giveaway: pinch a 'gill' — a chanterelle's ridges are blunt folds, not blades."
},
{
    "id": "turbinellus-floccosus",
    "name": "Scaly Vase Chanterelle",
    "scientific_name": "Turbinellus floccosus",
    "aliases": [
        "woolly chanterelle",
        "scaly vase",
        "Gomphus floccosus"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "vase",
            "funnel"
        ],
        "colors": [
            "orange",
            "red",
            "orange-red"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "False-gills",
        "colors": [
            "yellow",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "orange",
            "tan"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "ochre",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Western North America and East Asia under conifers",
    "regions": [
        "north-america",
        "asia"
    ],
    "description": "A woolly orange vase, formerly Gomphus floccosus. The scaly interior and hollow funnel look vaguely like a chanterelle, but it is a GI toxin and not an edible Cantharellus.",
    "lookalikes": [
        {
            "name": "Cantharellus formosus",
            "distinguish": "Smooth (not scaly) cap, true chanterelle ridges, Pacific golden color, choice edible."
        },
        {
            "name": "Craterellus cornucopioides",
            "distinguish": "Thin black trumpet, not a scaly orange vase."
        }
    ],
    "fun_fact": "People still call it Gomphus floccosus in older keys — same scaly vase, new genus."
},
{
    "id": "lactarius-torminosus",
    "name": "Woolly Milkcap",
    "scientific_name": "Lactarius torminosus",
    "aliases": [
        "bearded milkcap",
        "woolly milk cap"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "funnel"
        ],
        "colors": [
            "pink",
            "orange",
            "tan"
        ],
        "diameter_cm": [
            4,
            12
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "pink",
            "cream"
        ]
    },
    "stem": {
        "colors": [
            "pink",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "cream",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere with birch",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "Pinkish-orange milk cap with a densely bearded, inrolled margin and white, fiercely acrid latex. Mycorrhizal with birch. Causes GI poisoning if eaten raw or undercooked; not a saffron milk cap.",
    "lookalikes": [
        {
            "name": "Lactarius deliciosus",
            "distinguish": "Orange carrot milk, green-staining bruises, under pine — not a shaggy pink birch cap."
        },
        {
            "name": "Lactarius sanguifluus",
            "distinguish": "Wine-red latex and Mediterranean pine woods."
        }
    ],
    "fun_fact": "Torminosus means 'causing colic' — the white milk is a warning, not a condiment.",
    "host_trees": [
        "birch"
    ]
},
{
    "id": "pleurocybella-porrigens",
    "name": "Angel Wings",
    "scientific_name": "Pleurocybella porrigens",
    "aliases": [
        "angel wing"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "fan",
            "shell"
        ],
        "colors": [
            "white"
        ],
        "diameter_cm": [
            2,
            10
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "crowded",
        "colors": [
            "white"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "autumn",
        "winter"
    ],
    "distribution": "Northern Hemisphere on rotting conifer wood",
    "regions": [
        "north-america",
        "asia",
        "europe"
    ],
    "description": "Thin, pure-white petal-like shelves on conifer logs. Long treated as an oyster look-alike edible; a 2004 Japanese outbreak of acute encephalopathy (especially in people with kidney disease) ended that. Do not eat.",
    "lookalikes": [
        {
            "name": "Pleurotus ostreatus",
            "distinguish": "Thicker flesh, grows on hardwood, lilac-grey to tan (not paper-white petals), denser stem."
        },
        {
            "name": "Pleurotus pulmonarius",
            "distinguish": "Summer oyster on hardwood; not thin white fans on conifer."
        }
    ],
    "fun_fact": "The 2004 outbreak is why field guides quietly moved this off the edible list — white fans on fir are not oysters."
},
{
    "id": "tricholoma-pardinum",
    "name": "Tiger Trich",
    "scientific_name": "Tricholoma pardinum",
    "aliases": [
        "leopard knight",
        "dirty trich",
        "tiger knight"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "gray",
            "white",
            "grey"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Europe and North America in calcareous woods",
    "regions": [
        "europe",
        "north-america"
    ],
    "description": "A stout grey-white trich with dark leopard-spot scales on the cap. Severe GI poisoning; it is the classic toxic look-alike of milder grey trichs.",
    "lookalikes": [
        {
            "name": "Tricholoma terreum",
            "distinguish": "Smaller, uniformly mouse-grey fibrils, not coarse leopard scales; still not a beginner's edible."
        },
        {
            "name": "Tricholoma saponaceum",
            "distinguish": "Soap smell and a green-flushing cut, not spotted scales."
        }
    ],
    "fun_fact": "Pardinum means 'leopard-like' — those dark cap scales are the field mark, not a suggestion."
},
{
    "id": "pholiotina-rugosa",
    "name": "Deadly Conocybe",
    "scientific_name": "Pholiotina rugosa",
    "aliases": [
        "Conocybe rugosa",
        "Conocybe filaris",
        "wrinkled pholiotina"
    ],
    "edibility": "deadly",
    "cap": {
        "shape": [
            "conical",
            "bell"
        ],
        "colors": [
            "brown",
            "tan",
            "yellow-brown"
        ],
        "diameter_cm": [
            1,
            3
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "rusty",
            "brown"
        ]
    },
    "stem": {
        "colors": [
            "tan",
            "brown"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "rusty-brown",
    "habitat": "garden",
    "substrate": "compost",
    "ecology": "saprotrophic",
    "season": [
        "spring",
        "summer",
        "autumn"
    ],
    "distribution": "Temperate gardens, woodchips, and lawns worldwide",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "Tiny cinnamon-brown cone with a membranous ring on a skinny stem. Contains amatoxins — the same liver toxins as death caps and galerinas. Common in urban mulch. Never nibble lawn cones with a ring.",
    "lookalikes": [
        {
            "name": "Galerina marginata",
            "distinguish": "On rotting wood, viscid brown cap, also deadly amatoxins — different habitat, same outcome."
        },
        {
            "name": "Psilocybe cubensis",
            "distinguish": "Purple-black spores and usually no delicate membranous ring like this lawn cone."
        }
    ],
    "fun_fact": "Older books call it Conocybe filaris or C. rugosa. The ring plus rusty spores is the trap in woodchip beds."
},
{
    "id": "lepiota-subincarnata",
    "name": "Fatal Dapperling",
    "scientific_name": "Lepiota subincarnata",
    "aliases": [
        "deadly dapperling",
        "deadly parasol",
        "Lepiota josserandii"
    ],
    "edibility": "deadly",
    "cap": {
        "shape": [
            "convex",
            "bell"
        ],
        "colors": [
            "pink",
            "brown",
            "white"
        ],
        "diameter_cm": [
            2,
            7
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "white"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "pink"
        ],
        "ring": True,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "garden",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Europe and North America in parks, gardens, and woodland edges",
    "regions": [
        "europe",
        "north-america"
    ],
    "description": "Small pinkish-brown scaly parasol with free white gills and a ring. Amatoxins. It is the reason 'little Lepiota' is a hard no — not a baby shaggy parasol or parasol mushroom.",
    "lookalikes": [
        {
            "name": "Chlorophyllum rhacodes",
            "distinguish": "Much larger, shaggy brown scales, white spores that do not print green; still a GI risk for some people."
        },
        {
            "name": "Lepiota cristata",
            "distinguish": "Hot-rubber smell and a sharply contrasting brown-on-white cap; also not edible."
        }
    ],
    "fun_fact": "Also filed as Lepiota josserandii. If it looks like a tiny parasol, leave it."
},
{
    "id": "craterellus-fallax",
    "name": "Eastern Black Trumpet",
    "scientific_name": "Craterellus fallax",
    "aliases": [
        "false black trumpet"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "funnel",
            "vase"
        ],
        "colors": [
            "black",
            "brown",
            "gray"
        ],
        "diameter_cm": [
            2,
            8
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "distant",
        "colors": [
            "gray",
            "brown",
            "salmon"
        ]
    },
    "stem": {
        "colors": [
            "black",
            "gray"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "pink",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Eastern North America",
    "regions": [
        "north-america"
    ],
    "description": "The eastern North American black trumpet. Nearly identical to European C. cornucopioides except the spore print is salmon-pink, not white. Choice edible — 'false' here means a different species, not a toxic mimic.",
    "lookalikes": [
        {
            "name": "Craterellus cornucopioides",
            "distinguish": "White to cream spores; the European / western counterpart, equally choice."
        },
        {
            "name": "Cantharellus cibarius",
            "distinguish": "Golden, fleshy ridges, not a thin black vase."
        }
    ],
    "fun_fact": "Fallax means 'deceptive' — it fooled mycologists, not foragers. Same kitchen as the European trumpet."
},
{
    "id": "mycena-pura",
    "name": "Lilac Bonnet",
    "scientific_name": "Mycena pura",
    "aliases": [
        "lilac mycena",
        "radish mycena"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex",
            "bell"
        ],
        "colors": [
            "lilac",
            "pink",
            "violet"
        ],
        "diameter_cm": [
            2,
            6
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "close",
        "colors": [
            "lilac",
            "white"
        ]
    },
    "stem": {
        "colors": [
            "lilac",
            "pink"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "litter",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere woodland litter",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "A pretty lilac-pink mycena with a radish odor. Contains muscarine. Easy to confuse with wood blewits at a glance, but it is small, fragile, and a litter mushroom, not a chunky Clitocybe.",
    "lookalikes": [
        {
            "name": "Clitocybe nuda",
            "distinguish": "Much fleshier, stacked gills, garden-soil habit, choice edible when correctly IDed."
        },
        {
            "name": "Laccaria amethystina",
            "distinguish": "Thick distant gills and a tough fibrous stem, not a fragile bonnet."
        }
    ],
    "fun_fact": "The radish smell is a decent hint — blewits smell perfumed, not like a salad."
},
{
    "id": "helvella-crispa",
    "name": "White Saddle",
    "scientific_name": "Helvella crispa",
    "aliases": [
        "elfin saddle",
        "common white helvel",
        "fluted white elfin saddle"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "saddle",
            "lobed",
            "irregular"
        ],
        "colors": [
            "white",
            "cream"
        ],
        "diameter_cm": [
            2,
            6
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [
            "white",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere woods, often along paths",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "White, irregularly saddle-shaped cap on a deeply ribbed, fluted stem. Not a morel. Helvellas are generally treated as inedible (some contain gyromitrin-related compounds); do not cook them as false morels either.",
    "lookalikes": [
        {
            "name": "Helvella lacunosa",
            "distinguish": "Dark grey to black cap, same fluted stem."
        },
        {
            "name": "Morchella esculenta",
            "distinguish": "Honeycomb pits fused to a hollow stem — not a floppy white saddle."
        }
    ],
    "fun_fact": "The stem looks sculpted: deep longitudinal ribs, hollow chambers, no honeycomb cap."
},
{
    "id": "aleuria-aurantia",
    "name": "Orange Peel Fungus",
    "scientific_name": "Aleuria aurantia",
    "aliases": [
        "orange peel"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "cup",
            "irregular"
        ],
        "colors": [
            "orange"
        ],
        "diameter_cm": [
            2,
            10
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [
            "orange"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "autumn"
    ],
    "distribution": "Widespread on disturbed soil, paths, and woodland banks",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "Bright orange cups that look like discarded orange peel on bare ground. Edible but thin and bland. No gills, no stem to speak of.",
    "lookalikes": [
        {
            "name": "Sarcoscypha austriaca",
            "distinguish": "Deeper scarlet cups, often on buried sticks in late winter/spring."
        },
        {
            "name": "Aleuria rhenana",
            "distinguish": "Stalked orange cups, not the common stemless peel."
        }
    ],
    "fun_fact": "If it looks like someone emptied a citrus bin on a trail cut, it is probably this."
},
{
    "id": "artomyces-pyxidatus",
    "name": "Crown-tipped Coral",
    "scientific_name": "Artomyces pyxidatus",
    "aliases": [
        "crown coral",
        "candelabra coral"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "branched",
            "coral"
        ],
        "colors": [
            "white",
            "tan",
            "cream"
        ],
        "diameter_cm": [
            3,
            12
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [
            "white",
            "tan"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Eastern North America on decaying hardwood",
    "regions": [
        "north-america"
    ],
    "description": "White to tan coral fungus whose branch tips are crown-shaped with 3–6 points. Grows on rotting wood, not soil. Edible when young; still easy to mix with soil-dwelling Ramaria, some of which are GI-toxic.",
    "lookalikes": [
        {
            "name": "Ramaria",
            "distinguish": "Usually on ground, tips not neatly crown-cut; some species are poisonous."
        },
        {
            "name": "Clavulina cristata",
            "distinguish": "Crested but not candelabra-crowned tips; more flattened branches."
        }
    ],
    "fun_fact": "Look straight down on a tip: a tiny castle turret. That crown is the ID."
},
{
    "id": "lyophyllum-decastes",
    "name": "Fried Chicken Mushroom",
    "scientific_name": "Lyophyllum decastes",
    "aliases": [
        "clustered toughshank",
        "Lyophyllum aggregatum"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "gray",
            "brown",
            "tan"
        ],
        "diameter_cm": [
            4,
            12
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "gray"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "urban",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Disturbed ground, roadsides, and parkland in the Northern Hemisphere",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "Dense clusters of grey-brown caps on tough white stems. A well-known edible of compacted soil — and a look-alike trap if an Entoloma or Clitocybe is in the cluster. Confirm white spores and the clustered habit.",
    "lookalikes": [
        {
            "name": "Clitocybe nebularis",
            "distinguish": "Clouded Funnel is usually solitary-to-gregarious with a strong odor; not a tight fried-chicken cluster."
        },
        {
            "name": "Armillaria mellea",
            "distinguish": "On wood, with a ring, honey-yellow caps — honey fungus, not this soil cluster."
        }
    ],
    "fun_fact": "The common name is about the cooked texture, not the flavor. Confirm it is not an Entoloma before the skillet."
},
{
    "id": "meripilus-sumstinei",
    "name": "Black-staining Polypore",
    "scientific_name": "Meripilus sumstinei",
    "aliases": [
        "black-staining meripilus"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "rosette",
            "shelf"
        ],
        "colors": [
            "brown",
            "gray",
            "tan"
        ],
        "diameter_cm": [
            20,
            50
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": [
            "white"
        ]
    },
    "stem": {
        "colors": [
            "brown",
            "tan"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "roots",
    "ecology": "parasitic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Eastern North America at the base of oaks and other hardwoods",
    "regions": [
        "north-america"
    ],
    "description": "A large rosette of overlapping grey-brown caps with white pores that bruise black within minutes. The classic hen-of-the-woods look-alike. Edible when very young and tender; black-staining and coarser than Grifola.",
    "lookalikes": [
        {
            "name": "Grifola frondosa",
            "distinguish": "Many small grey-brown fronds, pores that do not flash black, choice edible."
        },
        {
            "name": "Bondarzewia berkeleyi",
            "distinguish": "Huge cream shelves, no black bruise, tougher flesh."
        }
    ],
    "fun_fact": "Scratch a pore surface. If it inks black in a minute, it is Meripilus, not hen of the woods."
},
{
    "id": "suillus-granulatus",
    "name": "Weeping Bolete",
    "scientific_name": "Suillus granulatus",
    "aliases": [
        "granulated bolete",
        "granulated slippery jack"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex"
        ],
        "colors": [
            "yellow",
            "yellow-brown",
            "tan"
        ],
        "diameter_cm": [
            4,
            12
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": [
            "yellow"
        ]
    },
    "stem": {
        "colors": [
            "yellow",
            "cream"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "cinnamon-brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Northern Hemisphere with two-needle pines",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "A viscid yellow-brown pine bolete whose young pores 'weep' milky droplets and whose stem is dotted with granules. No ring — that is how you split it from Slippery Jack (S. luteus). Edible; peel the slimy cap.",
    "lookalikes": [
        {
            "name": "Suillus luteus",
            "distinguish": "Has a glutinous ring; otherwise a similar pine slippery jack."
        },
        {
            "name": "Suillus americanus",
            "distinguish": "Brighter yellow, often with reddish cap streaks, under eastern white pine."
        }
    ],
    "fun_fact": "Granulatus is the dots on the stem and the beads on the pores — a weeping, ringless pine bolete.",
    "host_trees": [
        "pine"
    ]
},
{
    "id": "tricholoma-terreum",
    "name": "Grey Knight",
    "scientific_name": "Tricholoma terreum",
    "aliases": [
        "grey knight",
        "gray knight",
        "mouse tricholoma",
        "mouse mushroom"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "gray",
            "grey"
        ],
        "diameter_cm": [
            4,
            8
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "crowded",
        "colors": [
            "white",
            "grey"
        ]
    },
    "stem": {
        "colors": [
            "white",
            "grey"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "autumn"
    ],
    "distribution": "Coniferous woods in Europe and North America; also under planted pine in Australia and New Zealand",
    "regions": [
        "europe",
        "north-america",
        "oceania"
    ],
    "description": "A small mouse-grey pine trich with a finely fibrillose cap, not leopard-spot scales. Sold as edible in some markets, but it is toxic in very high quantities and is the classic look-alike of the GI-toxic Tiger Trich. Not a beginner's edible.",
    "lookalikes": [
        {
            "name": "Tricholoma pardinum",
            "distinguish": "Stouter, with coarse dark leopard-spot scales; severe GI poison. Terreum is smaller and uniformly mouse-grey."
        },
        {
            "name": "Tricholoma saponaceum",
            "distinguish": "Soap smell and a green-flushing cut, not a mouse-grey fibrillose cap."
        }
    ],
    "fun_fact": "Terreum means 'earthy' — the cap looks like mouse fur, which is the field mark against the leopard-scaled Tiger Trich.",
    "host_trees": [
        "pine"
    ]
},
{
    "id": "helvella-lacunosa",
    "name": "Slate Grey Saddle",
    "scientific_name": "Helvella lacunosa",
    "aliases": [
        "slate grey saddle",
        "fluted black elfin saddle"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "saddle",
            "lobed",
            "irregular"
        ],
        "colors": [
            "gray",
            "black"
        ],
        "diameter_cm": [
            2,
            5
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [
            "gray",
            "black"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Eastern North America and Europe, near deciduous and coniferous trees",
    "regions": [
        "europe",
        "north-america"
    ],
    "description": "A dark grey to black, irregularly saddle-shaped cap on a deeply fluted, chambered stem with fuzzy undersurfaces. Same architecture as White Saddle, just slate instead of cream. Helvellas are generally treated as inedible (some contain gyromitrin-related compounds); not a morel.",
    "lookalikes": [
        {
            "name": "Helvella crispa",
            "distinguish": "White to cream cap, same fluted stem."
        },
        {
            "name": "Morchella esculenta",
            "distinguish": "Honeycomb pits fused to a hollow stem — not a floppy grey saddle."
        }
    ],
    "fun_fact": "Lacunosa means 'full of pits' — the stem is a sculpture of longitudinal ribs and hollow chambers."
},
{
    "id": "sarcoscypha-austriaca",
    "name": "Scarlet Elf Cup",
    "scientific_name": "Sarcoscypha austriaca",
    "aliases": [
        "scarlet elf cup",
        "scarlet elfcup"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "cup"
        ],
        "colors": [
            "red",
            "scarlet"
        ],
        "diameter_cm": [
            1,
            5
        ]
    },
    "gills": {
        "attachment": "n/a",
        "spacing": "n/a",
        "colors": []
    },
    "stem": {
        "colors": [
            "white",
            "red"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "winter",
        "spring"
    ],
    "distribution": "Temperate Northern Hemisphere on fallen hardwood sticks",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "A brilliant scarlet cup on rotting hardwood twigs in late winter and early spring. Exterior paler and finely hairy. Edible but insubstantial — more of a garnish than a meal. North American 'scarlet cups' labelled Sarcoscypha coccinea are often this species.",
    "lookalikes": [
        {
            "name": "Aleuria aurantia",
            "distinguish": "Orange, not scarlet; fruits on soil in autumn, not on winter twigs."
        },
        {
            "name": "Sarcoscypha coccinea",
            "distinguish": "Near-twin; split by hair type and spores under a microscope, not by colour in the field."
        }
    ],
    "fun_fact": "One of the few mushrooms you can reliably hunt in January — a splash of red on wet sticks."
},
{
    "id": "lactarius-deterrimus",
    "name": "False Saffron Milkcap",
    "scientific_name": "Lactarius deterrimus",
    "aliases": [
        "false saffron milkcap",
        "spruce milkcap"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "funnel",
            "depressed"
        ],
        "colors": [
            "orange"
        ],
        "diameter_cm": [
            4,
            12
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "crowded",
        "colors": [
            "orange"
        ]
    },
    "stem": {
        "colors": [
            "orange"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "cream",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Europe and adjacent regions with spruce",
    "regions": [
        "europe",
        "asia"
    ],
    "description": "The spruce twin of Saffron Milkcap. Orange cap, often blotched green, with carrot-orange latex that slowly turns wine-red. Edible but usually ranked below true Saffron Milkcap — deterrimus means 'the worst'.",
    "lookalikes": [
        {
            "name": "Lactarius deliciosus",
            "distinguish": "Pine partner, not spruce; latex stays carrot-orange longer and the flavour is better."
        },
        {
            "name": "Lactarius torminosus",
            "distinguish": "Shaggy inrolled cap edge, white acrid latex; poisonous. Birch, not spruce."
        }
    ],
    "fun_fact": "If the trees are spruce and the milk goes maroon, you have deterrimus — the name is a culinary ranking, not a poison flag.",
    "host_trees": [
        "spruce"
    ]
},
{
    "id": "phellinus-igniarius",
    "name": "Willow Bracket",
    "scientific_name": "Phellinus igniarius",
    "aliases": [
        "willow bracket",
        "false tinder conk",
        "punk ash polypore"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "hoof",
            "shelf"
        ],
        "colors": [
            "brown",
            "black",
            "grey"
        ],
        "diameter_cm": [
            5,
            20
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "crowded",
        "colors": [
            "brown"
        ]
    },
    "stem": {
        "colors": [],
        "ring": False,
        "volva": False
    },
    "spore_print": "brown",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "year-round"
    ],
    "distribution": "Northern Hemisphere on willow, birch, and other hardwoods",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "A hard, cracked, charcoal-grey perennial conk that causes a white rot of willow and birch. Pores rusty-brown. Far too woody to eat. Not the true tinder fungus — that is Fomes fomentarius.",
    "lookalikes": [
        {
            "name": "Fomes fomentarius",
            "distinguish": "Hoof-shaped grey tinder fungus; pore surface is paler and the context is the classic amadou layer."
        },
        {
            "name": "Ganoderma applanatum",
            "distinguish": "Artist's conk has a white pore surface that draws brown when scratched; this one does not."
        }
    ],
    "fun_fact": "Igniarius means 'of fire' — old punk from this conk was used as tinder, which is why it gets confused with Fomes.",
    "host_trees": [
        "willow",
        "birch"
    ]
},
{
    "id": "leccinum-aurantiacum",
    "name": "Red-capped Scaber Stalk",
    "scientific_name": "Leccinum aurantiacum",
    "aliases": [
        "red-capped scaber stalk",
        "orange-capped bolete"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "convex"
        ],
        "colors": [
            "orange",
            "red"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "n/a",
        "colors": [
            "white",
            "gray"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "olive-brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Europe with aspen and poplar; similar orange Leccinum species occur in North America",
    "regions": [
        "europe",
        "asia"
    ],
    "description": "An orange-red capped bolete whose stem is scabrous with rusty-orange dots, not a net. Flesh slowly flushes pink-grey then blackens. Edible when well cooked; peel the cap and discard any that stay spongy. Not the catalog's Orange Bolete (Boletus aurantiacus), which has a reticulated, ringed stem.",
    "lookalikes": [
        {
            "name": "Leccinum scabrum",
            "distinguish": "Brown cap under birch, not orange-red under poplar."
        },
        {
            "name": "Boletus edulis",
            "distinguish": "White net on the stem, not scabers; pores stay pale then yellow-olive."
        }
    ],
    "fun_fact": "The stem scabers look like a rasp — that texture, not the orange cap, is the Leccinum tell.",
    "host_trees": [
        "poplar"
    ]
},
{
    "id": "amanita-velosa",
    "name": "Springtime Amanita",
    "scientific_name": "Amanita velosa",
    "aliases": [
        "springtime amanita",
        "veiled amanita",
        "bittersweet orange ringless amanita"
    ],
    "edibility": "choice",
    "cap": {
        "shape": [
            "convex",
            "flat"
        ],
        "colors": [
            "orange",
            "tan"
        ],
        "diameter_cm": [
            5,
            12
        ]
    },
    "gills": {
        "attachment": "free",
        "spacing": "crowded",
        "colors": [
            "white"
        ]
    },
    "stem": {
        "colors": [
            "white"
        ],
        "ring": False,
        "volva": True
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "winter",
        "spring"
    ],
    "distribution": "California, southern Oregon, and Baja California",
    "regions": [
        "north-america"
    ],
    "description": "A prized West-Coast spring edible: peach-orange cap, often with a single volval patch, striate margin, no ring, and a white cup at the base. Deadly white amanitas fruit in the same oak woods at the same time. If there is a ring, or the cap is white, walk away.",
    "lookalikes": [
        {
            "name": "Amanita ocreata",
            "distinguish": "White, with a ring, deadly amatoxins. Same season and oaks."
        },
        {
            "name": "Amanita phalloides",
            "distinguish": "Green-olive cap and a skirt-like ring; also deadly. Not peach and ringless."
        }
    ],
    "fun_fact": "Velosa means 'veiled' — the leftover volval patch on the cap is a scrap of the universal veil, not a reason to skip checking for a ring.",
    "host_trees": [
        "oak"
    ]
},
{
    "id": "infundibulicybe-gibba",
    "name": "Common Funnel",
    "scientific_name": "Infundibulicybe gibba",
    "aliases": [
        "common funnel",
        "funnel cap",
        "clitocybe gibba"
    ],
    "edibility": "edible",
    "cap": {
        "shape": [
            "funnel"
        ],
        "colors": [
            "tan",
            "buff",
            "pink"
        ],
        "diameter_cm": [
            3,
            8
        ]
    },
    "gills": {
        "attachment": "decurrent",
        "spacing": "crowded",
        "colors": [
            "cream",
            "white"
        ]
    },
    "stem": {
        "colors": [
            "buff",
            "tan"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Common in European woods; also reported in North America",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "A small pinkish-buff funnel with deeply decurrent gills, common on woodland soil. Edible, but the funnel group includes deadly small white species. Split it from Trooping Funnel by size and habitat: this one is smaller and woods, not grassland fairy rings.",
    "lookalikes": [
        {
            "name": "Clitocybe geotropa",
            "distinguish": "Much larger buff funnel that troops in grassland arcs; also edible."
        },
        {
            "name": "Clitocybe dealbata",
            "distinguish": "Smaller, deadly white funnel; never eat a small white funnel."
        }
    ],
    "fun_fact": "Gibba means 'humped' — young caps start convex with a central bump before they sink into a funnel."
},
{
    "id": "daedaleopsis-confragosa",
    "name": "Blushing Bracket",
    "scientific_name": "Daedaleopsis confragosa",
    "aliases": [
        "blushing bracket",
        "thin-walled maze polypore"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "shelf",
            "kidney"
        ],
        "colors": [
            "brown",
            "tan",
            "grey"
        ],
        "diameter_cm": [
            5,
            15
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "crowded",
        "colors": [
            "white",
            "tan"
        ]
    },
    "stem": {
        "colors": [],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "deadwood",
    "ecology": "saprotrophic",
    "season": [
        "year-round"
    ],
    "distribution": "Northern Hemisphere on hardwoods, especially willow and birch",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "A thin, zoned brown shelf whose pores stretch into a maze and blush pink-red when bruised. On willow and birch more than oak. Too tough to eat. Joseph Schröter moved it into Daedaleopsis in 1888.",
    "lookalikes": [
        {
            "name": "Daedalea quercina",
            "distinguish": "Thicker maze on oak; pores do not blush red."
        },
        {
            "name": "Trametes versicolor",
            "distinguish": "Turkey tail has round pores and a thin, colourful zoned cap, not a maze."
        }
    ],
    "fun_fact": "Confragosa means 'broken' — pinch the pore surface and it bruises red, which is the ID against oak mazegill.",
    "host_trees": [
        "willow",
        "birch"
    ]
},
{
    "id": "mycena-sanguinolenta",
    "name": "Bleeding Bonnet",
    "scientific_name": "Mycena sanguinolenta",
    "aliases": [
        "bleeding bonnet"
    ],
    "edibility": "inedible",
    "cap": {
        "shape": [
            "conical",
            "bell"
        ],
        "colors": [
            "red",
            "brown"
        ],
        "diameter_cm": [
            0.5,
            1.5
        ]
    },
    "gills": {
        "attachment": "attached",
        "spacing": "close",
        "colors": [
            "pink",
            "white"
        ]
    },
    "stem": {
        "colors": [
            "red",
            "brown"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "white",
    "habitat": "forest",
    "substrate": "litter",
    "ecology": "saprotrophic",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Widespread in Northern Hemisphere moss and needle litter",
    "regions": [
        "europe",
        "north-america",
        "asia"
    ],
    "description": "A tiny reddish bonnet that bleeds dark reddish-purple sap from a broken stem. Smaller than Bleeding Fairy Helmet and terrestrial in litter, not clustered on logs. Too small to eat; edibility is not established.",
    "lookalikes": [
        {
            "name": "Mycena haematopus",
            "distinguish": "Larger, clustered on rotting hardwood, not scattered in needle litter."
        },
        {
            "name": "Other Mycena species",
            "distinguish": "Most Mycena do not bleed; the latex is the split from look-alike bonnets."
        }
    ],
    "fun_fact": "Sanguinolenta means 'full of blood' — same party trick as haematopus, half the size, different stage."
},
{
    "id": "boletus-sensibilis",
    "name": "Sensitive Bolete",
    "scientific_name": "Boletus sensibilis",
    "aliases": [
        "sensitive bolete"
    ],
    "edibility": "poisonous",
    "cap": {
        "shape": [
            "convex"
        ],
        "colors": [
            "red",
            "yellow"
        ],
        "diameter_cm": [
            6,
            15
        ]
    },
    "gills": {
        "attachment": "pores",
        "spacing": "n/a",
        "colors": [
            "yellow"
        ]
    },
    "stem": {
        "colors": [
            "yellow",
            "red"
        ],
        "ring": False,
        "volva": False
    },
    "spore_print": "olive-brown",
    "habitat": "forest",
    "substrate": "ground",
    "ecology": "mycorrhizal",
    "season": [
        "summer",
        "autumn"
    ],
    "distribution": "Eastern North America under oak",
    "regions": [
        "north-america"
    ],
    "description": "A two-tone bolete whose yellow pores and flesh bruise blue in seconds. GI poisonous. The 'sensitive' is the bruise speed — that is how you split it from edible two-color boletes that bruise slowly or barely at all.",
    "lookalikes": [
        {
            "name": "Boletus bicolor",
            "distinguish": "Similar red-and-yellow bolete; bruises slowly or weakly, not instantly."
        },
        {
            "name": "Boletus subvelutipes",
            "distinguish": "Also blues fast and is poisonous; stem base is velvety, not the two-tone bicolor look."
        }
    ],
    "fun_fact": "Peck named it sensibilis in 1879 for that hair-trigger blue — poke it once and the ID is over.",
    "host_trees": [
        "oak"
    ]
}
]
