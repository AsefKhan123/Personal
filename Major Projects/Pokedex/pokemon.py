class Pokemon:

    def __init__(self, ID, name, types, description, stats, abilities, height, weight, evolutions = None):
        
        # List of pokemon
        pokedex = {}

        self.ID = ID
        self.name = name
        self.types = types
        self.description = description
        self.stats = stats
        self.abilities = abilities
        self.height = height
        self.weight = weight
        self.evolutions = evolutions or {}

        # Auto register
        pokedex[self.ID] = self

    def printSummary(self):
        print(f"#{self.ID} — {self.name}\n")

        # Type
        types = ""
        if len(self.types) == 1:
            print(f"Type: {"".join(self.types)}\n")
        
        else:
            for type in self.types:
                types += type
                if self.types.index(type) != len(self.types) - 1:
                    types += " / "
            print(f"Types: {types} \n")
            
        print(f"Height: {self.height}m | Weight: {self.weight}kg\n")
        print(f"Description: {self.description} \n")

        # Abilities
        abilities = ""
        for ability in self.abilities:
            abilities += ability
            if self.abilities.index(ability) != len(self.abilities) - 1:
                abilities += ", "
        print(f"Abilities: {abilities} \n")
        
        # Base stats
        print(f"Base Stats:")        
        for x in (self.stats):
            print(f"{x}: {self.stats[x]}")
        print()
        
        # Evolutions
        print("Evolutions: ")
        if not self.evolutions:
            print(f"{self.name} is the final form.")

        # Single evolution
        elif isinstance(self.evolutions, dict):
            print(f"Evolves into {self.evolutions['next']} by {self.evolutions['method']}")

        # Branched evolutions
        elif isinstance(self.evolutions, list):
            for evo in self.evolutions:
                print(f"Evolves into {evo['next']} by {evo['method']}")
        
        print()

# Pokemon
Bulbasaur = Pokemon(
    ID = 1,
    name = "Bulbasaur",
    types = ["Grass", "Poison"],
    description = "A strange seed was planted on its back at birth.",
    stats = {"HP": 45, "Attack": 49, "Defense": 49, "Special Attack": 65, "Special Defense": 65, "Speed": 45},
    abilities = ["Overgrow", "Chlorophyll"],
    height = 0.7,
    weight = 6.9,
    evolutions = {"next": "Ivysaur", "method": "Level 16"}
)

Ivysaur = Pokemon(
    ID = 2,
    name = "Ivysaur",
    types = ["Grass", "Poison"],
    description = "When the bulb on its back grows large, it appears to lose the ability to stand on its hind legs.",
    stats = {"HP": 60, "Attack": 62, "Defense": 63, "Special Attack": 80, "Special Defense": 80, "Speed": 60},
    abilities = ["Overgrow", "Chlorophyll"],
    height = 1.0,
    weight = 13.0,
    evolutions = {"next": "Venusaur", "method": "Level 32"}
)

Venusaur = Pokemon(
    ID = 3,
    name = "Venusaur",
    types = ["Grass", "Poison"],
    description = "The plant blooms when it is absorbing solar energy.",
    stats = {"HP": 80, "Attack": 82, "Defense": 83, "Special Attack": 100, "Special Defense": 100, "Speed": 80},
    abilities = ["Overgrow", "Chlorophyll"],
    height = 2.0,
    weight = 100.0
)

Charmander = Pokemon(
    ID = 4,
    name = "Charmander",
    types = ["Fire"],
    description = "Obviously prefers hot places. When it rains, steam is said to spout from the tip of its tail.",
    stats = {"HP": 39, "Attack": 52, "Defense": 43, "Special Attack": 60, "Special Defense": 50, "Speed": 65},
    abilities = ["Blaze", "Solar Power"],
    height = 0.6,
    weight = 8.5,
    evolutions = {"next": "Charmeleon", "method": "Level 16"}
)

Charmeleon = Pokemon(
    ID = 5,
    name = "Charmeleon",
    types = ["Fire"],
    description = "Tough fights could excite this Pokémon.",
    stats = {"HP": 58, "Attack": 64, "Defense": 58, "Special Attack": 80, "Special Defense": 65, "Speed": 80},
    abilities = ["Blaze", "Solar Power"],
    height = 1.1,
    weight = 19.0,
    evolutions = {"next": "Charizard", "method": "Level 36"}
)

Charizard = Pokemon(
    ID = 6,
    name = "Charizard",
    types = ["Fire", "Flying"],
    description = "Spits fire that is hot enough to melt boulders.",
    stats = {"HP": 78, "Attack": 84, "Defense": 78, "Special Attack": 109, "Special Defense": 85, "Speed": 100},
    abilities = ["Blaze", "Solar Power"],
    height = 1.7,
    weight = 90.5
)

Squirtle = Pokemon(
    ID = 7,
    name = "Squirtle",
    types = ["Water"],
    description = "After birth, its back swells and hardens into a shell.",
    stats = {"HP": 44, "Attack": 48, "Defense": 65, "Special Attack": 50, "Special Defense": 64, "Speed": 43},
    abilities = ["Torrent", "Rain Dish"],
    height = 0.5,
    weight = 9.0,
    evolutions = {"next": "Wartortle", "method": "Level 16"}
)

Wartortle = Pokemon(
    ID = 8,
    name = "Wartortle",
    types = ["Water"],
    description = "Often hides in water to stalk unwary prey.",
    stats = {"HP": 59, "Attack": 63, "Defense": 80, "Special Attack": 65, "Special Defense": 80, "Speed": 58},
    abilities = ["Torrent", "Rain Dish"],
    height = 1.0,
    weight = 22.5,
    evolutions = {"next": "Blastoise", "method": "Level 36"}
)

Blastoise = Pokemon(
    ID = 9,
    name = "Blastoise",
    types = ["Water"],
    description = "A brutal Pokémon with pressurized water jets on its shell.",
    stats = {"HP": 79, "Attack": 83, "Defense": 100, "Special Attack": 85, "Special Defense": 105, "Speed": 78},
    abilities = ["Torrent", "Rain Dish"],
    height = 1.6,
    weight = 85.5
)

Caterpie = Pokemon(
    ID = 10,
    name = "Caterpie",
    types = ["Bug"],
    description = "Its short feet are tipped with suction pads.",
    stats = {"HP": 45, "Attack": 30, "Defense": 35, "Special Attack": 20, "Special Defense": 20, "Speed": 45},
    abilities = ["Shield Dust", "Run Away"],
    height = 0.3,
    weight = 2.9,
    evolutions = {"next": "Metapod", "method": "Level 7"}
)

