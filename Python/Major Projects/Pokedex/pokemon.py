import random

# Where each Pokemon will be stored
pokedex = {}

class Pokemon:

    def __init__(self, ID, name, types, description, stats, abilities, height, weight, evolutions = None):

        # List of pokemon
        self.ID = ID
        self.name = name
        self.types = types
        self.description = description
        self.stats = stats
        self.abilities = abilities
        self.height = height
        self.weight = weight
        self.evolutions = evolutions or {}

        # Auto register each object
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
        elif "next" in self.evolutions:
            print(f"Evolves into {self.evolutions['next']} by {self.evolutions['method']}")

        # Branched evolutions
        else:
            for evo, method in self.evolutions.items():
                print(f"Evolves into {evo} by {method}")
        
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
    ID = 42,
    name = "Golbat",
    types = ["Poison", "Flying"],
    description = "Flies silently through the night skies.",
    stats = {"HP": 75, "Attack": 80, "Defense": 70, "Special Attack": 65, "Special Defense": 75, "Speed": 90},
    abilities = ["Inner Focus", "Infiltrator"],
    height = 1.6,
    weight = 55.0,
    evolutions = {"next": "Crobat", "method": "High friendship"}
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
    description = "The honey it drools smells so atrocious that it can curl noses over a mile away.",
    stats = {"HP": 60, "Attack": 65, "Defense": 70, "Special Attack": 85, "Special Defense": 75, "Speed": 40},
    abilities = ["Chlorophyll", "Stench"],
    height = 0.8,
    weight = 8.6,
    evolutions = {"Vileplume": "Leaf Stone", "Bellossom": "Sun Stone"}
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
    ID = 61,
    name = "Poliwhirl",
    types = ["Water"],
    description = "Its skin is always wet. The spiral pattern is its vital organs showing through.",
    stats = {"HP": 65, "Attack": 65, "Defense": 65, "Special Attack": 50, "Special Defense": 50, "Speed": 90},
    abilities = ["Water Absorb", "Damp", "Swift Swim"],
    height = 1.0,
    weight = 20.0,
    evolutions = {"Poliwrath": "Water Stone", "Politoed": "King's Rock"}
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

Bellsprout = Pokemon(
    ID = 69,
    name = "Bellsprout",
    types = ["Grass", "Poison"],
    description = "A carnivorous Pokémon that traps and eats bugs. Uses its roots to absorb nutrients.",
    stats = {
        "HP": 50,
        "Attack": 75,
        "Defense": 35,
        "Special Attack": 70,
        "Special Defense": 30,
        "Speed": 40
    },
    abilities = ["Chlorophyll", "Gluttony"],
    height = 0.7,
    weight = 4.0,
    evolutions = {"next": "Weepinbell", "method": "Level 21"}
)

