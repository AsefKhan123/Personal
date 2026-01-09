class Pokemon:

    def __init__(self, ID, name, types, description, stats, abilities, height, weight, evolutions = None):
        
        self.ID = ID
        self.name = name
        self.types = types
        self.description = description
        self.stats = stats
        self.abilities = abilities
        self.height = height
        self.weight = weight
        self.evolutions = evolutions or {}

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
            print(f"{self.evolutions['next']} by {self.evolutions['method']}")

        # Branched evolutions
        elif isinstance(self.evolutions, list):
            for evo in self.evolutions:
                print(f"{evo['next']} by {evo['method']}")
        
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

Nidoran_Female.printSummary()