Metapod = Pokemon(
    ID = 11,
    name = "Metapod",
    types = ["Bug"],
    description = "This Pokémon is vulnerable to attack while its shell is soft.",
    stats = {"HP": 50, "Attack": 20, "Defense": 55, "Special Attack": 25, "Special Defense": 25, "Speed": 30},
    abilities = ["Shed Skin"],
    height = 0.7,
    weight = 9.9,
    evolutions = {"next": "Butterfree", "method": "Level 10"}
)

Butterfree = Pokemon(
    ID = 12,
    name = "Butterfree",
    types = ["Bug", "Flying"],
    description = "In battle, it flaps its wings at high speed.",
    stats = {"HP": 60, "Attack": 45, "Defense": 50, "Special Attack": 90, "Special Defense": 80, "Speed": 70},
    abilities = ["Compound Eyes", "Tinted Lens"],
    height = 1.1,
    weight = 32.0
)

Weedle = Pokemon(
    ID = 13,
    name = "Weedle",
    types = ["Bug", "Poison"],
    description = "Often found in forests, eating leaves.",
    stats = {"HP": 40, "Attack": 35, "Defense": 30, "Special Attack": 20, "Special Defense": 20, "Speed": 50},
    abilities = ["Shield Dust", "Run Away"],
    height = 0.3,
    weight = 3.2,
    evolutions = {"next": "Kakuna", "method": "Level 7"}
)

Kakuna = Pokemon(
    ID = 14,
    name = "Kakuna",
    types = ["Bug", "Poison"],
    description = "Almost incapable of moving.",
    stats = {"HP": 45, "Attack": 25, "Defense": 50, "Special Attack": 25, "Special Defense": 25, "Speed": 35},
    abilities = ["Shed Skin"],
    height = 0.6,
    weight = 10.0,
    evolutions = {"next": "Beedrill", "method": "Level 10"}
)

Beedrill = Pokemon(
    ID = 15,
    name = "Beedrill",
    types = ["Bug", "Poison"],
    description = "Flies at high speed and attacks using venomous stingers.",
    stats = {"HP": 65, "Attack": 90, "Defense": 40, "Special Attack": 45, "Special Defense": 80, "Speed": 75},
    abilities = ["Swarm", "Sniper"],
    height = 1.0,
    weight = 29.5
)

Pidgey = Pokemon(
    ID = 16,
    name = "Pidgey",
    types = ["Normal", "Flying"],
    description = "Very docile. If attacked, it will often kick up sand.",
    stats = {"HP": 40, "Attack": 45, "Defense": 40, "Special Attack": 35, "Special Defense": 35, "Speed": 56},
    abilities = ["Keen Eye", "Tangled Feet", "Big Pecks"],
    height = 0.3,
    weight = 1.8,
    evolutions = {"next": "Pidgeotto", "method": "Level 18"}
)

Pidgeotto = Pokemon(
    ID = 17,
    name = "Pidgeotto",
    types = ["Normal", "Flying"],
    description = "Very protective of its territory.",
    stats = {"HP": 63, "Attack": 60, "Defense": 55, "Special Attack": 50, "Special Defense": 50, "Speed": 71},
    abilities = ["Keen Eye", "Tangled Feet", "Big Pecks"],
    height = 1.1,
    weight = 30.0,
    evolutions = {"next": "Pidgeot", "method": "Level 36"}
)

Pidgeot = Pokemon(
    ID = 18,
    name = "Pidgeot",
    types = ["Normal", "Flying"],
    description = "When hunting, it skims the surface of water at high speed.",
    stats = {"HP": 83, "Attack": 80, "Defense": 75, "Special Attack": 70, "Special Defense": 70, "Speed": 101},
    abilities = ["Keen Eye", "Tangled Feet", "Big Pecks"],
    height = 1.5,
    weight = 39.5
)

Rattata = Pokemon(
    ID = 19,
    name = "Rattata",
    types = ["Normal"],
    description = "Bites anything when it attacks.",
    stats = {"HP": 30, "Attack": 56, "Defense": 35, "Special Attack": 25, "Special Defense": 35, "Speed": 72},
    abilities = ["Run Away", "Guts", "Hustle"],
    height = 0.3,
    weight = 3.5,
    evolutions = {"next": "Raticate", "method": "Level 20"}
)

Raticate = Pokemon(
    ID = 20,
    name = "Raticate",
    types = ["Normal"],
    description = "Its hind feet are webbed.",
    stats = {"HP": 55, "Attack": 81, "Defense": 60, "Special Attack": 50, "Special Defense": 70, "Speed": 97},
    abilities = ["Run Away", "Guts", "Hustle"],
    height = 0.7,
    weight = 18.5
)

Spearow = Pokemon(
    ID = 21,
    name = "Spearow",
    types = ["Normal", "Flying"],
    description = "Eats bugs in grassy areas. It has to flap its short wings at high speed to stay airborne.",
    stats = {"HP": 40, "Attack": 60, "Defense": 30, "Special Attack": 31, "Special Defense": 31, "Speed": 70},
    abilities = ["Keen Eye", "Sniper"],
    height = 0.3,
    weight = 2.0,
    evolutions = {"next": "Fearow", "method": "Level 20"}
)

Fearow = Pokemon(
    ID = 22,
    name = "Fearow",
    types = ["Normal", "Flying"],
    description = "With its huge and magnificent wings, it can keep aloft without ever having to land for rest.",
    stats = {"HP": 65, "Attack": 90, "Defense": 65, "Special Attack": 61, "Special Defense": 61, "Speed": 100},
    abilities = ["Keen Eye", "Sniper"],
    height = 1.2,
    weight = 38.0
)

Ekans = Pokemon(
    ID = 23,
    name = "Ekans",
    types = ["Poison"],
    description = "Moves silently and stealthily. Eats the eggs of birds, such as Pidgey and Spearow.",
    stats = {"HP": 35, "Attack": 60, "Defense": 44, "Special Attack": 40, "Special Defense": 54, "Speed": 55},
    abilities = ["Intimidate", "Shed Skin", "Unnerve"],
    height = 2.0,
    weight = 6.9,
    evolutions = {"next": "Arbok", "method": "Level 22"}
)

