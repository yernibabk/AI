class Enemy:
    def __init__(self, type_of_enemy, health, attack_power):
        self.__type_of_enemy = type_of_enemy
        self.health_points = health
        self.attack_damage = attack_power

    def get_type_of_enemy(self):
        return self.__type_of_enemy

    def special_attack(self):
        print('Enemy has no special attack.')

    def attack(self):
        print(f'{self.get_type_of_enemy()} attacks for {self.attack_damage} damage.')   
        