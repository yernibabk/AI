from Enemy import *
import random

class Ogre(Enemy):
    
    def __init__(self, health, attack_power):
        super().__init__("Ogre", health, attack_power)

    def talk(self):
        print("I am an Ogre!")

        def special_attack(self):
            did_special_attack = random.random() < 0.2  # 20% chance for special attack
            if did_special_attack:
                self.health_points += 4
                print("Ogre regenerated 4HP!")
        