Arbok = Pokemon(
    ID = 24,
    name = "Arbok",
    types = ["Poison"],
    description = "It is rumored that the ferocious warning markings on its belly differ from area to area.",
    stats = {"HP": 60, "Attack": 95, "Defense": 69, "Special Attack": 65, "Special Defense": 79, "Speed": 80},
    abilities = ["Intimidate", "Shed Skin", "Unnerve"],
    height = 3.5,
    weight = 65.0
)

Pikachu = Pokemon(
    ID = 25,
    name = "Pikachu",
    types = ["Electric"],
    description = "When several of these Pokémon gather, their electricity could build and cause lightning storms.",
    stats = {"HP": 35, "Attack": 55, "Defense": 40, "Special Attack": 50, "Special Defense": 50, "Speed": 90},
    abilities = ["Static", "Lightning Rod"],
    height = 0.4,
    weight = 6.0,
    evolutions = {"next": "Raichu", "method": "Thunder Stone"},
)

Raichu = Pokemon(
    ID = 26,
    name = "Raichu",
    types = ["Electric"],
    description = "Its long tail serves as a ground to protect itself from its own high-voltage power.",
    stats = {"HP": 60, "Attack": 90, "Defense": 55, "Special Attack": 90, "Special Defense": 80, "Speed": 110},
    abilities = ["Static", "Lightning Rod"],
    height = 0.8,
    weight = 30.0
)

Sandshrew = Pokemon(
    ID = 27,
    name = "Sandshrew",
    types = ["Ground"],
    description = "Burrows deep underground in arid locations far from water.",
    stats = {"HP": 50, "Attack": 75, "Defense": 85, "Special Attack": 20, "Special Defense": 30, "Speed": 40},
    abilities = ["Sand Veil", "Sand Rush"],
    height = 0.6,
    weight = 12.0,
    evolutions = {"next": "Sandslash", "method": "Level 22"}
)

Sandslash = Pokemon(
    ID = 28,
    name = "Sandslash",
    types = ["Ground"],
    description = "Curls up into a spiny ball when threatened.",
    stats = {"HP": 75, "Attack": 100, "Defense": 110, "Special Attack": 45, "Special Defense": 55, "Speed": 65},
    abilities = ["Sand Veil", "Sand Rush"],
    height = 1.0,
    weight = 29.5
)

Nidoran_Female = Pokemon(
    ID = 29,
    name = "Nidoran♀",
    types = ["Poison"],
    description = "Although small, its venomous barbs render this Pokémon dangerous.",
    stats = {"HP": 55, "Attack": 47, "Defense": 52, "Special Attack": 40, "Special Defense": 40, "Speed": 41},
    abilities = ["Poison Point", "Rivalry", "Hustle"],
    height = 0.4,
    weight = 7.0,
    evolutions = {"next": "Nidorina", "method": "Level 16"}
)

Nidorina = Pokemon(
    ID = 30,
    name = "Nidorina",
    types = ["Poison"],
    description = "The horn on its head has atrophied. It prefers physical attacks such as clawing and biting.",
    stats = {"HP": 70, "Attack": 62, "Defense": 67, "Special Attack": 55, "Special Defense": 55, "Speed": 56},
    abilities = ["Poison Point", "Rivalry", "Hustle"],
    height = 0.8,
    weight = 20.0,
    evolutions = {"next": "Nidoqueen", "method": "Moon Stone"}
)

Nidoran_Male = Pokemon(
    ID = 31,
    name = "Nidoran♂",
    types = ["Poison"],
    description = "Stiffens its ears to sense danger. The larger its horn, the more powerful its secreted venom.",
    stats = {"HP": 46, "Attack": 57, "Defense": 40, "Special Attack": 40, "Special Defense": 40, "Speed": 50},
    abilities = ["Poison Point", "Rivalry", "Hustle"],
    height = 0.5,
    weight = 9.0,
    evolutions = {"next": "Nidorino", "method": "Level 16"}
)

Nidorino = Pokemon(
    ID = 32,
    name = "Nidorino",
    types = ["Poison"],
    description = "An aggressive Pokémon that attacks anything without thinking.",
    stats = {"HP": 61, "Attack": 72, "Defense": 57, "Special Attack": 55, "Special Defense": 55, "Speed": 65},
    abilities = ["Poison Point", "Rivalry", "Hustle"],
    height = 0.9,
    weight = 19.5,
    evolutions = {"next": "Nidoking", "method": "Moon Stone"}
)

Nidoking = Pokemon(
    ID = 33,
    name = "Nidoking",
    types = ["Poison", "Ground"],
    description = "Its powerful tail is heavily muscled for balance and offense.",
    stats = {"HP": 81, "Attack": 92, "Defense": 77, "Special Attack": 75, "Special Defense": 85, "Speed": 85},
    abilities = ["Poison Point", "Rivalry", "Sheer Force"],
    height = 1.4,
    weight = 62.0
)

Clefairy = Pokemon(
    ID = 34,
    name = "Clefairy",
    types = ["Fairy"],
    description = "Its adorable appearance has made it popular as a mascot.",
    stats = {"HP": 70, "Attack": 45, "Defense": 48, "Special Attack": 60, "Special Defense": 65, "Speed": 35},
    abilities = ["Cute Charm", "Magic Guard", "Friend Guard"],
    height = 0.6,
    weight = 7.5,
    evolutions = {"next": "Clefable", "method": "Moon Stone"}
)

Clefable = Pokemon(
    ID = 35,
    name = "Clefable",
    types = ["Fairy"],
    description = "A fairy Pokémon known for its magical abilities.",
    stats = {"HP": 95, "Attack": 70, "Defense": 73, "Special Attack": 95, "Special Defense": 90, "Speed": 60},
    abilities = ["Cute Charm", "Magic Guard", "Unaware"],
    height = 1.3,
    weight = 40.0
)

Vulpix = Pokemon(
    ID = 36,
    name = "Vulpix",
    types = ["Fire"],
    description = "At the tip of its six tails it stores heat energy.",
    stats = {"HP": 38, "Attack": 41, "Defense": 40, "Special Attack": 50, "Special Defense": 65, "Speed": 65},
    abilities = ["Flash Fire", "Drought"],
    height = 0.6,
    weight = 9.9,
    evolutions = {"next": "Ninetales", "method": "Fire Stone"}
)

Ninetales = Pokemon(
    ID = 37,
    name = "Ninetales",
    types = ["Fire"],
    description = "Very intelligent and very long-lived. Each of its tails has mystical powers.",
    stats = {"HP": 73, "Attack": 76, "Defense": 75, "Special Attack": 81, "Special Defense": 100, "Speed": 100},
    abilities = ["Flash Fire", "Drought"],
    height = 1.1,
    weight = 19.9
)

