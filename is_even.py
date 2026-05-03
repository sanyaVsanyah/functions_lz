import sys
def is_even(n):
    return n % 2 == 0

def main():
    try:
        user_input = input("\nEnter number (0 for exit): ").strip()
            
        if user_input == '0':
            print("Exit")
            sys.exit(0)
            
        n = int(user_input)
            
        if is_even(n):
            print(f"\nNumber: {n} is EVEN")
        else:
            print(f"\nNumber: {n} is ODD")
            
    except ValueError:
        print("Error: invalid integer")
        sys.exit(0)

if __name__ == "__main__":
    main()