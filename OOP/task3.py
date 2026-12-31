class Temperature:
    ABSOLUTE_ZERO = -273.15

    def __init__(self, celsius=0.0):
        self.celsius = celsius         

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < self.ABSOLUTE_ZERO:
            print(f"{value}°C is below absolute zero ({self.ABSOLUTE_ZERO}°C)")
        self._celsius = value

t = Temperature(25)
t.celsius = -203.15       
print(t.celsius) 