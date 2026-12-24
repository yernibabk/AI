from Enemy import *

class Zombie(Enemy):
    def __init__(self, health, attack_power):
        super().__init__("Zombie", health, attack_power)

    def talk(self):
        print("Braaaains...")
