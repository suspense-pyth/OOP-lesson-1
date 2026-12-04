class BankAccount:
    def __init__(self, balance = 0):
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError
        else:
            self._balance += amount
        return self._balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError
        elif amount > self._balance:
            raise ValueError("Недостаточно средств")
        else:
            self._balance -= amount
        return self._balance




acc = BankAccount()
acc.deposit(1000)
acc.withdraw(200)
print(acc.balance)     # 800

try:
    acc.balance = 999999  # ❌ AttributeError — сеттера нет
except AttributeError as e:
    print(f"✅ Ожидаемо: {e}")


try:
    acc.withdraw(10000)
except ValueError as bi:
    print(f"✅ Ожидаемо: {bi}")

try:
    acc.deposit(-50)
except ValueError as ni:
    print(f"✅ Ожидаемо ValueError")
# ❌ ValueError