Jigglypuff = Pokemon(
    ID = 38,
    name = "Jigglypuff",
    types = ["Normal", "Fairy"],
    description = "Uses its alluring eyes to put foes to sleep before attacking.",
    stats = {"HP": 115, "Attack": 45, "Defense": 20, "Special Attack": 45, "Special Defense": 25, "Speed": 20},
    abilities = ["Cute Charm", "Competitive", "Friend Guard"],
    height = 0.5,
    weight = 5.5,
    evolutions = {"next": "Wigglytuff", "method": "Moon Stone"}
)

Wigglytuff = Pokemon(
    ID = 39,
    name = "Wigglytuff",
    types = ["Normal", "Fairy"],
    description = "Its body is very soft. If it inflates itself, it can float in the air.",
    stats = {"HP": 140, "Attack": 70, "Defense": 45, "Special Attack": 85, "Special Defense": 50, "Speed": 45},
    abilities = ["Cute Charm", "Competitive", "Frisk"],
    height = 1.0,
    weight = 12.0
)

Zubat = Pokemon(
    ID = 40,
    name = "Zubat",
    types = ["Poison", "Flying"],
    description = "Forms colonies in dark places. Uses ultrasonic waves to identify and approach targets.",
    stats = {"HP": 40, "Attack": 45, "Defense": 35, "Special Attack": 30, "Special Defense": 40, "Speed": 55},
    abilities = ["Inner Focus", "Infiltrator"],
    height = 0.8,
    weight = 7.5,
    evolutions = {"next": "Golbat", "method": "Level 22"}
)

Golbat = Pokemon(
    ID = 41,
    name = "Golbat",
    types = ["Poison", "Flying"],
    description = "Once it strikes, it will not stop draining energy from the victim.",
    stats = {"HP": 75, "Attack": 80, "Defense": 70, "Special Attack": 65, "Special Defense": 75, "Speed": 90},
    abilities = ["Inner Focus", "Infiltrator"],
    height = 1.6,
    weight = 55.0
)

Oddish = Pokemon(
    ID = 42,
    name = "Oddish",
    types = ["Grass", "Poison"],
    description = "During the day, it keeps its face buried in the ground.",
    stats = {"HP": 45, "Attack": 50, "Defense": 55, "Special Attack": 75, "Special Defense": 65, "Speed": 30},
    abilities = ["Chlorophyll", "Run Away"],
    height = 0.5,
    weight = 5.4,
    evolutions = {"next": "Gloom", "method": "Level 21"}
)

Gloom = Pokemon(
    ID = 43,
    name = "Gloom",
    types = ["Grass", "Poison"],
    description = "The fluid that oozes from its mouth is not drool.",
    stats = {"HP": 60, "Attack": 65, "Defense": 70, "Special Attack": 85, "Special Defense": 75, "Speed": 40},
    abilities = ["Chlorophyll", "Stench"],
    height = 0.8,
    weight = 8.6,
    evolutions = [
        {"next": "Vileplume", "method": "Leaf Stone"},
        {"next": "Bellossom", "method": "Sun Stone"}
    ]
)

Vileplume = Pokemon(
    ID = 44,
    name = "Vileplume",
    types = ["Grass", "Poison"],
    description = "The larger its petals, the more toxic pollen it contains.",
    stats = {"HP": 75, "Attack": 80, "Defense": 85, "Special Attack": 110, "Special Defense": 90, "Speed": 50},
    abilities = ["Chlorophyll", "Effect Spore"],
    height = 1.2,
    weight = 18.6
)

Paras = Pokemon(
    ID = 45,
    name = "Paras",
    types = ["Bug", "Grass"],
    description = "Burrows to suck tree roots. The mushrooms on its back grow by drawing nutrients.",
    stats = {"HP": 35, "Attack": 70, "Defense": 55, "Special Attack": 45, "Special Defense": 55, "Speed": 25},
    abilities = ["Effect Spore", "Dry Skin", "Damp"],
    height = 0.3,
    weight = 5.4,
    evolutions = {"next": "Parasect", "method": "Level 24"}
)

Parasect = Pokemon(
    ID = 46,
    name = "Parasect",
    types = ["Bug", "Grass"],
    description = "A host-parasite pair in which the parasite mushroom has taken over the host bug.",
    stats = {"HP": 60, "Attack": 95, "Defense": 80, "Special Attack": 60, "Special Defense": 80, "Speed": 30},
    abilities = ["Effect Spore", "Dry Skin", "Damp"],
    height = 1.0,
    weight = 29.5
)

Venonat = Pokemon(
    ID = 47,
    name = "Venonat",
    types = ["Bug", "Poison"],
    description = "Its eyes act as radar, enabling it to be active in darkness.",
    stats = {"HP": 60, "Attack": 55, "Defense": 50, "Special Attack": 40, "Special Defense": 55, "Speed": 45},
    abilities = ["Compound Eyes", "Tinted Lens", "Run Away"],
    height = 1.0,
    weight = 30.0,
    evolutions = {"next": "Venomoth", "method": "Level 31"}
)

Venomoth = Pokemon(
    ID = 48,
    name = "Venomoth",
    types = ["Bug", "Poison"],
    description = "The dust-like scales covering its wings are color-coded to indicate poison types.",
    stats = {"HP": 70, "Attack": 65, "Defense": 60, "Special Attack": 90, "Special Defense": 75, "Speed": 90},
    abilities = ["Shield Dust", "Tinted Lens", "Wonder Skin"],
    height = 1.5,
    weight = 12.5
)

Diglett = Pokemon(
    ID = 49,
    name = "Diglett",
    types = ["Ground"],
    description = "Lives about one yard underground where it feeds on plant roots.",
    stats = {"HP": 10, "Attack": 55, "Defense": 25, "Special Attack": 35, "Special Defense": 45, "Speed": 95},
    abilities = ["Sand Veil", "Arena Trap", "Sand Force"],
    height = 0.2,
    weight = 0.8,
    evolutions = {"next": "Dugtrio", "method": "Level 26"}
)

Dugtrio = Pokemon(
    ID = 50,
    name = "Dugtrio",
    types = ["Ground"],
    description = "A team of Diglett triplets. It triggers huge earthquakes.",
    stats = {"HP": 35, "Attack": 100, "Defense": 50, "Special Attack": 50, "Special Defense": 70, "Speed": 120},
    abilities = ["Sand Veil", "Arena Trap", "Sand Force"],
    height = 0.7,
    weight = 33.3
)

