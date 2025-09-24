class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species
    def info(self):
        return f"Имя: {self.name}, Вид: {self.species}"

if __name__ == "__main__":
    animal1 = Animal("Лев", "Млекопитающее")
    animal2 = Animal("Аист", "Птица")

    print(animal1.info())
    print(animal2.info())
