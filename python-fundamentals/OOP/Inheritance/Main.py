from Zombie import *
from Ogre import *


zombie = Zombie(10, 1)
ogre = Ogre(20, 2)

print(f'{zombie.get_type_of_enemy()} has {zombie.health_points} health points.')
print(f'{ogre.get_type_of_enemy()} has {ogre.health_points} health points.')    

zombie.talk()
ogre.talk()