Meowth = Pokemon(
    ID = 51,
    name = "Meowth",
    types = ["Normal"],
    description = "Adores circular objects. Wanders the streets on a nightly basis to look for dropped loose change.",
    stats = {"HP": 40, "Attack": 45, "Defense": 35, "Special Attack": 40, "Special Defense": 40, "Speed": 90},
    abilities = ["Pickup", "Technician", "Unnerve"],
    height = 0.4,
    weight = 4.2,
    evolutions = {"next": "Persian", "method": "Level 28"}
)

Persian = Pokemon(
    ID = 52,
    name = "Persian",
    types = ["Normal"],
    description = "The gem in its forehead glows on its own!",
    stats = {"HP": 65, "Attack": 70, "Defense": 60, "Special Attack": 65, "Special Defense": 65, "Speed": 115},
    abilities = ["Limber", "Technician", "Unnerve"],
    height = 1.0,
    weight = 32.0
)

Psyduck = Pokemon(
    ID = 53,
    name = "Psyduck",
    types = ["Water"],
    description = "While lulling its enemies with its vacant look, this wily Pokémon will use psychokinetic powers.",
    stats = {"HP": 50, "Attack": 52, "Defense": 48, "Special Attack": 65, "Special Defense": 50, "Speed": 55},
    abilities = ["Damp", "Cloud Nine", "Swift Swim"],
    height = 0.8,
    weight = 19.6,
    evolutions = {"next": "Golduck", "method": "Level 33"}
)

Golduck = Pokemon(
    ID = 54,
    name = "Golduck",
    types = ["Water"],
    description = "Often seen swimming elegantly by lake shores.",
    stats = {"HP": 80, "Attack": 82, "Defense": 78, "Special Attack": 95, "Special Defense": 80, "Speed": 85},
    abilities = ["Damp", "Cloud Nine", "Swift Swim"],
    height = 1.7,
    weight = 76.6
)

Mankey = Pokemon(
    ID = 55,
    name = "Mankey",
    types = ["Fighting"],
    description = "Extremely quick to anger. It could be docile one moment then thrashing away the next instant.",
    stats = {"HP": 40, "Attack": 80, "Defense": 35, "Special Attack": 35, "Special Defense": 45, "Speed": 70},
    abilities = ["Vital Spirit", "Anger Point", "Defiant"],
    height = 0.5,
    weight = 28.0,
    evolutions = {"next": "Primeape", "method": "Level 28"}
)

Primeape = Pokemon(
    ID = 56,
    name = "Primeape",
    types = ["Fighting"],
    description = "Always furious and tenacious to boot.",
    stats = {"HP": 65, "Attack": 105, "Defense": 60, "Special Attack": 60, "Special Defense": 70, "Speed": 95},
    abilities = ["Vital Spirit", "Anger Point", "Defiant"],
    height = 1.0,
    weight = 32.0
)

Growlithe = Pokemon(
    ID = 57,
    name = "Growlithe",
    types = ["Fire"],
    description = "Very friendly and faithful to people. It will try to repel enemies by barking and biting.",
    stats = {"HP": 55, "Attack": 70, "Defense": 45, "Special Attack": 70, "Special Defense": 50, "Speed": 60},
    abilities = ["Intimidate", "Flash Fire", "Justified"],
    height = 0.7,
    weight = 19.0,
    evolutions = {"next": "Arcanine", "method": "Fire Stone"}
)

Arcanine = Pokemon(
    ID = 58,
    name = "Arcanine",
    types = ["Fire"],
    description = "A legendary Pokémon in China. Many people are charmed by its grace and beauty.",
    stats = {"HP": 90, "Attack": 110, "Defense": 80, "Special Attack": 100, "Special Defense": 80, "Speed": 95},
    abilities = ["Intimidate", "Flash Fire", "Justified"],
    height = 1.9,
    weight = 155.0
)

Poliwag = Pokemon(
    ID = 59,
    name = "Poliwag",
    types = ["Water"],
    description = "Its newly grown legs prevent it from running. It appears to prefer swimming over trying to stand.",
    stats = {"HP": 40, "Attack": 50, "Defense": 40, "Special Attack": 40, "Special Defense": 40, "Speed": 90},
    abilities = ["Water Absorb", "Damp", "Swift Swim"],
    height = 0.6,
    weight = 12.4,
    evolutions = {"next": "Poliwhirl", "method": "Level 25"}
)

Poliwhirl = Pokemon(
    ID = 60,
    name = "Poliwhirl",
    types = ["Water"],
    description = "Capable of living in or out of water.",
    stats = {"HP": 65, "Attack": 65, "Defense": 65, "Special Attack": 50, "Special Defense": 50, "Speed": 90},
    abilities = ["Water Absorb", "Damp", "Swift Swim"],
    height = 1.0,
    weight = 20.0,
    evolutions = [
        {"next": "Poliwrath", "method": "Water Stone"},
        {"next": "Politoed", "method": "King's Rock (Trade)"}
    ]
)

Poliwrath = Pokemon(
    ID = 61,
    name = "Poliwrath",
    types = ["Water", "Fighting"],
    description = "An adept swimmer at both the front crawl and breast stroke.",
    stats = {"HP": 90, "Attack": 95, "Defense": 95, "Special Attack": 70, "Special Defense": 90, "Speed": 70},
    abilities = ["Water Absorb", "Damp", "Swift Swim"],
    height = 1.3,
    weight = 54.0
)

Abra = Pokemon(
    ID = 62,
    name = "Abra",
    types = ["Psychic"],
    description = "Sleeps 18 hours a day. If it senses danger, it teleports itself to safety.",
    stats = {"HP": 25, "Attack": 20, "Defense": 15, "Special Attack": 105, "Special Defense": 55, "Speed": 90},
    abilities = ["Synchronize", "Inner Focus", "Magic Guard"],
    height = 0.9,
    weight = 19.5,
    evolutions = {"next": "Kadabra", "method": "Level 16"}
)

Kadabra = Pokemon(
    ID = 63,
    name = "Kadabra",
    types = ["Psychic"],
    description = "It emits special alpha waves from its body that induce headaches just by being close.",
    stats = {"HP": 40, "Attack": 35, "Defense": 30, "Special Attack": 120, "Special Defense": 70, "Speed": 105},
    abilities = ["Synchronize", "Inner Focus", "Magic Guard"],
    height = 1.3,
    weight = 56.5,
    evolutions = {"next": "Alakazam", "method": "Trade"}
)

