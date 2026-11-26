class ECC:
    class Point:
        def __init__(self) -> None:
            self.x = 0
            self.y = 0

        def __add__(self, p2):
            assert isinstance(p2, ECC.Point)

        def __rmul__(self, scalar):
            assert isinstance(scalar, int)