Weepinbell = Pokemon(
    ID = 70,
    name = "Weepinbell",
    types = ["Grass", "Poison"],
    description = "It spits poison powder to immobilize enemies, then finishes them with acid.",
    stats = {
        "HP": 65,
        "Attack": 90,
        "Defense": 50,
        "Special Attack": 85,
        "Special Defense": 45,
        "Speed": 55
    },
    abilities = ["Chlorophyll", "Gluttony"],
    height = 1.0,
    weight = 6.4,
    evolutions = {"next": "Victreebel", "method": "Leaf Stone"}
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
    description = "Incredibly slow and dopey. Takes five seconds to feel pain.",
    stats = {"HP": 90, "Attack": 65, "Defense": 65, "Special Attack": 40, "Special Defense": 40, "Speed": 15},
    abilities = ["Oblivious", "Own Tempo", "Regenerator"],
    height = 1.2,
    weight = 36.0,
    evolutions = {"Slowbro": "Level 37", "Slowking": "King's Rock"}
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
    evolutions = {"next": "Steelix", "method": "trading while it's holding a Metal Coat"}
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

Hitmonchan = Pokemon(
    ID = 106,
    name = "Hitmonchan",
    types = ["Fighting"],
    description = "Throws punches faster than the eye can see.",
    stats = {"HP": 50, "Attack": 105, "Defense": 79, "Special Attack": 35, "Special Defense": 110, "Speed": 76},
    abilities = ["Keen Eye", "Iron Fist", "Inner Focus"],
    height = 1.4,
    weight = 50.2
)

Lickitung = Pokemon(
    ID = 107,
    name = "Lickitung",
    types = ["Normal"],
    description = "Its tongue can be over 1.5 times its body length. It licks to investigate.",
    stats = {"HP": 90, "Attack": 55, "Defense": 75, "Special Attack": 60, "Special Defense": 75, "Speed": 30},
    abilities = ["Own Tempo", "Oblivious", "Cloud Nine"],
    height = 1.2,
    weight = 65.5,
    evolutions = {"next": "Lickilicky", "method": "Level Up (Gen IV)"}
)

Koffing = Pokemon(
    ID = 108,
    name = "Koffing",
    types = ["Poison"],
    description = "Filled with toxic gas. Swells up, and explodes when threatened.",
    stats = {"HP": 40, "Attack": 65, "Defense": 95, "Special Attack": 60, "Special Defense": 45, "Speed": 35},
    abilities = ["Levitate"],
    height = 0.6,
    weight = 1.0,
    evolutions = {"next": "Weezing", "method": "Level 35"}
)

Weezing = Pokemon(
    ID = 109,
    name = "Weezing",
    types = ["Poison"],
    description = "Generates a horrible stench from its two heads.",
    stats = {"HP": 65, "Attack": 90, "Defense": 120, "Special Attack": 85, "Special Defense": 70, "Speed": 60},
    abilities = ["Levitate"],
    height = 1.2,
    weight = 9.5
)

Rhyhorn = Pokemon(
    ID = 110,
    name = "Rhyhorn",
    types = ["Ground", "Rock"],
    description = "Runs at 40 mph while charging its enemies.",
    stats = {"HP": 80, "Attack": 85, "Defense": 95, "Special Attack": 30, "Special Defense": 30, "Speed": 25},
    abilities = ["Lightning Rod", "Rock Head", "Reckless"],
    height = 1.0,
    weight = 115.0,
    evolutions = {"next": "Rhydon", "method": "Level 42"}
)

Rhydon = Pokemon(
    ID = 111,
    name = "Rhydon",
    types = ["Ground", "Rock"],
    description = "Its horn can pierce anything. It charges at 40 mph.",
    stats = {"HP": 105, "Attack": 130, "Defense": 120, "Special Attack": 45, "Special Defense": 45, "Speed": 40},
    abilities = ["Lightning Rod", "Rock Head", "Reckless"],
    height = 1.9,
    weight = 120.0
)

Chansey = Pokemon(
    ID = 112,
    name = "Chansey",
    types = ["Normal"],
    description = "Carries a nutritious egg in its pouch. Extremely kind and gentle.",
    stats = {"HP": 250, "Attack": 5, "Defense": 5, "Special Attack": 35, "Special Defense": 105, "Speed": 50},
    abilities = ["Natural Cure", "Serene Grace", "Healer"],
    height = 1.1,
    weight = 34.6,
    evolutions = {"next": "Blissey", "method": "Level Up (Happiness)"}
)

Tangela = Pokemon(
    ID = 113,
    name = "Tangela",
    types = ["Grass"],
    description = "Its entire body is swathed with thick blue vines.",
    stats = {"HP": 65, "Attack": 55, "Defense": 115, "Special Attack": 100, "Special Defense": 40, "Speed": 60},
    abilities = ["Chlorophyll", "Leaf Guard", "Regenerator"],
    height = 1.0,
    weight = 35.0,
    evolutions = {"next": "Tangrowth", "method": "Level Up (Gen IV)"}
)

Kangaskhan = Pokemon(
    ID = 114,
    name = "Kangaskhan",
    types = ["Normal"],
    description = "Carries a baby in its pouch. Protects it fiercely.",
    stats = {"HP": 105, "Attack": 95, "Defense": 80, "Special Attack": 40, "Special Defense": 80, "Speed": 90},
    abilities = ["Early Bird", "Scrappy", "Inner Focus"],
    height = 2.2,
    weight = 80.0
)

Horsea = Pokemon(
    ID = 115,
    name = "Horsea",
    types = ["Water"],
    description = "Swims gracefully using its tail. Shoots water from its mouth.",
    stats = {"HP": 30, "Attack": 40, "Defense": 70, "Special Attack": 70, "Special Defense": 25, "Speed": 60},
    abilities = ["Swift Swim", "Sniper", "Damp"],
    height = 0.4,
    weight = 8.0,
    evolutions = {"next": "Seadra", "method": "Level 32"}
)

Seadra = Pokemon(
    ID = 116,
    name = "Seadra",
    types = ["Water"],
    description = "Strongly swims backward using the fins on its back.",
    stats = {"HP": 55, "Attack": 65, "Defense": 95, "Special Attack": 95, "Special Defense": 45, "Speed": 85},
    abilities = ["Poison Point", "Sniper", "Damp"],
    height = 1.2,
    weight = 25.0,
    evolutions = {"next": "Kingdra", "method": "Trade while holding a Dragon Scale."}
)

Goldeen = Pokemon(
    ID = 117,
    name = "Goldeen",
    types = ["Water"],
    description = "Beautiful, elegant Pokémon. Swims gracefully and is admired by all.",
    stats = {"HP": 45, "Attack": 67, "Defense": 60, "Special Attack": 35, "Special Defense": 50, "Speed": 63},
    abilities = ["Swift Swim", "Water Veil", "Lightning Rod"],
    height = 0.6,
    weight = 15.0,
    evolutions = {"next": "Seaking", "method": "Level 33"}
)

Seaking = Pokemon(
    ID = 118,
    name = "Seaking",
    types = ["Water"],
    description = "Its horn can detect water currents. Swims very powerfully.",
    stats = {"HP": 80, "Attack": 92, "Defense": 65, "Special Attack": 65, "Special Defense": 80, "Speed": 68},
    abilities = ["Swift Swim", "Water Veil", "Lightning Rod"],
    height = 1.3,
    weight = 39.0
)

Staryu = Pokemon(
    ID = 119,
    name = "Staryu",
    types = ["Water"],
    description = "Mysterious Pokémon. Its central core glows with a red light.",
    stats = {"HP": 30, "Attack": 45, "Defense": 55, "Special Attack": 70, "Special Defense": 55, "Speed": 85},
    abilities = ["Illuminate", "Natural Cure", "Analytic"],
    height = 0.8,
    weight = 34.5,
    evolutions = {"next": "Starmie", "method": "Water Stone"}
)

Starmie = Pokemon(
    ID = 120,
    name = "Starmie",
    types = ["Water", "Psychic"],
    description = "Its core glows in seven colors. It can spin at high speed to attack.",
    stats = {"HP": 60, "Attack": 75, "Defense": 85, "Special Attack": 100, "Special Defense": 85, "Speed": 115},
    abilities = ["Illuminate", "Natural Cure", "Analytic"],
    height = 1.1,
    weight = 80.0
)

Stantler = Pokemon(
    ID = 121,
    name = "Stantler",
    types = ["Normal"],
    description = "Uses its magnificent antlers to sense danger. Can calm people with its gaze.",
    stats = {"HP": 73, "Attack": 95, "Defense": 62, "Special Attack": 85, "Special Defense": 65, "Speed": 85},
    abilities = ["Intimidate", "Frisk", "Sap Sipper"],
    height = 1.4,
    weight = 71.2
)

Smeargle = Pokemon(
    ID = 122,
    name = "Smeargle",
    types = ["Normal"],
    description = "It marks territory by painting everywhere. Can copy any move with Sketch.",
    stats = {"HP": 55, "Attack": 20, "Defense": 35, "Special Attack": 20, "Special Defense": 45, "Speed": 75},
    abilities = ["Own Tempo", "Technician", "Moody"],
    height = 1.2,
    weight = 58.0
)

Tauros = Pokemon(
    ID = 123,
    name = "Tauros",
    types = ["Normal"],
    description = "Runs at full speed and strikes with its three tails.",
    stats = {"HP": 75, "Attack": 100, "Defense": 95, "Special Attack": 40, "Special Defense": 70, "Speed": 110},
    abilities = ["Intimidate", "Anger Point", "Sheer Force"],
    height = 1.4,
    weight = 88.4
)

Magikarp = Pokemon(
    ID = 124,
    name = "Magikarp",
    types = ["Water"],
    description = "Weak and splashy, but it evolves into a powerful Pokémon.",
    stats = {"HP": 20, "Attack": 10, "Defense": 55, "Special Attack": 15, "Special Defense": 20, "Speed": 80},
    abilities = ["Swift Swim", "Rattled"],
    height = 0.9,
    weight = 10.0,
    evolutions = {"next": "Gyarados", "method": "Level 20"}
)

Gyarados = Pokemon(
    ID = 125,
    name = "Gyarados",
    types = ["Water", "Flying"],
    description = "Aggressive and violent. Known to destroy whole cities when angered.",
    stats = {"HP": 95, "Attack": 125, "Defense": 79, "Special Attack": 60, "Special Defense": 100, "Speed": 81},
    abilities = ["Intimidate", "Moxie"],
    height = 6.5,
    weight = 235.0
)

Lapras = Pokemon(
    ID = 126,
    name = "Lapras",
    types = ["Water", "Ice"],
    description = "Gentle and intelligent. Can ferry people across bodies of water.",
    stats = {"HP": 130, "Attack": 85, "Defense": 80, "Special Attack": 85, "Special Defense": 95, "Speed": 60},
    abilities = ["Water Absorb", "Shell Armor", "Hydration"],
    height = 2.5,
    weight = 220.0
)

Ditto = Pokemon(
    ID = 127,
    name = "Ditto",
    types = ["Normal"],
    description = "Can transform into anything. Mimics movements and appearance perfectly.",
    stats = {"HP": 48, "Attack": 48, "Defense": 48, "Special Attack": 48, "Special Defense": 48, "Speed": 48},
    abilities = ["Limber", "Imposter"],
    height = 0.3,
    weight = 4.0,
    evolutions = {}
)

Eevee = Pokemon(
    ID = 133,
    name = "Eevee",
    types = ["Normal"],
    description = "Its genetic code is unstable, so it could evolve in a variety of ways.",
    stats = {"HP": 55, "Attack": 55, "Defense": 50, "Special Attack": 45, "Special Defense": 65, "Speed": 55},
    abilities = ["Run Away", "Adaptability", "Anticipation"],
    height = 0.3,
    weight = 6.5,
    evolutions = {"Vaporeon": "Water Stone", "Jolteon": "Thunder Stone", "Flareon": "Fire Stone", "Espeon": "Happiness at Day", "Umbreon": "Happiness at Night", "Leafeon": "Leaf Stone", "Glaceon": "Ice Stone", "Sylveon": "Happiness & Fairy Move"
    }
)

Vaporeon = Pokemon(
    ID = 129,
    name = "Vaporeon",
    types = ["Water"],
    description = "Adapted to water. Can melt into water to hide.",
    stats = {"HP": 130, "Attack": 65, "Defense": 60, "Special Attack": 110, "Special Defense": 95, "Speed": 65},
    abilities = ["Water Absorb", "Hydration"],
    height = 1.0,
    weight = 29.0
)

Jolteon = Pokemon(
    ID = 130,
    name = "Jolteon",
    types = ["Electric"],
    description = "Extremely fast and generates electricity from friction in its fur.",
    stats = {"HP": 65, "Attack": 65, "Defense": 60, "Special Attack": 110, "Special Defense": 95, "Speed": 130},
    abilities = ["Volt Absorb", "Quick Feet"],
    height = 0.8,
    weight = 24.5
)

Flareon = Pokemon(
    ID = 131,
    name = "Flareon",
    types = ["Fire"],
    description = "Has a fiery coat. When storing heat in its body, it can reach high temperatures.",
    stats = {"HP": 65, "Attack": 130, "Defense": 60, "Special Attack": 95, "Special Defense": 110, "Speed": 65},
    abilities = ["Flash Fire", "Guts"],
    height = 0.9,
    weight = 25.0
)

Porygon = Pokemon(
    ID = 132,
    name = "Porygon",
    types = ["Normal"],
    description = "A Pokémon constructed entirely of programming code. Can move freely in cyberspace.",
    stats = {"HP": 65, "Attack": 60, "Defense": 70, "Special Attack": 85, "Special Defense": 75, "Speed": 40},
    abilities = ["Trace", "Download", "Analytic"],
    height = 0.8,
    weight = 36.5
)

Omanyte = Pokemon(
    ID = 133,
    name = "Omanyte",
    types = ["Rock", "Water"],
    description = "An ancient Pokémon revived from a fossil. Uses its tentacles to move and catch prey.",
    stats = {"HP": 35, "Attack": 40, "Defense": 100, "Special Attack": 90, "Special Defense": 55, "Speed": 35},
    abilities = ["Swift Swim", "Shell Armor", "Weak Armor"],
    height = 0.4,
    weight = 7.5,
    evolutions = {"next": "Omastar", "method": "Level 40"}
)

Omastar = Pokemon(
    ID = 134,
    name = "Omastar",
    types = ["Rock", "Water"],
    description = "Uses its 10 tentacles to grasp prey. Its shell is extremely hard.",
    stats = {"HP": 70, "Attack": 60, "Defense": 125, "Special Attack": 115, "Special Defense": 70, "Speed": 55},
    abilities = ["Swift Swim", "Shell Armor", "Weak Armor"],
    height = 1.0,
    weight = 35.0
)

Kabuto = Pokemon(
    ID = 135,
    name = "Kabuto",
    types = ["Rock", "Water"],
    description = "A Pokémon revived from a fossil. Hides under rocks and scavenges for food.",
    stats = {"HP": 30, "Attack": 80, "Defense": 90, "Special Attack": 55, "Special Defense": 45, "Speed": 55},
    abilities = ["Battle Armor", "Swift Swim"],
    height = 0.5,
    weight = 11.5,
    evolutions = {"next": "Kabutops", "method": "Level 40"}
)

Kabutops = Pokemon(
    ID = 136,
    name = "Kabutops",
    types = ["Rock", "Water"],
    description = "Swiftly moves through water and on land using its sickle-shaped claws.",
    stats = {"HP": 60, "Attack": 115, "Defense": 105, "Special Attack": 65, "Special Defense": 70, "Speed": 80},
    abilities = ["Battle Armor", "Swift Swim"],
    height = 1.3,
    weight = 40.5
)

Aerodactyl = Pokemon(
    ID = 136,
    name = "Aerodactyl",
    types = ["Rock", "Flying"],
    description = "A prehistoric Pokémon resurrected from a fossil. Extremely fast in flight.",
    stats = {"HP": 80, "Attack": 105, "Defense": 65, "Special Attack": 60, "Special Defense": 75, "Speed": 130},
    abilities = ["Rock Head", "Pressure", "Unnerve"],
    height = 1.8,
    weight = 59.0
)

Snorlax = Pokemon(
    ID = 137,
    name = "Snorlax",
    types = ["Normal"],
    description = "Always sleeping. Very docile. Its stomach can digest almost anything.",
    stats = {"HP": 160, "Attack": 110, "Defense": 65, "Special Attack": 65, "Special Defense": 110, "Speed": 30},
    abilities = ["Immunity", "Thick Fat", "Gluttony"],
    height = 2.1,
    weight = 460.0
)

Articuno = Pokemon(
    ID = 138,
    name = "Articuno",
    types = ["Ice", "Flying"],
    description = "A legendary bird. Can control ice and freeze opponents at will.",
    stats = {"HP": 90, "Attack": 85, "Defense": 100, "Special Attack": 95, "Special Defense": 125, "Speed": 85},
    abilities = ["Pressure", "Snow Cloak"],
    height = 1.7,
    weight = 55.4
)

Zapdos = Pokemon(
    ID = 139,
    name = "Zapdos",
    types = ["Electric", "Flying"],
    description = "A legendary bird. Its electric attacks can shock entire fields instantly.",
    stats = {"HP": 90, "Attack": 90, "Defense": 85, "Special Attack": 125, "Special Defense": 90, "Speed": 100},
    abilities = ["Pressure", "Static"],
    height = 1.6,
    weight = 52.6
)

Moltres = Pokemon(
    ID = 140,
    name = "Moltres",
    types = ["Fire", "Flying"],
    description = "A legendary bird. It blazes brightly as it flies, incinerating everything.",
    stats = {"HP": 90, "Attack": 100, "Defense": 90, "Special Attack": 125, "Special Defense": 85, "Speed": 90},
    abilities = ["Pressure", "Flame Body"],
    height = 2.0,
    weight = 60.0
)

Dratini = Pokemon(
    ID = 141,
    name = "Dratini",
    types = ["Dragon"],
    description = "A mystical Pokémon that sheds its skin as it grows. Very agile in water.",
    stats = {"HP": 41, "Attack": 64, "Defense": 45, "Special Attack": 50, "Special Defense": 50, "Speed": 50},
    abilities = ["Shed Skin", "Marvel Scale"],
    height = 1.8,
    weight = 3.3,
    evolutions = {"next": "Dragonair", "method": "Level 30"}
)

Dragonair = Pokemon(
    ID = 142,
    name = "Dragonair",
    types = ["Dragon"],
    description = "A mystical Pokémon that floats gracefully. Has a serene aura that calms storms.",
    stats = {"HP": 61, "Attack": 84, "Defense": 65, "Special Attack": 70, "Special Defense": 70, "Speed": 70},
    abilities = ["Shed Skin", "Marvel Scale"],
    height = 4.0,
    weight = 16.5,
    evolutions = {"next": "Dragonite", "method": "Level 55"}
)

Dragonite = Pokemon(
    ID = 143,
    name = "Dragonite",
    types = ["Dragon", "Flying"],
    description = "Extremely powerful and intelligent. Can circle the globe in just 16 hours.",
    stats = {"HP": 91, "Attack": 134, "Defense": 95, "Special Attack": 100, "Special Defense": 100, "Speed": 80},
    abilities = ["Inner Focus", "Multiscale"],
    height = 2.2,
    weight = 210.0
)

Mewtwo = Pokemon(
    ID = 144,
    name = "Mewtwo",
    types = ["Psychic"],
    description = "A genetically-engineered Pokémon created from Mew’s DNA. Extremely powerful.",
    stats = {"HP": 106, "Attack": 110, "Defense": 90, "Special Attack": 154, "Special Defense": 90, "Speed": 130},
    abilities = ["Pressure", "Unnerve"],
    height = 2.0,
    weight = 122.0
)

Mew = Pokemon(
    ID = 145,
    name = "Mew",
    types = ["Psychic"],
    description = "A mythical Pokémon said to possess the genetic code of all Pokémon.",
    stats = {"HP": 100, "Attack": 100, "Defense": 100, "Special Attack": 100, "Special Defense": 100, "Speed": 100},
    abilities = ["Synchronize"],
    height = 0.4,
    weight = 4.0
)

Chikorita = Pokemon(
    ID = 152,
    name = "Chikorita",
    types = ["Grass"],
    description = "A sweet aroma from its leaf soothes emotions. Very friendly and calm.",
    stats = {"HP": 45, "Attack": 49, "Defense": 65, "Special Attack": 49, "Special Defense": 65, "Speed": 45},
    abilities = ["Overgrow", "Leaf Guard"],
    height = 0.9,
    weight = 6.4,
    evolutions = {"next": "Bayleef", "method": "Level 16"}
)

Bayleef = Pokemon(
    ID = 153,
    name = "Bayleef",
    types = ["Grass"],
    description = "The aroma from the leaf around its neck is invigorating. Wakes allies’ spirits.",
    stats = {"HP": 60, "Attack": 62, "Defense": 80, "Special Attack": 63, "Special Defense": 80, "Speed": 60},
    abilities = ["Overgrow", "Leaf Guard"],
    height = 1.2,
    weight = 15.8,
    evolutions = {"next": "Meganium", "method": "Level 32"}
)

Meganium = Pokemon(
    ID = 154,
    name = "Meganium",
    types = ["Grass"],
    description = "The aroma from its flower can calm any hostile feeling.",
    stats = {"HP": 80, "Attack": 82, "Defense": 100, "Special Attack": 83, "Special Defense": 100, "Speed": 80},
    abilities = ["Overgrow", "Leaf Guard"],
    height = 1.8,
    weight = 100.5
)

Cyndaquil = Pokemon(
    ID = 155,
    name = "Cyndaquil",
    types = ["Fire"],
    description = "Flames erupt from its back when startled or attacked.",
    stats = {"HP": 39, "Attack": 52, "Defense": 43, "Special Attack": 60, "Special Defense": 50, "Speed": 65},
    abilities = ["Blaze", "Flash Fire"],
    height = 0.5,
    weight = 7.9,
    evolutions = {"next": "Quilava", "method": "Level 14"}
)

Quilava = Pokemon(
    ID = 156,
    name = "Quilava",
    types = ["Fire"],
    description = "Its flames burn fiercely when angered. Known for its speed and agility.",
    stats = {"HP": 58, "Attack": 64, "Defense": 58, "Special Attack": 80, "Special Defense": 65, "Speed": 80},
    abilities = ["Blaze", "Flash Fire"],
    height = 0.9,
    weight = 19.0,
    evolutions = {"next": "Typhlosion", "method": "Level 36"}
)

Typhlosion = Pokemon(
    ID = 157,
    name = "Typhlosion",
    types = ["Fire"],
    description = "Its fiery mane can scorch everything around it. Highly aggressive in battle.",
    stats = {"HP": 78, "Attack": 84, "Defense": 78, "Special Attack": 109, "Special Defense": 85, "Speed": 100},
    abilities = ["Blaze", "Flash Fire"],
    height = 1.7,
    weight = 79.5
)

Totodile = Pokemon(
    ID = 158,
    name = "Totodile",
    types = ["Water"],
    description = "A little troublemaker. Its powerful jaws can crush anything.",
    stats = {"HP": 50, "Attack": 65, "Defense": 64, "Special Attack": 44, "Special Defense": 48, "Speed": 43},
    abilities = ["Torrent", "Sheer Force"],
    height = 0.6,
    weight = 9.5,
    evolutions = {"next": "Croconaw", "method": "Level 18"}
)

Croconaw = Pokemon(
    ID = 159,
    name = "Croconaw",
    types = ["Water"],
    description = "Its jaws are powerful enough to crush rocks. Enjoys tearing things apart.",
    stats = {"HP": 65, "Attack": 80, "Defense": 80, "Special Attack": 59, "Special Defense": 63, "Speed": 58},
    abilities = ["Torrent", "Sheer Force"],
    height = 1.1,
    weight = 25.0,
    evolutions = {"next": "Feraligatr", "method": "Level 30"}
)

Feraligatr = Pokemon(
    ID = 160,
    name = "Feraligatr",
    types = ["Water"],
    description = "Extremely strong jaw. It dominates aquatic and land battles alike.",
    stats = {"HP": 85, "Attack": 105, "Defense": 100, "Special Attack": 79, "Special Defense": 83, "Speed": 78},
    abilities = ["Torrent", "Sheer Force"],
    height = 2.3,
    weight = 88.8
)

Sentret = Pokemon(
    ID = 161,
    name = "Sentret",
    types = ["Normal"],
    description = "Stands on its tail to survey its surroundings. Extremely alert.",
    stats = {"HP": 35, "Attack": 46, "Defense": 34, "Special Attack": 35, "Special Defense": 45, "Speed": 20},
    abilities = ["Run Away", "Keen Eye", "Frisk"],
    height = 0.8,
    weight = 6.0,
    evolutions = {"next": "Furret", "method": "Level 15"}
)

Furret = Pokemon(
    ID = 162,
    name = "Furret",
    types = ["Normal"],
    description = "Very agile. Its long body allows it to slither quickly through narrow spaces.",
    stats = {"HP": 85, "Attack": 76, "Defense": 64, "Special Attack": 45, "Special Defense": 55, "Speed": 90},
    abilities = ["Run Away", "Keen Eye", "Frisk"],
    height = 1.8,
    weight = 32.5
)

Hoothoot = Pokemon(
    ID = 163,
    name = "Hoothoot",
    types = ["Normal", "Flying"],
    description = "Always keeps one eye open. Uses echo-location to navigate.",
    stats = {"HP": 60, "Attack": 30, "Defense": 30, "Special Attack": 36, "Special Defense": 56, "Speed": 50},
    abilities = ["Insomnia", "Keen Eye", "Tinted Lens"],
    height = 0.7,
    weight = 21.2,
    evolutions = {"next": "Noctowl", "method": "Level 20"}
)

Noctowl = Pokemon(
    ID = 164,
    name = "Noctowl",
    types = ["Normal", "Flying"],
    description = "A highly intelligent Pokémon. Can rotate its head almost 180 degrees.",
    stats = {"HP": 100, "Attack": 50, "Defense": 50, "Special Attack": 76, "Special Defense": 96, "Speed": 70},
    abilities = ["Insomnia", "Keen Eye", "Tinted Lens"],
    height = 1.6,
    weight = 40.8
)

Ledyba = Pokemon(
    ID = 165,
    name = "Ledyba",
    types = ["Bug", "Flying"],
    description = "Gathers in swarms. Friendly and hardworking, often seen helping others.",
    stats = {"HP": 40, "Attack": 20, "Defense": 30, "Special Attack": 40, "Special Defense": 80, "Speed": 55},
    abilities = ["Swarm", "Early Bird", "Rattled"],
    height = 0.6,
    weight = 10.8,
    evolutions = {"next": "Ledian", "method": "Level 18"}
)

Ledian = Pokemon(
    ID = 166,
    name = "Ledian",
    types = ["Bug", "Flying"],
    description = "Flys in swarms. Uses its legs to fight and antennae to sense danger.",
    stats = {"HP": 55, "Attack": 35, "Defense": 50, "Special Attack": 55, "Special Defense": 110, "Speed": 85},
    abilities = ["Swarm", "Early Bird", "Rattled"],
    height = 1.2,
    weight = 35.6
)

Spinarak = Pokemon(
    ID = 167,
    name = "Spinarak",
    types = ["Bug", "Poison"],
    description = "Spins silk and weaves it into traps to catch prey.",
    stats = {"HP": 40, "Attack": 60, "Defense": 40, "Special Attack": 40, "Special Defense": 40, "Speed": 30},
    abilities = ["Swarm", "Insomnia", "Sniper"],
    height = 0.5,
    weight = 8.5,
    evolutions = {"next": "Ariados", "method": "Level 22"}
)

Ariados = Pokemon(
    ID = 168,
    name = "Ariados",
    types = ["Bug", "Poison"],
    description = "Uses its long legs to move swiftly and to tie prey in sticky webs.",
    stats = {"HP": 70, "Attack": 90, "Defense": 70, "Special Attack": 60, "Special Defense": 70, "Speed": 40},
    abilities = ["Swarm", "Insomnia", "Sniper"],
    height = 1.1,
    weight = 35.0
)

Crobat = Pokemon(
    ID = 169,
    name = "Crobat",
    types = ["Poison", "Flying"],
    description = "Extremely fast. Flies silently to attack with stealth.",
    stats = {"HP": 85, "Attack": 90, "Defense": 80, "Special Attack": 70, "Special Defense": 80, "Speed": 130},
    abilities = ["Inner Focus", "Infiltrator"],
    height = 1.8,
    weight = 75.0
)

Chinchou = Pokemon(
    ID = 170,
    name = "Chinchou",
    types = ["Water", "Electric"],
    description = "Generates electricity from its antennae to stun foes and attract prey.",
    stats = {"HP": 75, "Attack": 38, "Defense": 38, "Special Attack": 56, "Special Defense": 56, "Speed": 67},
    abilities = ["Volt Absorb", "Illuminate", "Water Absorb"],
    height = 0.5,
    weight = 12.0,
    evolutions = {"next": "Lanturn", "method": "Level 27"}
)

Lanturn = Pokemon(
    ID = 171,
    name = "Lanturn",
    types = ["Water", "Electric"],
    description = "Its body lights up to attract prey and communicate with others.",
    stats = {"HP": 125, "Attack": 58, "Defense": 58, "Special Attack": 76, "Special Defense": 76, "Speed": 67},
    abilities = ["Volt Absorb", "Illuminate", "Water Absorb"],
    height = 1.2,
    weight = 22.5
)

Pichu = Pokemon(
    ID = 172,
    name = "Pichu",
    types = ["Electric"],
    description = "A tiny Pokémon that stores electricity in its cheeks. Shocks easily when excited.",
    stats = {"HP": 20, "Attack": 40, "Defense": 15, "Special Attack": 35, "Special Defense": 35, "Speed": 60},
    abilities = ["Static", "Lightning Rod"],
    height = 0.3,
    weight = 2.0,
    evolutions = {"next": "Pikachu", "method": "Level Up (Happiness)"}
)

Cleffa = Pokemon(
    ID = 173,
    name = "Cleffa",
    types = ["Fairy"],
    description = "A tiny Pokémon that brings joy. Loves to play in the moonlight.",
    stats = {"HP": 50, "Attack": 25, "Defense": 28, "Special Attack": 45, "Special Defense": 55, "Speed": 15},
    abilities = ["Cute Charm", "Magic Guard", "Friend Guard"],
    height = 0.3,
    weight = 3.0,
    evolutions = {"next": "Clefairy", "method": "Level Up (Happiness)"}
)

Igglybuff = Pokemon(
    ID = 174,
    name = "Igglybuff",
    types = ["Normal", "Fairy"],
    description = "Sings lullabies to calm others. Its soft body absorbs impacts.",
    stats = {"HP": 90, "Attack": 30, "Defense": 15, "Special Attack": 40, "Special Defense": 20, "Speed": 15},
    abilities = ["Cute Charm", "Competitive", "Friend Guard"],
    height = 0.3,
    weight = 1.0,
    evolutions = {"next": "Jigglypuff", "method": "Level Up (Happiness)"}
)

Togepi = Pokemon(
    ID = 175,
    name = "Togepi",
    types = ["Fairy"],
    description = "Born with happiness in its shell. Its joy spreads to others.",
    stats = {"HP": 35, "Attack": 20, "Defense": 65, "Special Attack": 40, "Special Defense": 65, "Speed": 20},
    abilities = ["Hustle", "Serene Grace", "Super Luck"],
    height = 0.3,
    weight = 1.5,
    evolutions = {"next": "Togetic", "method": "Level Up (Happiness)"}
)

Togetic = Pokemon(
    ID = 176,
    name = "Togetic",
    types = ["Fairy", "Flying"],
    description = "Spreads joy wherever it flies. Loved for its gentle nature.",
    stats = {"HP": 55, "Attack": 40, "Defense": 85, "Special Attack": 80, "Special Defense": 105, "Speed": 40},
    abilities = ["Hustle", "Serene Grace", "Super Luck"],
    height = 0.6,
    weight = 3.2
)

Natu = Pokemon(
    ID = 177,
    name = "Natu",
    types = ["Psychic", "Flying"],
    description = "Small but alert. Can sense the emotions of people and Pokémon.",
    stats = {"HP": 40, "Attack": 50, "Defense": 45, "Special Attack": 70, "Special Defense": 45, "Speed": 70},
    abilities = ["Synchronize", "Early Bird", "Magic Bounce"],
    height = 0.2,
    weight = 2.0,
    evolutions = {"next": "Xatu", "method": "Level 25"}
)

Xatu = Pokemon(
    ID = 178,
    name = "Xatu",
    types = ["Psychic", "Flying"],
    description = "Stands motionless while observing the sun. Can predict the future.",
    stats = {"HP": 65, "Attack": 75, "Defense": 70, "Special Attack": 95, "Special Defense": 70, "Speed": 95},
    abilities = ["Synchronize", "Early Bird", "Magic Bounce"],
    height = 1.5,
    weight = 15.0
)

Mareep = Pokemon(
    ID = 179,
    name = "Mareep",
    types = ["Electric"],
    description = "Its fluffy coat stores electricity. Sparks occur when its coat is rubbed.",
    stats = {"HP": 55, "Attack": 40, "Defense": 40, "Special Attack": 65, "Special Defense": 45, "Speed": 35},
    abilities = ["Static", "Plus"],
    height = 0.6,
    weight = 7.8,
    evolutions = {"next": "Flaaffy", "method": "Level 15"}
)

Flaaffy = Pokemon(
    ID = 180,
    name = "Flaaffy",
    types = ["Electric"],
    description = "Its fleece becomes electrically charged. Can fire electricity when attacked.",
    stats = {"HP": 70, "Attack": 55, "Defense": 55, "Special Attack": 80, "Special Defense": 60, "Speed": 45},
    abilities = ["Static", "Plus"],
    height = 0.8,
    weight = 13.3,
    evolutions = {"next": "Ampharos", "method": "Level 30"}
)

Ampharos = Pokemon(
    ID = 181,
    name = "Ampharos",
    types = ["Electric"],
    description = "The light from its tail can be seen for miles, guiding travelers.",
    stats = {"HP": 90, "Attack": 75, "Defense": 85, "Special Attack": 115, "Special Defense": 90, "Speed": 55},
    abilities = ["Static", "Plus"],
    height = 1.4,
    weight = 61.5
)

Bellossom = Pokemon(
    ID = 182,
    name = "Bellossom",
    types = ["Grass"],
    description = "Dances gracefully to draw out the full power of flowers.",
    stats = {"HP": 75, "Attack": 80, "Defense": 95, "Special Attack": 90, "Special Defense": 100, "Speed": 50},
    abilities = ["Chlorophyll", "Healer"],
    height = 0.4,
    weight = 5.8
)

Marill = Pokemon(
    ID = 183,
    name = "Marill",
    types = ["Water", "Fairy"],
    description = "Uses its tail as a buoy. Its oil-filled tail helps it float.",
    stats = {"HP": 70, "Attack": 20, "Defense": 50, "Special Attack": 20, "Special Defense": 50, "Speed": 40},
    abilities = ["Thick Fat", "Huge Power", "Sap Sipper"],
    height = 0.4,
    weight = 8.5,
    evolutions = {"next": "Azumarill", "method": "Level 18"}
)

Azumarill = Pokemon(
    ID = 184,
    name = "Azumarill",
    types = ["Water", "Fairy"],
    description = "Its long ears are powerful sensors. Can detect movements in water.",
    stats = {"HP": 100, "Attack": 50, "Defense": 80, "Special Attack": 60, "Special Defense": 80, "Speed": 50},
    abilities = ["Thick Fat", "Huge Power", "Sap Sipper"],
    height = 0.8,
    weight = 28.5
)

Sudowoodo = Pokemon(
    ID = 185,
    name = "Sudowoodo",
    types = ["Rock"],
    description = "Disguises itself as a tree to avoid attack. Hates water.",
    stats = {"HP": 70, "Attack": 100, "Defense": 115, "Special Attack": 30, "Special Defense": 65, "Speed": 30},
    abilities = ["Sturdy", "Rock Head", "Rattled"],
    height = 1.2,
    weight = 38.0
)

Politoed = Pokemon(
    ID = 186,
    name = "Politoed",
    types = ["Water"],
    description = "The leader of Poliwag and Poliwhirl. Its cry echoes across water.",
    stats = {"HP": 90, "Attack": 75, "Defense": 75, "Special Attack": 90, "Special Defense": 100, "Speed": 70},
    abilities = ["Water Absorb", "Damp", "Drizzle"],
    height = 1.1,
    weight = 33.9,
    evolutions = {"method": "Trading while it's holding a King's Rock"}
)

Hoppip = Pokemon(
    ID = 187,
    name = "Hoppip",
    types = ["Grass", "Flying"],
    description = "Floats on the wind. If it senses danger, it drifts away.",
    stats = {"HP": 35, "Attack": 35, "Defense": 40, "Special Attack": 35, "Special Defense": 55, "Speed": 50},
    abilities = ["Chlorophyll", "Leaf Guard", "Infiltrator"],
    height = 0.4,
    weight = 0.5,
    evolutions = {"next": "Skiploom", "method": "Level 18"}
)

Skiploom = Pokemon(
    ID = 188,
    name = "Skiploom",
    types = ["Grass", "Flying"],
    description = "Blooms when the weather warms. Its petals open wide.",
    stats = {"HP": 55, "Attack": 45, "Defense": 50, "Special Attack": 45, "Special Defense": 65, "Speed": 80},
    abilities = ["Chlorophyll", "Leaf Guard", "Infiltrator"],
    height = 0.6,
    weight = 1.0,
    evolutions = {"next": "Jumpluff", "method": "Level 27"}
)

Jumpluff = Pokemon(
    ID = 189,
    name = "Jumpluff",
    types = ["Grass", "Flying"],
    description = "Rides warm southern winds. Can travel vast distances.",
    stats = {"HP": 75, "Attack": 55, "Defense": 70, "Special Attack": 55, "Special Defense": 95, "Speed": 110},
    abilities = ["Chlorophyll", "Leaf Guard", "Infiltrator"],
    height = 0.8,
    weight = 3.0
)

Aipom = Pokemon(
    ID = 190,
    name = "Aipom",
    types = ["Normal"],
    description = "Uses its tail to hang from trees and snatch food.",
    stats = {"HP": 55, "Attack": 70, "Defense": 55, "Special Attack": 40, "Special Defense": 55, "Speed": 85},
    abilities = ["Run Away", "Pickup", "Skill Link"],
    height = 0.8,
    weight = 11.5
)

Sunkern = Pokemon(
    ID = 191,
    name = "Sunkern",
    types = ["Grass"],
    description = "Very weak. It survives by drinking morning dew.",
    stats = {"HP": 30, "Attack": 30, "Defense": 30, "Special Attack": 30, "Special Defense": 30, "Speed": 30},
    abilities = ["Chlorophyll", "Solar Power", "Early Bird"],
    height = 0.3,
    weight = 1.8,
    evolutions = {"next": "Sunflora", "method": "Use Sun Stone"}
)

Sunflora = Pokemon(
    ID = 192,
    name = "Sunflora",
    types = ["Grass"],
    description = "Turns toward the sun to absorb solar energy.",
    stats = {"HP": 75, "Attack": 75, "Defense": 55, "Special Attack": 105, "Special Defense": 85, "Speed": 30},
    abilities = ["Chlorophyll", "Solar Power", "Early Bird"],
    height = 0.8,
    weight = 8.5
)

Yanma = Pokemon(
    ID = 193,
    name = "Yanma",
    types = ["Bug", "Flying"],
    description = "Its eyes can see 360 degrees without moving its head.",
    stats = {"HP": 65, "Attack": 65, "Defense": 45, "Special Attack": 75, "Special Defense": 45, "Speed": 95},
    abilities = ["Speed Boost", "Compound Eyes", "Frisk"],
    height = 1.2,
    weight = 38.0,
    evolutions = {"next": "Yanmega", "method": "Level up knowing Ancient Power"}
)

Wooper = Pokemon(
    ID = 194,
    name = "Wooper",
    types = ["Water", "Ground"],
    description = "Lives in cold water. Its body is always slimy.",
    stats = {"HP": 55, "Attack": 45, "Defense": 45, "Special Attack": 25, "Special Defense": 25, "Speed": 15},
    abilities = ["Damp", "Water Absorb", "Unaware"],
    height = 0.4,
    weight = 8.5,
    evolutions = {"next": "Quagsire", "method": "Level 20"}
)

Quagsire = Pokemon(
    ID = 195,
    name = "Quagsire",
    types = ["Water", "Ground"],
    description = "Carefree and relaxed. Often bumps into boats while swimming.",
    stats = {"HP": 95, "Attack": 85, "Defense": 85, "Special Attack": 65, "Special Defense": 65, "Speed": 35},
    abilities = ["Damp", "Water Absorb", "Unaware"],
    height = 1.4,
    weight = 75.0
)

Espeon = Pokemon(
    ID = 196,
    name = "Espeon",
    types = ["Psychic"],
    description = "Uses psychic power to predict the future and protect its trainer.",
    stats = {"HP": 65, "Attack": 65, "Defense": 60, "Special Attack": 130, "Special Defense": 95, "Speed": 110},
    abilities = ["Synchronize", "Magic Bounce"],
    height = 0.9,
    weight = 26.5
)

Murkrow = Pokemon(
    ID = 198,
    name = "Murkrow",
    types = ["Dark", "Flying"],
    description = "Flies at night. Mischievous and loves shiny objects.",
    stats = {"HP": 60, "Attack": 85, "Defense": 42, "Special Attack": 85, "Special Defense": 42, "Speed": 91},
    abilities = ["Insomnia", "Super Luck", "Prankster"],
    height = 0.5,
    weight = 2.1,
    evolutions = {"next": "Honchkrow", "method": "Dusk Stone"}
)

Slowking = Pokemon(
    ID = 199,
    name = "Slowking",
    types = ["Water", "Psychic"],
    description = "Wears a Shellder on its head. The Shellder releases chemicals that make it smarter.",
    stats = {"HP": 95, "Attack": 75, "Defense": 80, "Special Attack": 100, "Special Defense": 110, "Speed": 30},
    abilities = ["Oblivious", "Own Tempo", "Regenerator"],
    height = 2.0,
    weight = 79.5,
    evolutions = None
)

Misdreavous = Pokemon(
    ID = 200,
    name = "Misdreavous",
    types = ["Ghost"],
    description = "Makes eerie cries to frighten people. Loves to appear suddenly and scare.",
    stats = {"HP": 60, "Attack": 60, "Defense": 60, "Special Attack": 85, "Special Defense": 85, "Speed": 85},
    abilities = ["Levitate"],
    height = 0.7,
    weight = 1.0,
    evolutions = {"next": "Mismagius", "method": "Dusk Stone"}
)

Unown = Pokemon(
    ID = 201,
    name = "Unown",
    types = ["Psychic"],
    description = "Shapes of letters. Only known to use Hidden Power as its attack.",
    stats = {"HP": 48, "Attack": 72, "Defense": 48, "Special Attack": 72, "Special Defense": 48, "Speed": 48},
    abilities = ["Levitate"],
    height = 0.5,
    weight = 5.0,
    evolutions = None
)

Wobbuffet = Pokemon(
    ID = 202,
    name = "Wobbuffet",
    types = ["Psychic"],
    description = "Always stands still. Counters attacks with incredible precision.",
    stats = {"HP": 190, "Attack": 33, "Defense": 58, "Special Attack": 33, "Special Defense": 58, "Speed": 33},
    abilities = ["Shadow Tag", "Telepathy"],
    height = 1.3,
    weight = 28.5,
    evolutions = None
)

Girafarig = Pokemon(
    ID = 203,
    name = "Girafarig",
    types = ["Normal", "Psychic"],
    description = "Rear head is capable of independent thought and attacks.",
    stats = {"HP": 70, "Attack": 80, "Defense": 65, "Special Attack": 90, "Special Defense": 65, "Speed": 85},
    abilities = ["Inner Focus", "Early Bird", "Sap Sipper"],
    height = 1.5,
    weight = 41.5,
    evolutions = None
)

Pineco = Pokemon(
    ID = 204,
    name = "Pineco",
    types = ["Bug"],
    description = "Explodes to protect itself from predators.",
    stats = {"HP": 50, "Attack": 65, "Defense": 90, "Special Attack": 35, "Special Defense": 35, "Speed": 15},
    abilities = ["Sturdy", "Overcoat"],
    height = 0.6,
    weight = 7.2,
    evolutions = {"next": "Forretress", "method": "Level 31"}
)

Forretress = Pokemon(
    ID = 205,
    name = "Forretress",
    types = ["Bug", "Steel"],
    description = "Hard shell protects it from any attack. Rolls to attack foes.",
    stats = {"HP": 75, "Attack": 90, "Defense": 140, "Special Attack": 60, "Special Defense": 60, "Speed": 40},
    abilities = ["Sturdy", "Overcoat"],
    height = 1.2,
    weight = 125.8,
)

Dunsparce = Pokemon(
    ID = 206,
    name = "Dunsparce",
    types = ["Normal"],
    description = "Burrows into the ground and lives in holes. Rarely seen by humans.",
    stats = {"HP": 100, "Attack": 70, "Defense": 70, "Special Attack": 65, "Special Defense": 65, "Speed": 45},
    abilities = ["Serene Grace", "Run Away", "Rattled"],
    height = 1.5,
    weight = 14.0,
)

Gligar = Pokemon(
    ID = 207,
    name = "Gligar",
    types = ["Ground", "Flying"],
    description = "It glides as if sliding. It startles foes by clamping onto their faces.",
    stats = {"HP": 65, "Attack": 75, "Defense": 105, "Special Attack": 35, "Special Defense": 65, "Speed": 85},
    abilities = ["Hyper Cutter", "Sand Veil", "Immunity"],
    height = 1.1,
    weight = 64.8,
    evolutions = {"next": "Gliscor", "method": "Level up at night holding Razor Fang"}
)

Snubbull = Pokemon(
    ID = 209,
    name = "Snubbull",
    types = ["Fairy"],
    description = "Cute but vicious. Bites anyone who provokes it.",
    stats = {"HP": 60, "Attack": 80, "Defense": 50, "Special Attack": 40, "Special Defense": 40, "Speed": 30},
    abilities = ["Intimidate", "Run Away", "Rattled"],
    height = 0.6,
    weight = 7.8,
    evolutions = {"next": "Granbull", "method": "Level 23"}
)

Granbull = Pokemon(
    ID = 210,
    name = "Granbull",
    types = ["Fairy"],
    description = "Intimidates with its huge fangs. Packs a heavy bite.",
    stats = {"HP": 90, "Attack": 120, "Defense": 75, "Special Attack": 60, "Special Defense": 60, "Speed": 45},
    abilities = ["Intimidate", "Quick Feet", "Rattled"],
    height = 1.4,
    weight = 48.7,
    evolutions = None
)

Qwilfish = Pokemon(
    ID = 211,
    name = "Qwilfish",
    types = ["Water", "Poison"],
    description = "Inflates its body by swallowing water. Poisonous spikes cover its body.",
    stats = {"HP": 65, "Attack": 95, "Defense": 85, "Special Attack": 55, "Special Defense": 55, "Speed": 85},
    abilities = ["Poison Point", "Inflate", "Swift Swim"],
    height = 0.5,
    weight = 3.9
)

Scizor = Pokemon(
    ID = 212,
    name = "Scizor",
    types = ["Bug", "Steel"],
    description = "Steel-hard pincers crush prey easily. Evolves from Scyther with Metal Coat trade.",
    stats = {"HP": 70, "Attack": 130, "Defense": 100, "Special Attack": 55, "Special Defense": 80, "Speed": 65},
    abilities = ["Swarm", "Technician", "Light Metal"],
    height = 1.8,
    weight = 118.0
)

Shuckle = Pokemon(
    ID = 213,
    name = "Shuckle",
    types = ["Bug", "Rock"],
    description = "Stores berries in its shell. The juices turn into a delicious beverage over time.",
    stats = {"HP": 20, "Attack": 10, "Defense": 230, "Special Attack": 10, "Special Defense": 230, "Speed": 5},
    abilities = ["Sturdy", "Gluttony", "Contrary"],
    height = 0.6,
    weight = 20.5
)

Heracross = Pokemon(
    ID = 214,
    name = "Heracross",
    types = ["Bug", "Fighting"],
    description = "Uses its horn to throw opponents. Powerful and headstrong.",
    stats = {"HP": 80, "Attack": 125, "Defense": 75, "Special Attack": 40, "Special Defense": 95, "Speed": 85},
    abilities = ["Swarm", "Guts", "Moxie"],
    height = 1.5,
    weight = 54.0
)

Sneasel = Pokemon(
    ID = 215,
    name = "Sneasel",
    types = ["Dark", "Ice"],
    description = "Cunning and quick. Slashes with sharp claws to hunt prey.",
    stats = {"HP": 55, "Attack": 95, "Defense": 55, "Special Attack": 35, "Special Defense": 75, "Speed": 115},
    abilities = ["Inner Focus", "Keen Eye", "Pickpocket"],
    height = 0.9,
    weight = 28.0,
    evolutions = {"next": "Weavile", "method": "Level up at night holding Razor Claw"}
)

Teddiursa = Pokemon(
    ID = 216,
    name = "Teddiursa",
    types = ["Normal"],
    description = "Loves honey. Bears small, agile, and playful.",
    stats = {"HP": 60, "Attack": 80, "Defense": 50, "Special Attack": 50, "Special Defense": 50, "Speed": 40},
    abilities = ["Pickup", "Quick Feet", "Honey Gather"],
    height = 0.6,
    weight = 8.8,
    evolutions = {"next": "Ursaring", "method": "Level 30"}
)

Ursaring = Pokemon(
    ID = 217,
    name = "Ursaring",
    types = ["Normal"],
    description = "Strong and fearless. Powerful claws shred prey easily.",
    stats = {"HP": 90, "Attack": 130, "Defense": 75, "Special Attack": 75, "Special Defense": 75, "Speed": 55},
    abilities = ["Guts", "Quick Feet", "Unnerve"],
    height = 1.8,
    weight = 125.8
)

Slugma = Pokemon(
    ID = 218,
    name = "Slugma",
    types = ["Fire"],
    description = "Body made of magma. Loses heat quickly outside of lava.",
    stats = {"HP": 40, "Attack": 40, "Defense": 40, "Special Attack": 70, "Special Defense": 40, "Speed": 20},
    abilities = ["Magma Armor", "Flame Body"],
    height = 0.7,
    weight = 35.0,
    evolutions = {"next": "Magcargo", "method": "Level 38"}
)

Magcargo = Pokemon(
    ID = 219,
    name = "Magcargo",
    types = ["Fire", "Rock"],
    description = "Hard shell protects it. Body temperature is extremely high.",
    stats = {"HP": 60, "Attack": 50, "Defense": 120, "Special Attack": 90, "Special Defense": 80, "Speed": 30},
    abilities = ["Magma Armor", "Flame Body"],
    height = 0.8,
    weight = 55.0
)

Swinub = Pokemon(
    ID = 220,
    name = "Swinub",
    types = ["Ice", "Ground"],
    description = "Small and furry. Roots around in the dirt for food.",
    stats = {"HP": 50, "Attack": 50, "Defense": 40, "Special Attack": 30, "Special Defense": 30, "Speed": 50},
    abilities = ["Oblivious", "Snow Cloak", "Thick Fat"],
    height = 0.4,
    weight = 6.5,
    evolutions = {"next": "Piloswine", "method": "Level 33"}
)

Piloswine = Pokemon(
    ID = 221,
    name = "Piloswine",
    types = ["Ice", "Ground"],
    description = "Covered in thick fur.",
    stats = {"HP": 100, "Attack": 100, "Defense": 80, "Special Attack": 60, "Special Defense": 60, "Speed": 50},
    abilities = ["Oblivious", "Snow Cloak", "Thick Fat"],
    height = 1.1,
    weight = 55.8,
    evolutions = {"next": "Mamoswine", "method": "Level up knowing Ancient Power"}
)

Corsola = Pokemon(
    ID = 222,
    name = "Corsola",
    types = ["Water", "Rock"],
    description = "Branches can regrow if broken. Lives in shallow seas.",
    stats = {"HP": 65, "Attack": 55, "Defense": 95, "Special Attack": 65, "Special Defense": 95, "Speed": 35},
    abilities = ["Hustle", "Natural Cure", "Regenerator"],
    height = 0.6,
    weight = 5.0
)

Remoraid = Pokemon(
    ID = 223,
    name = "Remoraid",
    types = ["Water"],
    description = "Shoots water bullets to catch prey. Agile swimmer.",
    stats = {"HP": 35, "Attack": 65, "Defense": 35, "Special Attack": 65, "Special Defense": 35, "Speed": 65},
    abilities = ["Hustle", "Sniper", "Moody"],
    height = 0.6,
    weight = 12.0,
    evolutions = {"next": "Octillery", "method": "Level 25"}
)

Octillery = Pokemon(
    ID = 224,
    name = "Octillery",
    types = ["Water"],
    description = "Shoots ink to escape enemies. Can expand and contract its body.",
    stats = {"HP": 75, "Attack": 105, "Defense": 75, "Special Attack": 105, "Special Defense": 75, "Speed": 45},
    abilities = ["Suction Cups", "Sniper", "Moody"],
    height = 0.9,
    weight = 28.5
)

Delibird = Pokemon(
    ID = 225,
    name = "Delibird",
    types = ["Ice", "Flying"],
    description = "Carries food in its sack. Often shares it with friends.",
    stats = {"HP": 45, "Attack": 55, "Defense": 45, "Special Attack": 65, "Special Defense": 45, "Speed": 75},
    abilities = ["Vital Spirit", "Hustle", "Insomnia"],
    height = 0.9,
    weight = 16.0
)


pokedex[random.randint(1, len(pokedex))].printSummary()
# Get kit, set it up, set VNC up, connect it to VNC, set up QT & connect it