Alakazam = Pokemon(
    ID = 64,
    name = "Alakazam",
    types = ["Psychic"],
    description = "Its brain can outperform a supercomputer.",
    stats = {"HP": 55, "Attack": 50, "Defense": 45, "Special Attack": 135, "Special Defense": 95, "Speed": 120},
    abilities = ["Synchronize", "Inner Focus", "Magic Guard"],
    height = 1.5,
    weight = 48.0
)

Machop = Pokemon(
    ID = 65,
    name = "Machop",
    types = ["Fighting"],
    description = "Loves to build its muscles. It trains in all styles of martial arts.",
    stats = {"HP": 70, "Attack": 80, "Defense": 50, "Special Attack": 35, "Special Defense": 35, "Speed": 35},
    abilities = ["Guts", "No Guard", "Steadfast"],
    height = 0.8,
    weight = 19.5,
    evolutions = {"next": "Machoke", "method": "Level 28"}
)

Machoke = Pokemon(
    ID = 66,
    name = "Machoke",
    types = ["Fighting"],
    description = "Its muscular body is so powerful, it must wear a power-save belt.",
    stats = {"HP": 80, "Attack": 100, "Defense": 70, "Special Attack": 50, "Special Defense": 60, "Speed": 45},
    abilities = ["Guts", "No Guard", "Steadfast"],
    height = 1.5,
    weight = 70.5,
    evolutions = {"next": "Machamp", "method": "Trade"}
)

Machamp = Pokemon(
    ID = 67,
    name = "Machamp",
    types = ["Fighting"],
    description = "Using its heavy muscles, it throws powerful punches that can send the victim clear over the horizon.",
    stats = {"HP": 90, "Attack": 130, "Defense": 80, "Special Attack": 65, "Special Defense": 85, "Speed": 55},
    abilities = ["Guts", "No Guard", "Steadfast"],
    height = 1.6,
    weight = 130.0
)

Victreebel = Pokemon(
    ID = 70,
    name = "Victreebel",
    types = ["Grass", "Poison"],
    description = "Lures prey with the sweet aroma of honey.",
    stats = {"HP": 80, "Attack": 105, "Defense": 65, "Special Attack": 100, "Special Defense": 70, "Speed": 70},
    abilities = ["Chlorophyll", "Gluttony"],
    height = 1.7,
    weight = 15.5
)

Tentacool = Pokemon(
    ID = 71,
    name = "Tentacool",
    types = ["Water", "Poison"],
    description = "Drifts in shallow seas. Anglers who hook them by accident are often punished by its stinging acid.",
    stats = {"HP": 40, "Attack": 40, "Defense": 35, "Special Attack": 50, "Special Defense": 100, "Speed": 70},
    abilities = ["Clear Body", "Liquid Ooze", "Rain Dish"],
    height = 0.9,
    weight = 45.5,
    evolutions = {"next": "Tentacruel", "method": "Level 30"}
)

Tentacruel = Pokemon(
    ID = 72,
    name = "Tentacruel",
    types = ["Water", "Poison"],
    description = "It has 80 tentacles that move freely.",
    stats = {"HP": 80, "Attack": 70, "Defense": 65, "Special Attack": 80, "Special Defense": 120, "Speed": 100},
    abilities = ["Clear Body", "Liquid Ooze", "Rain Dish"],
    height = 1.6,
    weight = 55.0
)

Geodude = Pokemon(
    ID = 73,
    name = "Geodude",
    types = ["Rock", "Ground"],
    description = "Found in fields and mountains. Mistaking them for boulders, people often step or trip on them.",
    stats = {"HP": 40, "Attack": 80, "Defense": 100, "Special Attack": 30, "Special Defense": 30, "Speed": 20},
    abilities = ["Rock Head", "Sturdy", "Sand Veil"],
    height = 0.4,
    weight = 20.0,
    evolutions = {"next": "Graveler", "method": "Level 25"}
)

Graveler = Pokemon(
    ID = 74,
    name = "Graveler",
    types = ["Rock", "Ground"],
    description = "Rolls down slopes to move. It rolls over any obstacle without slowing or changing its direction.",
    stats = {"HP": 55, "Attack": 95, "Defense": 115, "Special Attack": 45, "Special Defense": 45, "Speed": 35},
    abilities = ["Rock Head", "Sturdy", "Sand Veil"],
    height = 1.0,
    weight = 105.0,
    evolutions = {"next": "Golem", "method": "Trade"}
)

Golem = Pokemon(
    ID = 75,
    name = "Golem",
    types = ["Rock", "Ground"],
    description = "Once it sheds its skin, its body turns tender and whitish.",
    stats = {"HP": 80, "Attack": 120, "Defense": 130, "Special Attack": 55, "Special Defense": 65, "Speed": 45},
    abilities = ["Rock Head", "Sturdy", "Sand Veil"],
    height = 1.4,
    weight = 300.0
)

Ponyta = Pokemon(
    ID = 76,
    name = "Ponyta",
    types = ["Fire"],
    description = "Its hooves are 10 times harder than diamonds.",
    stats = {"HP": 50, "Attack": 85, "Defense": 55, "Special Attack": 65, "Special Defense": 65, "Speed": 90},
    abilities = ["Run Away", "Flash Fire", "Flame Body"],
    height = 1.0,
    weight = 30.0,
    evolutions = {"next": "Rapidash", "method": "Level 40"}
)

Rapidash = Pokemon(
    ID = 77,
    name = "Rapidash",
    types = ["Fire"],
    description = "Very competitive, this Pokémon will chase anything that moves fast in the hopes of racing it.",
    stats = {"HP": 65, "Attack": 100, "Defense": 70, "Special Attack": 80, "Special Defense": 80, "Speed": 105},
    abilities = ["Run Away", "Flash Fire", "Flame Body"],
    height = 1.7,
    weight = 95.0
)

Slowpoke = Pokemon(
    ID = 78,
    name = "Slowpoke",
    types = ["Water", "Psychic"],
    description = "Incredibly slow and dopey. It takes five seconds for it to feel pain.",
    stats = {"HP": 90, "Attack": 65, "Defense": 65, "Special Attack": 40, "Special Defense": 40, "Speed": 15},
    abilities = ["Oblivious", "Own Tempo", "Regenerator"],
    height = 1.2,
    weight = 36.0,
    evolutions = {"next": "Slowbro", "method": "Level 37"}
)

