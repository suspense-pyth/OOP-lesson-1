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

    def __repr__(self):
        return f"Hero(name={self.name!r}, hp={self._hp})"

    def __str__(self):
        return f"{self.name}: {self._hp} HP"

    def __eq__(self, other):
        if not isinstance(other, Hero):
            return NotImplemented
        return self.name == other.name and self._hp == other._hp




arthur = Hero("Артур", 100, 15)
merlin = Hero("Мерлин", 80, 25)

print(arthur)              # Артур: 100 HP
print(repr(arthur))        # Hero(name='Артур', hp=100)
print([arthur, merlin])    # [Hero(name='Артур', hp=100), Hero(name='Мерлин', hp=80)]
print(f"Герой: {arthur}")  # Герой: Артур: 100 HP
