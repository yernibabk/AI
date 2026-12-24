from asyncio import sleep

from Zombie import *
from Ogre import *
from Enemy import *


#Polymorphism allows us to use a single interface to represent different underlying forms (data types). 
# In this example, we have a function battle that takes an Enemy object as an argument. 
# Both Zombie and Ogre are subclasses of Enemy, so we can pass instances of these subclasses to the battle function. 
# The battle function calls the talk method on the Enemy object, which will invoke the appropriate talk method for the specific subclass (Zombie or Ogre) that was passed in.
# def battle(e: Enemy):
#     e.talk()



# zombie = Zombie(10, 1)
# ogre = Ogre(20, 2)

# battle(zombie)
# battle(ogre)


# print(f'{zombie.get_type_of_enemy()} has {zombie.health_points} health points.')
# print(f'{ogre.get_type_of_enemy()} has {ogre.health_points} health points.')    

# zombie.talk()
# ogre.talk()

def battle(e1: Enemy, e2: Enemy):
    e1.talk()
    e2.talk()

    while e1.health_points > 0 and e2.health_points > 0:
        print('-------')
        e1.special_attack()
        e2.special_attack() 
        print(f'{e1.get_type_of_enemy()} has {e1.health_points} health points.')
        print(f'{e2.get_type_of_enemy()} has {e2.health_points} health points.')    
        e2.attack()
        e1.health_points -= e2.attack_damage
        e1.attack()
        e2.health_points -= e1.attack_damage  
        print('-------')

        if e1.health_points > 0:
            print(f'{e1.get_type_of_enemy()} wins!')
        else:
            print(f'{e2.get_type_of_enemy()} wins!')    

            

zombie = Zombie(10, 1)
ogre = Ogre(20, 2)

battle(zombie, ogre)