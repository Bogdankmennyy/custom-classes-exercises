"""
Create a class Dist object of which represent distances. The constructor takes a
value and a unit — 'mm' for millimeters, 'cm' for centimeters, 'm' for meters and
'km' for kilometers

def __init__(self, val = 0.0, unit = 'm'):
    # ... #

Overload appropriate operators so the following expressions are valid and do what's
expected (below D stands for an object of type Dist and n for a number, int or float):

• D1+D2 — the result should be a new object of type Dist corresponding to the
  sum of the distances represented by D1 and D2, in units of the first operand;
• D1-D2 — similarly, but for subtraction;
• D+n — n is interpreted as the value of a distance in meters;
• n+D — should be equivalent to D+n;
• D-n — as D+n but for subtraction;
• n-D — similarly;
• n*D and D*n — should return the object like D but with the value multiplied by n;
• D/n — should return the object like D but with the value divided by n.

Define also a method conv_to(unit) which modifies the object it was invoked on so it
represents the same distance but in different units; the method returns the modified
object (self). Also, implement appropriately the __repr__ method.
For example, the following program
"""
class Dist:
    _TO_METERS = {
        "mm": 0.001,
        "cm": 0.01,
        "m": 1.0,
        "km": 1000.0,
    }

    def __init__(self, val=0.0, unit="m"):
        if unit not in self._TO_METERS:
            raise ValueError("Unit must be one of: 'mm', 'cm', 'm', 'km'")
        self.val = float(val)
        self.unit = unit

    def _as_meters(self):
        return self.val * self._TO_METERS[self.unit]

    @classmethod
    def _from_meters(cls, meters, unit):
        return cls(meters / cls._TO_METERS[unit], unit)

    def conv_to(self, unit):
        if unit not in self._TO_METERS:
            raise ValueError("Unit must be one of: 'mm', 'cm', 'm', 'km'")
        meters = self._as_meters()
        self.val = meters / self._TO_METERS[unit]
        self.unit = unit
        return self

    def __add__(self, other):
        if isinstance(other, Dist):
            meters = self._as_meters() + other._as_meters()
            return Dist._from_meters(meters, self.unit)
        if isinstance(other, (int, float)):  # number interpreted as meters
            meters = self._as_meters() + float(other)
            return Dist._from_meters(meters, self.unit)
        return NotImplemented

    def __radd__(self, other):
        return self.__add__(other)

    def __sub__(self, other):
        if isinstance(other, Dist):
            meters = self._as_meters() - other._as_meters()
            return Dist._from_meters(meters, self.unit)
        if isinstance(other, (int, float)):  # number interpreted as meters
            meters = self._as_meters() - float(other)
            return Dist._from_meters(meters, self.unit)
        return NotImplemented

    def __rsub__(self, other):
        if isinstance(other, (int, float)):  # number interpreted as meters
            meters = float(other) - self._as_meters()
            return Dist._from_meters(meters, self.unit)
        return NotImplemented

    def __mul__(self, other):
        if isinstance(other, (int, float)):
            return Dist(self.val * float(other), self.unit)
        return NotImplemented

    def __rmul__(self, other):
        return self.__mul__(other)

    def __truediv__(self, other):
        if isinstance(other, (int, float)):
            return Dist(self.val / float(other), self.unit)
        return NotImplemented

    def __repr__(self):
        return f"{self.val:.3f} {self.unit}"

    __str__ = __repr__


"""
Write a class the constructor of which takes an iterable and a predicate. Objects
of this class should be iterable and, when iterated, return elements of the iterable
passed to the constructor, but only those meeting the predicate.
For example, the following program

class IterClass:
# ...
iterable = IterClass([1, 1, 3, 4, 4, 5, 5, 6, 7, 8],
                     lambda x: x%2 != 0)
for k in iterable:
    print(str(k), end=" ")
print()

should print

1 1 3 5 5 7
"""
class IterClass:
    def __init__(self, iterable, predicate):
        self._iterable = iterable
        self._predicate = predicate

    def __iter__(self):
        for item in self._iterable:
            if self._predicate(item):
                yield item



if __name__ == "__main__":
    cm5 = Dist(5, "cm")
    cm155 = cm5 + 1.5
    cm200 = cm155 + Dist(450, "mm")
    cm120 = cm200 - 0.8
    cm320 = 2 + cm120
    cm220 = (cm320 - Dist(1)).conv_to("mm")
    cm80 = (3.0 - cm220).conv_to("cm")
    tot = ((5 * cm80 + 2) / 3).conv_to("km") * 500

    print(cm5, "\t", cm155, "\t", cm200, "\t", cm120)
    print(cm320, "\t", cm220, "\t", cm80, "\t", tot)

    iterable = IterClass([1, 1, 3, 4, 4, 5, 5, 6, 7, 8], lambda x: x % 2 != 0)
    for k in iterable:
        print(str(k), end=" ")
    print()
