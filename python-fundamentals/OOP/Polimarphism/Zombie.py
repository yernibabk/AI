from Enemy import *
import random

class Zombie(Enemy):
    def __init__(self, health, attack_power):
        super().__init__("Zombie", health, attack_power)

    def talk(self):
        print("Braaaains...")

    def special_attack(self):
        did_special_attack = random.random() < 0.5  # 50% chance for special attack
        if did_special_attack:
            self.health_points += 2
            print("Zombie regenerated 2HP!")
            
            
