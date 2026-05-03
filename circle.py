import math
import sys

def calculate_area(radius):
    return math.pi * radius ** 2

def calculate_circumference(radius):
    return 2 * math.pi * radius

def main():
    try:
        user_input = input("\nEnter radius (0 for exit): ").strip()
        if user_input == '0':
            print("Exit")
            sys.exit(0)
            
        radius = float(user_input)
            
        if radius <= 0:
            print("Error: radius must be > 0")
            sys.exit(0)
            
        area = calculate_area(radius)
        circumference = calculate_circumference(radius)
            
        print(f"\nRadius: {radius}")
        print(f"Area: {area:.2f}")
        print(f"Circumference: {circumference:.2f}")
            
    except ValueError:
        print("Error: invalid number")
        sys.exit(0)

if __name__ == "__main__":
    main()