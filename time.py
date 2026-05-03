import sys
def time_to_seconds(hours, minutes, seconds):
    return hours * 3600 + minutes * 60 + seconds

def main():
    user_input = input("\nEnter hours minutes seconds (0 for exit): ").strip()
        
    if user_input == '0':
        print("Exit")
        sys.exit(0)
        
    parts = user_input.split()
        
    if len(parts) != 3:
        print("Error: need 3 values (hours minutes seconds)")
        sys.exit(0)
        
    try:
        hours = int(parts[0])
        minutes = int(parts[1])
        seconds = int(parts[2])
            
        if hours < 0 or minutes < 0 or seconds < 0:
            print("Error: values cannot be negative")
            sys.exit(0)
            
        total = time_to_seconds(hours, minutes, seconds)
            
        print(f"\nTime: {hours}h {minutes}m {seconds}s")
        print(f"Total seconds: {total}")
            
    except ValueError:
        print("Error: invalid integers")

if __name__ == "__main__":
    main()