class Hero:
    def __init__(self, name, hp, attack):
        self.name = name
        self._hp = hp
        self.attack = attack

    @property
    def hp(self):
        return self._hp

    @hp.setter
    def hp(self, value):
        if value < 0:
            value = 0
        elif value > 100:
            value = 100
        self._hp = value


    def attack_enemy(self, enemy):
        enemy.hp -= self.attack
        print(f'{self.name} бьёт {enemy.name} на {self.attack}. У {enemy.name} осталось {enemy.hp} HP')

    def heal(self, amount):
        self.hp += amount


    def is_alive(self):
        return self.hp > 0



arthur = Hero("Артур", 100, 15)
merlin = Hero("Мерлин", 80, 25)

arthur.attack_enemy(merlin)     # 80 → 65
merlin.attack_enemy(arthur)     # 100 → 75

arthur.hp = 150                 # сеттер обрежет до 100
print(arthur.hp)                # 100

arthur.hp = -30                 # сеттер обрежет до 0
print(arthur.hp)                # 0
print(arthur.is_alive())        # False

arthur.heal(50)                 # 0 → 50
print(arthur.hp)                # 50
