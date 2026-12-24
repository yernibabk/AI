class Enemy:
    type_of_enemy: str
    health_points: int = 10
    attack_damage: int = 1

    def __init__(self):
        print('New enemy has been created')

    def __init__(self, type_of_enemy: str, health_points: int = 10, attack_damage: int = 1):
        self.type_of_enemy = type_of_enemy
        self.health_points = health_points
        self.attack_damage = attack_damage
        print('New enemy has been created with parameters')

    def talk(self):
        print("I am an enemy ")

    def damage(self):
        print(f'I can damage {self.attack_damage} point.')

    def walk_forward(self):
        print(f'{self.type_of_enemy} is walking forward.')