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

    def __str__(self):
        return f"{self.name}: {self._hp} HP"


class Warrior(Hero):
    def  __init__(self, name, hp, attack, strength):
        super().__init__(name, hp, attack)
        self.strength = strength

    def __str__(self):
        base = super().__str__()
        return f"Воин {base}, сила {self.strength}"

    @Hero.hp.setter
    def hp(self, value):
        if value < 0:
            value = 0
        elif value > 120:
            value = 120
        self._hp = value



arthur = Hero("Артур", 100, 15)
w = Warrior("Ланселот", 120, 20, 30)

print(arthur)          # Артур: 100 HP
print(w)               # Воин Ланселот: 120 HP, сила 30

w.heal(10)             # унаследовано от Hero → работает
print(w)               # Воин Ланселот: 120 HP, сила 30  (обрезалось до 100? нет, hp=120 — сеттер обрежет!)
