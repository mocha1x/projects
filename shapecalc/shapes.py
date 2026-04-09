import math

# Classes
class Shape: # parent class
    def __init__(self, x, y):
        self.x = x
        self.y = y

class Circle(Shape): # child classes
    def __init__(self, x, y, radius):
        super().__init__(x, y)
        if radius <= 0: # value must be greater than 0
            raise ValueError("Radius must be greater than 0.")
        self.radius=radius
        # calculation for area
    def area(self):
        return math.pi*(self.radius**2)

class Rectangle(Shape):
    def __init__(self, x, y):
        if x <= 0 or y <= 0:
            raise ValueError("x and y must be greater than 0.")
        super().__init__(x, y)
    def area(self):
        return self.x*self.y

class Triangle(Shape):
    def __init__(self, x, y):
        if x <= 0 or y <= 0:
            raise ValueError("Base and height must be greater than 0.")
        super().__init__(x, y)
    def area(self):
        return (self.x*self.y)/2

class Trapezoid(Shape):
    def __init__(self, x, y, z):
        if x <= 0 or y <= 0 or z <= 0:
            raise ValueError("x, y, and z must be greater than 0.")
        super().__init__(x, y)
        self.z = z
    def area(self):
        return ((self.x+self.z)*self.y)/2