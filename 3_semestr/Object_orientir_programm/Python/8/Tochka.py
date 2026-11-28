class Point2D:
    def __init__(self, x = 0, y = 0):
        self.x = x
        self.y = y

    def set_x(self, value):
        self.x = value

    def set_y(self, value):
        self.y = value

    def get_x(self):
        return self.x

    def get_y(self):
        return self.y

    def __str__(self):
        return "Point2d(" + str(self.x) + ", " + str(self.y) + ")"

    def __add__(self, other):
        return Point2D(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Point2D(self.x - other.x, self.y - other.y)

    def __mul__(self, other):
        return Point2D(self.x * other.x, self.y * other.y)

    def __gt__(self, other):
        return (((self.x **2 + self.y **2)**0.5) > ((other.x **2 + other.y **2)**0.5))

    def __lt__(self, other):
        return (((self.x **2 + self.y **2)**0.5) < ((other.x **2 + other.y **2)**0.5))

    def __ge__(self, other):
        return (((self.x **2 + self.y **2)**0.5) >= ((other.x **2 + other.y **2)**0.5))

    def __le__(self, other):
        return (((self.x **2 + self.y **2)**0.5) <= ((other.x **2 + other.y **2)**0.5))

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __ne__(self, other):
        return self.x != other.x and self.y != other.y