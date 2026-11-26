class ECC:
    def __init__(self) -> None:
        pass

    def __str__(self) -> str:
        return f"Elliptic curve system of type y**2 = x**3 + {self.a}*x + {self.b}"

    def gen_point(self, x: int = 0, y: int = 0):
        assert isinstance(x, int)
        assert isinstance(y, int)
        return self.Point(self, x, y)

    @property
    def p(self):
        return self.p

    @property
    def a(self):
        return self.a

    @property
    def b(self):
        return self.b

    @property
    def G(self):
        return self.G

    @property
    def n(self):
        return self.n

    @property
    def h(self):
        return self.h

    class Point:
        def __init__(self, ecc: "ECC", x: int = 0, y: int = 0) -> None:
            self.ecc = ecc
            self.x = x
            self.y = y

        def __eq__(self, p2) -> bool:
            if not isinstance(p2, ECC.Point):
                return False
            return (self.x == p2.x) and (self.y == p2.y)

        def __add__(self, p2: "ECC.Point"):
            assert isinstance(p2, ECC.Point)
            s = (pow((self.x - p2.x), -1, self.ecc.p) * (self.y - p2.y)) % self.ecc.p
            new_x = (s**2 - self.x - p2.x) % self.ecc.p
            new_y = s * (self.x - new_x) - self.y
            return ECC.Point(self.ecc, new_x, new_y)

        def __rmul__(self, scalar):
            assert isinstance(scalar, int)

        @property
        def x(self):
            return self.x % self.ecc.p

        @x.setter
        def x(self, val: int):
            assert isinstance(val, int)
            self.x = val % self.ecc.p

        @property
        def y(self):
            return self.y % self.ecc.p

        @y.setter
        def y(self, val: int):
            assert isinstance(val, int)
            self.y = val % self.ecc.p
