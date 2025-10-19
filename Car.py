class Car():
    """Создаем машину"""

    def __init__(self, model, YearOfRelease, EngineCapacity, Price, Mileage):
        """Инициализация атрибутов машины"""
        self.model = model
        self.YearOfRelease = YearOfRelease
        self.EngineCapacity = EngineCapacity
        self.Price = Price
        self.Mileage = Mileage
        self.Wheels = 4

    def descriptionCar(self):
        """"Получаем описание машины"""
        description = "Это " + self.model + ". Год выпукска=  " + str(self.YearOfRelease) + ". Объем двигателя= " + str(
            self.EngineCapacity) + \
                      ". Цена в $= " + str(self.Price) + '. Пробег=  ' + str(self.Mileage) + ". Кол-во колес=" + str(
            self.Wheels)
        print(description)

    def get_prise(self):
        """Получение значения цены"""
        print("Цена= " + str(self.Price))

    def upadate_prise(self,money):
        """Изменение веса человека"""
        self.Price = money

class HeavyCar(Car):
    """Создаем грузовик"""

    def __init__(self, model, YearOfRelease, EngineCapacity, Price, Mileage):
        """Инициализация атрибутов класса родителя"""
        super().__init__(model, YearOfRelease, EngineCapacity, Price, Mileage)
        self.Wheels = 8
        self.LoadCapacity  = 10000

    def get_LoadCapacity(self):
        """Получение значения цены"""
        print("Грузоподъемность= " + str(self.LoadCapacity))

    def upadate_LoadCapacity(self, kg):
        """Изменение веса человека"""
        self.LoadCapacity = kg

    def description_HeavyCar(self):
        """Переопределение метода родителя описания машины"""
        description = ("Это " + self.model + ". Год выпукска=  " + str(self.YearOfRelease) + ". Объем двигателя= " + str(
            self.EngineCapacity) + \
                      ". Цена в $= " + str(self.Price) + '. Пробег=  ' + str(self.Mileage) + ". Кол-во колес=" + str(
            self.Wheels) + ". Грузоподъемность =" + str(self.LoadCapacity))
        return description


car1 = Car('Lexus', 1993, 1.5, 100000, 15000)
Truck = HeavyCar('Камаз', 1998, 4, 15000, 5000)

car1.descriptionCar()
car1.get_prise()
car1.upadate_prise(20999)
car1.get_prise()

print(Truck.description_HeavyCar())
Truck.get_LoadCapacity()
Truck.upadate_LoadCapacity(15000)
print(Truck.description_HeavyCar())
Truck.get_LoadCapacity()
