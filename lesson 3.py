class Hero:
    def __init__(self, name, hp, attack):
        self.name = name
        self.hp = hp
        self.attack = attack

    def attack_enemy(self, enemy):
        enemy.hp -= self.attack
        print(f'{self.name} бьёт {enemy.name} на {self.attack}. У {enemy.name} осталось {enemy.hp} HP')

    def heal(self, amount):
        self.hp += amount
        if self.hp <= 100:
            print(f"{self.name}, вылечился на {amount}, здоровье равно {self.hp}")

        else:
            self.hp = 100
            print(f"{self.name}, вылечился на {amount}, здоровье равно {self.hp}")


    def is_alive(self):
        return self.hp > 0



arthur = Hero("Артур", 100, 15)
merlin = Hero("Мерлин", 80, 25)

arthur.attack_enemy(merlin)     # 80 → 65
merlin.attack_enemy(arthur)     # 100 → 75
arthur.heal(50)                 # 75 → 100 (обрезалось, было бы 125)
arthur.heal(10)                 # остаётся 100
print(arthur.is_alive())        # True
print(merlin.is_alive())
