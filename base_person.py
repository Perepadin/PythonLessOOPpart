class Person():
    """Создаем человека"""

    def __init__(self, name, age, height):
        """Инициализация атрибутов человека"""
        self.name = name
        self.age = age
        self.height = height
        self.weight = 100

    def description_person(self):
        """Получение описания человека"""
        description = (self.name + " " + str(self.age) + " " + str(self.height) + " " + str(self.weight))
        print(description)

    def get_weight(self):
        """Получение веса человека"""
        print("Вес человека: " + str(self.weight))

    def upadate_weight(self,kg):
        """Изменение веса человека"""
        self.weight = kg

class Warrior(Person):
    """Создаем класс воина"""

    def __init__(self, name, age, height):
        """Инициализация атрибутов класса родителя"""
        super().__init__(name, age, height)
        self.rage = 100
    def get_rage(self):
        """Получение значения ярости"""
        print("Ярость= " + str(self.rage))
    def description_person(self):
        """Переопределение метода родителя описания человека"""
        description = (self.name + " " + str(self.age) + " " + "Ярость = " + str(self.rage))
        return description


