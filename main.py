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

    def summary(self):
        print(f"#{self.ID} — {self.name}\n")
        print(f"Type(s): {"".join(self.types)}\n")
        print(f"Height: {self.height}m | Weight: {self.weight}kg\n")
        
        print("Abilities:")
        for x in self.abilities:
            print(x)
        print()
        
        print(f"Base Stats:")        
        for x in (self.stats):
            print(f"{x}: {self.stats[x]}")
        print()

        print(f"Evolutions:")
        print(f"{self.evolutions["next"]} by {self.evolutions["method"]}")
        print()

pikachu = Pokemon(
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

print(pikachu.summary())