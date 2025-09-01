class Shapes:
    def __init__(self, length, width, height):
        self.length = length
        self.width = width
        self.height = height

class Rectangle(Shapes):
    def __init__(self, length, width, height):
        Shapes.__init__(self, length, width, height)
        self.length = length
        self.width = width
        self.height = length

    def CalculateArea(self, length, width, height):
        area = length * width

    def CalculatePerimeter(self, length, width, height):
        perimeter = length * width

class Square(Shapes):
    def __init__(self, length, width, height):
        Shapes.__init__(self, length, width, height)

    def CalculateArea(self, length):
        area = length * length

    def CalculatePerimeter(self, length,t):
        perimeter = 4 * length


Square(100, 100, 100)
Rectangle(240, 100, 400)