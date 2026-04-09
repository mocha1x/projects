import sys
from shapecalc.shapes import *

if __name__ == "__main__":

    while True:
        choose = input("Choose a shape (Circle, Rectangle, Triangle, Trapezoid)\nOr type 'quit' to exit the program: ").lower()

        if choose == "circle":
            try:
                print("Circle:")
                r = int(input("Input radius > "))
                circle = Circle(r)
                print(f"A circle with radius {circle.radius} has an area of {circle.area()}")
                print("")
            except ValueError as e: # exception handling
                print(f"\nError: {e}\n")

        elif choose == "rectangle":
            try:
                print("Rectangle:")
                x = int(input("Enter x > "))
                y = int(input("Enter y > "))
                rectangle = Rectangle(x,y)
                print(f"A rectangle with x {rectangle.x} and y {rectangle.y} has an area of {rectangle.area()}")
            except ValueError as e:
                print(f"\nError: {e}\n")

        elif choose == "triangle":
            try:
                x = int(input("Enter base > "))
                y = int(input("Enter height > "))
                triangle = Triangle(x,y)
                print(f"A triangle with base {triangle.x} and height {triangle.y} has an area of {triangle.area()}")
            except ValueError as e:
                print(f"\nError: {e}\n")

        elif choose == "trapezoid":
            try:
                x = int(input("Enter x > "))
                y = int(input("Enter y > "))
                z = int(input("Enter z > "))
                trapezoid = Trapezoid(x,y,z)
                print(f"A trapezoid with x {trapezoid.x}, y {trapezoid.y}, and z {trapezoid.z} has an area of {trapezoid.area()}")
            except ValueError as e:
                print(f"\nError: {e}\n")

        elif choose == "quit":
            sys.exit()

        else:
            print("Invalid shape.")