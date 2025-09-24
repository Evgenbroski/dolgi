class Transport:
    def __init__(self, marka, model, god_vypuska):
        self.marka = marka
        self.model = model
        self.god_vypuska = god_vypuska

    def __str__(self):
        return f"{self.marka} {self.model}, {self.god_vypuska}"


class Avtomobil(Transport):
    def __init__(self, marka, model, god_vypuska, tip_kuzova):
        super().__init__(marka, model, god_vypuska)
        self.tip_kuzova = tip_kuzova

    def __str__(self):
        return f"{super().__str__()}, Тип кузова: {self.tip_kuzova}"


if __name__ == "__main__":
    transport = Transport("Toyota", "Camry", 2020)
    print(transport)

    avtomobil = Avtomobil("Honda", "Civic", 2021, "седан")
    print(avtomobil)