Slowbro = Pokemon(
    ID = 79,
    name = "Slowbro",
    types = ["Water", "Psychic"],
    description = "The Shellder that is latched onto Slowpoke's tail is said to feed on the host's leftover scraps.",
    stats = {"HP": 95, "Attack": 75, "Defense": 110, "Special Attack": 100, "Special Defense": 80, "Speed": 30},
    abilities = ["Oblivious", "Own Tempo", "Regenerator"],
    height = 1.6,
    weight = 78.5
)

Magnemite = Pokemon(
    ID = 80,
    name = "Magnemite",
    types = ["Electric", "Steel"],
    description = "Uses antigravity to stay suspended. Appears without warning and uses Thunder Wave.",
    stats = {"HP": 25, "Attack": 35, "Defense": 70, "Special Attack": 95, "Special Defense": 55, "Speed": 45},
    abilities = ["Magnet Pull", "Sturdy", "Analytic"],
    height = 0.3,
    weight = 6.0,
    evolutions = {"next": "Magneton", "method": "Level 30"}
)

Magneton = Pokemon(
    ID = 81,
    name = "Magneton",
    types = ["Electric", "Steel"],
    description = "Three Magnemite are linked by a strong magnetic force.",
    stats = {"HP": 50, "Attack": 60, "Defense": 95, "Special Attack": 120, "Special Defense": 70, "Speed": 70},
    abilities = ["Magnet Pull", "Sturdy", "Analytic"],
    height = 1.0,
    weight = 60.0
)

Farfetchd = Pokemon(
    ID = 82,
    name = "Farfetch’d",
    types = ["Normal", "Flying"],
    description = "The sprig of green onions it holds is its weapon.",
    stats = {"HP": 52, "Attack": 90, "Defense": 55, "Special Attack": 58, "Special Defense": 62, "Speed": 60},
    abilities = ["Keen Eye", "Inner Focus", "Defiant"],
    height = 0.8,
    weight = 15.0
)

Doduo = Pokemon(
    ID = 83,
    name = "Doduo",
    types = ["Normal", "Flying"],
    description = "A bird that makes up for its poor flying with its fast foot speed.",
    stats = {"HP": 35, "Attack": 85, "Defense": 45, "Special Attack": 35, "Special Defense": 35, "Speed": 75},
    abilities = ["Run Away", "Early Bird", "Tangled Feet"],
    height = 1.4,
    weight = 39.2,
    evolutions = {"next": "Dodrio", "method": "Level 31"}
)

Dodrio = Pokemon(
    ID = 84,
    name = "Dodrio",
    types = ["Normal", "Flying"],
    description = "One of Doduo’s heads splits to form a unique species.",
    stats = {"HP": 60, "Attack": 110, "Defense": 70, "Special Attack": 60, "Special Defense": 60, "Speed": 110},
    abilities = ["Run Away", "Early Bird", "Tangled Feet"],
    height = 1.8,
    weight = 85.2
)

Seel = Pokemon(
    ID = 85,
    name = "Seel",
    types = ["Water"],
    description = "The protruding horn on its head is very hard.",
    stats = {"HP": 65, "Attack": 45, "Defense": 55, "Special Attack": 45, "Special Defense": 70, "Speed": 45},
    abilities = ["Thick Fat", "Hydration", "Ice Body"],
    height = 1.1,
    weight = 90.0,
    evolutions = {"next": "Dewgong", "method": "Level 34"}
)

Dewgong = Pokemon(
    ID = 86,
    name = "Dewgong",
    types = ["Water", "Ice"],
    description = "Stores thermal energy in its body.",
    stats = {"HP": 90, "Attack": 70, "Defense": 80, "Special Attack": 70, "Special Defense": 95, "Speed": 70},
    abilities = ["Thick Fat", "Hydration", "Ice Body"],
    height = 1.7,
    weight = 120.0
)

Grimer = Pokemon(
    ID = 87,
    name = "Grimer",
    types = ["Poison"],
    description = "Appears in filthy areas. Thrives by sucking up polluted sludge.",
    stats = {"HP": 80, "Attack": 80, "Defense": 50, "Special Attack": 40, "Special Defense": 50, "Speed": 25},
    abilities = ["Stench", "Sticky Hold", "Poison Touch"],
    height = 0.9,
    weight = 30.0,
    evolutions = {"next": "Muk", "method": "Level 38"}
)

Muk = Pokemon(
    ID = 88,
    name = "Muk",
    types = ["Poison"],
    description = "Thickly covered with a filthy, vile sludge.",
    stats = {"HP": 105, "Attack": 105, "Defense": 75, "Special Attack": 65, "Special Defense": 100, "Speed": 50},
    abilities = ["Stench", "Sticky Hold", "Poison Touch"],
    height = 1.2,
    weight = 30.0
)

Shellder = Pokemon(
    ID = 89,
    name = "Shellder",
    types = ["Water"],
    description = "Its hard shell repels any kind of attack.",
    stats = {"HP": 30, "Attack": 65, "Defense": 100, "Special Attack": 45, "Special Defense": 25, "Speed": 40},
    abilities = ["Shell Armor", "Skill Link", "Overcoat"],
    height = 0.3,
    weight = 4.0,
    evolutions = {"next": "Cloyster", "method": "Water Stone"}
)

Cloyster = Pokemon(
    ID = 90,
    name = "Cloyster",
    types = ["Water", "Ice"],
    description = "Once it slams its shell shut, it is impossible to open.",
    stats = {"HP": 50, "Attack": 95, "Defense": 180, "Special Attack": 85, "Special Defense": 45, "Speed": 70},
    abilities = ["Shell Armor", "Skill Link", "Overcoat"],
    height = 1.5,
    weight = 132.5
)

Gastly = Pokemon(
    ID = 91,
    name = "Gastly",
    types = ["Ghost", "Poison"],
    description = "Almost invisible, it envelops its foe in a sinister gas.",
    stats = {"HP": 30, "Attack": 35, "Defense": 30, "Special Attack": 100, "Special Defense": 35, "Speed": 80},
    abilities = ["Levitate"],
    height = 1.3,
    weight = 0.1,
    evolutions = {"next": "Haunter", "method": "Level 25"}
)

