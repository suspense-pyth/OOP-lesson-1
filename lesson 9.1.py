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

class Mage(Hero):
    def __init__(self, name, hp, attack, mana):
        super().__init__(name, hp, attack)
        self.mana = mana

    def __str__(self):
        hog = super().__str__()
        return f"Маг {hog}, Мана {self.mana}"

    def cast_spell(self, spell_name, mana_cost):
        if self.mana >= mana_cost:
            self.mana -= mana_cost
            print(f"{self.name} колдует {spell_name}! Осталось маны:{self.mana}")

        else:
            print("Недостаточно маны!")

arthur = Hero("Артур", 100, 15)
w = Warrior("Ланселот", 120, 20, 30)

m = Mage("Мерлин", 80, 10, 150)
print(m)                       # Маг Мерлин: 80 HP, мана 150
m.cast_spell("Огненный шар", 50)   # Мерлин колдует Огненный шар! Осталось маны: 100
m.cast_spell("Метеор", 200)        # Недостаточно маны!

print(arthur.is_alive())   # True — метод Hero
print(w.is_alive())        # True — унаследован
print(m.is_alive())        # True — унаследован