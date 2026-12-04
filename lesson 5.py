class Temperature:
    def __init__(self, celsius = 0 ):
        self._celsius = celsius



    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, temp):
        if temp < -273.15:
            temp = -273.15

        self._celsius = temp

    @property
    def fahrenheit(self):
        return round(self._celsius * 9/5 + 32, 2)

t = Temperature()
t.celsius = 25
print(t.celsius)       # 25
print(t.fahrenheit)    # 77.0

t.celsius = -300       # обрежет до -273.15
print(t.celsius)       # -273.15
print(t.fahrenheit)    # -459.67

try:
    t.fahrenheit = 100
except AttributeError as e:
    print(f"✅ Ожидаемо: {e}")