Haunter = Pokemon(
    ID = 92,
    name = "Haunter",
    types = ["Ghost", "Poison"],
    description = "Its tongue is long and licks anything to absorb life energy.",
    stats = {"HP": 45, "Attack": 50, "Defense": 45, "Special Attack": 115, "Special Defense": 55, "Speed": 95},
    abilities = ["Levitate"],
    height = 1.6,
    weight = 0.1,
    evolutions = {"next": "Gengar", "method": "Trade"}
)

Gengar = Pokemon(
    ID = 93,
    name = "Gengar",
    types = ["Ghost", "Poison"],
    description = "It hides in shadows and surprises its prey, laughing ominously.",
    stats = {"HP": 60, "Attack": 65, "Defense": 60, "Special Attack": 130, "Special Defense": 75, "Speed": 110},
    abilities = ["Cursed Body"],
    height = 1.5,
    weight = 40.5
)

Onix = Pokemon(
    ID = 94,
    name = "Onix",
    types = ["Rock", "Ground"],
    description = "Burrows through the ground at high speed.",
    stats = {"HP": 35, "Attack": 45, "Defense": 160, "Special Attack": 30, "Special Defense": 45, "Speed": 70},
    abilities = ["Rock Head", "Sturdy", "Weak Armor"],
    height = 8.8,
    weight = 210.0,
    evolutions = {"next": "Steelix", "method": "Trade (Metal Coat)"}
)

Drowzee = Pokemon(
    ID = 95,
    name = "Drowzee",
    types = ["Psychic"],
    description = "Puts enemies to sleep and eats their dreams.",
    stats = {"HP": 60, "Attack": 48, "Defense": 45, "Special Attack": 43, "Special Defense": 90, "Speed": 42},
    abilities = ["Insomnia", "Forewarn", "Inner Focus"],
    height = 1.0,
    weight = 32.4,
    evolutions = {"next": "Hypno", "method": "Level 26"}
)

Hypno = Pokemon(
    ID = 96,
    name = "Hypno",
    types = ["Psychic"],
    description = "Uses its pendulum to lull foes to sleep, then feeds on their energy.",
    stats = {"HP": 85, "Attack": 73, "Defense": 70, "Special Attack": 73, "Special Defense": 115, "Speed": 67},
    abilities = ["Insomnia", "Forewarn", "Inner Focus"],
    height = 1.6,
    weight = 75.6
)

Krabby = Pokemon(
    ID = 97,
    name = "Krabby",
    types = ["Water"],
    description = "Its pincers are powerful weapons. It loves to snap them at anything that moves.",
    stats = {"HP": 30, "Attack": 105, "Defense": 90, "Special Attack": 25, "Special Defense": 25, "Speed": 50},
    abilities = ["Hyper Cutter", "Shell Armor", "Sheer Force"],
    height = 0.4,
    weight = 6.5,
    evolutions = {"next": "Kingler", "method": "Level 28"}
)

Kingler = Pokemon(
    ID = 98,
    name = "Kingler",
    types = ["Water"],
    description = "It can easily crush anything with its massive pincers.",
    stats = {"HP": 55, "Attack": 130, "Defense": 115, "Special Attack": 50, "Special Defense": 50, "Speed": 75},
    abilities = ["Hyper Cutter", "Shell Armor", "Sheer Force"],
    height = 1.3,
    weight = 60.0
)

Voltorb = Pokemon(
    ID = 99,
    name = "Voltorb",
    types = ["Electric"],
    description = "It looks like a Poké Ball. It explodes when disturbed.",
    stats = {"HP": 40, "Attack": 30, "Defense": 50, "Special Attack": 55, "Special Defense": 55, "Speed": 100},
    abilities = ["Soundproof", "Static", "Aftermath"],
    height = 0.5,
    weight = 10.4,
    evolutions = {"next": "Electrode", "method": "Level 30"}
)

Electrode = Pokemon(
    ID = 100,
    name = "Electrode",
    types = ["Electric"],
    description = "It stores electric energy, releasing it all at once to create a huge explosion.",
    stats = {"HP": 60, "Attack": 50, "Defense": 70, "Special Attack": 80, "Special Defense": 80, "Speed": 150},
    abilities = ["Soundproof", "Static", "Aftermath"],
    height = 1.2,
    weight = 66.6
)

Exeggcute = Pokemon(
    ID = 101,
    name = "Exeggcute",
    types = ["Grass", "Psychic"],
    description = "Looks like a bunch of eggs. Each head has its own mind.",
    stats = {"HP": 60, "Attack": 40, "Defense": 80, "Special Attack": 60, "Special Defense": 45, "Speed": 40},
    abilities = ["Chlorophyll", "Harvest"],
    height = 0.4,
    weight = 2.5,
    evolutions = {"next": "Exeggutor", "method": "Use Leaf Stone"}
)

Exeggutor = Pokemon(
    ID = 102,
    name = "Exeggutor",
    types = ["Grass", "Psychic"],
    description = "It uses its three heads to think in different ways, but often suffers from headaches.",
    stats = {"HP": 95, "Attack": 95, "Defense": 85, "Special Attack": 125, "Special Defense": 75, "Speed": 55},
    abilities = ["Chlorophyll", "Harvest"],
    height = 2.0,
    weight = 120.0
)

Cubone = Pokemon(
    ID = 103,
    name = "Cubone",
    types = ["Ground"],
    description = "Wears its dead mother’s skull. Cries loudly at night.",
    stats = {"HP": 50, "Attack": 50, "Defense": 95, "Special Attack": 40, "Special Defense": 50, "Speed": 35},
    abilities = ["Rock Head", "Lightning Rod", "Battle Armor"],
    height = 0.4,
    weight = 6.5,
    evolutions = {"next": "Marowak", "method": "Level 28"}
)

Marowak = Pokemon(
    ID = 104,
    name = "Marowak",
    types = ["Ground"],
    description = "It wields a bone club to defend itself and crack open berries.",
    stats = {"HP": 60, "Attack": 80, "Defense": 110, "Special Attack": 50, "Special Defense": 80, "Speed": 45},
    abilities = ["Rock Head", "Lightning Rod", "Battle Armor"],
    height = 1.0,
    weight = 45.0
)

Hitmonlee = Pokemon(
    ID = 105,
    name = "Hitmonlee",
    types = ["Fighting"],
    description = "A master of kicking techniques. Its legs stretch endlessly.",
    stats = {"HP": 50, "Attack": 120, "Defense": 53, "Special Attack": 35, "Special Defense": 110, "Speed": 87},
    abilities = ["Limber", "Reckless", "Unburden"],
    height = 1.5,
    weight = 49.8
)
