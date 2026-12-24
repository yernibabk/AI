from Enemy import *

enemy1 =  Enemy("Zombie", 10, 1)

print(f'{enemy1.type_of_enemy} has {enemy1.health_points} '
      f'health points and can damage {enemy1.attack_damage} point.')

# enemy1.talk()
# enemy1.damage()
# enemy1.type_of_enemy = "Zombie"
# enemy1.walk_forward()

# print(enemy1.health_points)
# print(f'{enemy1.type_of_enemy} has {enemy1.health_points} '
#       f'health points and can damage {enemy1.attack_damage} point.')