import sys
def celsius_to_fahrenheit(celsius):
    return celsius * 9/5 + 32

def main():
    try:
        user_input = input("\nEnter Celsius (0 for exit): ").strip()
            
        if user_input == '0':
            print("Exit")
            sys.exit(0)
            
        celsius = float(user_input)
        fahrenheit = celsius_to_fahrenheit(celsius)
            
        print(f"\nCelsius: {celsius}")
        print(f"Fahrenheit: {fahrenheit:.2f}")
            
    except ValueError:
        print("Error: invalid number")
        sys.exit(0)

if __name__ == "__main__":
    main()