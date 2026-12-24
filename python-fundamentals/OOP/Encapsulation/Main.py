from Enemy import *

zombie = Enemy("Zombie", 10, 1)
print(f'{zombie.get_type_of_enemy()} has {zombie.health_points} '
      f'health points and can damage {zombie.attack_damage} point.')