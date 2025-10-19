from base_person import Person, Warrior
from base_person import *



man = Person("Person", 30, 18)
man.description_person()


warrioir = Warrior("warrioir", 32, 200)
warrioir.upadate_weight(170)
# warrioir.description_person()
print('Новый воин ' + warrioir.description_person())
warrioir.get_rage()