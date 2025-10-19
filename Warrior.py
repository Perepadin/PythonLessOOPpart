from base_person import Warrior


warrioir = Warrior("warrioir", 32, 200)
warrioir.upadate_weight(170)
# warrioir.description_person()
print('Новый воин ' + warrioir.description_person())
warrioir.get_rage()