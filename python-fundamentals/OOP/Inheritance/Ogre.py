from Enemy import *

class Ogre(Enemy):
    
    def __init__(self, health, attack_power):
        super().__init__("Ogre", health, attack_power)

    def talk(self):
        print("I am an Ogre!")
        