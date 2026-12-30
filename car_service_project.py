class Car:
    def __init__(self, brand, model, year, mileage):
        self.brand = brand
        self.model = model
        self.year = year
        self.mileage = mileage
        self.service_history = []

    def add_service(self, km):
        if len(self.service_history) == 0 or km > self.service_history[-1]:
            self.service_history.append(km)
        else:
            print("Error: mileage must be greater than the last service")

    def needs_service(self):
        if len(self.service_history) == 0:
            return True
        return self.mileage - self.service_history[-1] > 10000

    def __str__(self):
        return f"Brand: {self.brand}, Model: {self.model}, Year: {self.year}, Mileage: {self.mileage}"

    def __eq__(self, other):
        return self.brand == other.brand and self.model == other.model


def main():
    car1 = Car("Toyota", "Corolla", 2018, 75000)
    car2 = Car("Kia", "Cerato", 2021, 42000)

    car1.add_service(40000)
    car1.add_service(55000)
    car1.add_service(50000)

    car2.add_service(20000)
    car2.add_service(35000)

    print(car1)
    print(car2)

    print("car1 == car2:", car1 == car2)

    print("car1 needs service:", car1.needs_service())
    print("car2 needs service:", car2.needs_service())


if __name__ == "__main__":
    main()
