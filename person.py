class Person():

    """Person Model"""

    def __init__(self, name, age):
        """Инициализация атрибитов"""
        self.name = name
        self.age = age
        print("Человек создан")


    def sing(self):
        """Просим спеть"""
        print(self.name + ' поёт')

    def dance(self):
        """Просим станцевать"""
        print(self.name + ' танцует')

man = Person("Alex", 39)
women = Person("Настя", 25)

man.dance()
women.dance()