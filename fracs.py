
from math import gcd

class Frac:

    def __init__(self, x=0, y=1):
        if isinstance(x, float) and y == 1:
            
            x, y = x.as_integer_ratio()

        if isinstance(y, float):
            raise ValueError("Mianownik nie może być float.")

        if y == 0:
            raise ValueError("Mianownik nie może być zerem.")

        
        if y < 0:
            x = -x
            y = -y

    
        g = gcd(x, y)
        self.x = x // g
        self.y = y // g

    def __str__(self):
        return f"{self.x}/{self.y}" if self.y != 1 else f"{self.x}"

    def __repr__(self):
        return f"Frac({self.x}, {self.y})"

    
    def _to_frac(self, other):
        if isinstance(other, Frac):
            return other
        elif isinstance(other, int):
            return Frac(other)
        elif isinstance(other, float):
            num, den = other.as_integer_ratio()
            return Frac(num, den)
        else:
            raise ValueError(f"Nieobsługiwany typ: {type(other)}")

    
    def __eq__(self, other):
        other = self._to_frac(other)
        return self.x == other.x and self.y == other.y

    def __ne__(self, other):
        return not self == other

    def __lt__(self, other):
        other = self._to_frac(other)
        return self.x * other.y < other.x * self.y

    def __le__(self, other):
        other = self._to_frac(other)
        return self.x * other.y <= other.x * self.y

    
    def __add__(self, other):
        other = self._to_frac(other)
        return Frac(self.x * other.y + other.x * self.y,
                    self.y * other.y)

    __radd__ = __add__

    
    def __sub__(self, other):
        other = self._to_frac(other)
        return Frac(self.x * other.y - other.x * self.y,
                    self.y * other.y)

    def __rsub__(self, other):
        other = self._to_frac(other)
        return other - self

    
    def __mul__(self, other):
        other = self._to_frac(other)
        return Frac(self.x * other.x, self.y * other.y)

    __rmul__ = __mul__

    
    def __truediv__(self, other):
        other = self._to_frac(other)
        if other.x == 0:
            raise ValueError("Dzielenie przez zero.")
        return Frac(self.x * other.y, self.y * other.x)

    def __rtruediv__(self, other):
        other = self._to_frac(other)
        return other / self

    
    def __neg__(self):
        return Frac(-self.x, self.y)

    def __invert__(self):
        if self.x == 0:
            raise ValueError("Ułamek 0 nie ma odwrotności.")
        return Frac(self.y, self.x)

    def __float__(self):
        return self.x / self.y


    def __hash__(self):
        return hash(float(self))
