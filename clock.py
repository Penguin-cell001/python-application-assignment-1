import time
import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def show_current_time():
    print("\n=== CURRENT TIME ===")
    print("Press Ctrl+C to go back to menu\n")
    
    try:
        while True:
            current_time = time.strftime("%H:%M:%S")
            current_date = time.strftime("%d-%m-%Y")
            
            print(f"\rDate: {current_date}  |  Time: {current_time}", end='')
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n")

def timer():
    print("\n=== TIMER ===")
    
    minutes = int(input("Enter minutes: "))
    seconds = int(input("Enter seconds: "))
    
    total_seconds = (minutes * 60) + seconds
    
    print(f"\nTimer started for {minutes}m {seconds}s")
    print("Press Ctrl+C to cancel\n")
    
    try:
        while total_seconds > 0:
            mins = total_seconds // 60
            secs = total_seconds % 60
            
            print(f"\rTime Left: {mins:02d}:{secs:02d}", end='')
            time.sleep(1)
            total_seconds -= 1
        
        print("\n\n🔔 TIME'S UP! 🔔\n")
        input("Press Enter to continue...")
        
    except KeyboardInterrupt:
        print("\n\nTimer cancelled!\n")
        input("Press Enter to continue...")

def stopwatch():
    print("\n=== STOPWATCH ===")
    print("Press Enter to start...")
    input()
    
    print("Stopwatch started! Press Ctrl+C to stop\n")
    
    elapsed_seconds = 0
    
    try:
        while True:
            hours = elapsed_seconds // 3600
            minutes = (elapsed_seconds % 3600) // 60
            seconds = elapsed_seconds % 60
            
            print(f"\r{hours:02d}:{minutes:02d}:{seconds:02d}", end='')
            time.sleep(1)
            elapsed_seconds += 1
            
    except KeyboardInterrupt:
        print("\n\nStopwatch stopped!\n")
        input("Press Enter to continue...")

def main():
    while True:
        clear_screen()
        
        print("=" * 40)
        print("      SIMPLE CLOCK APP")
        print("=" * 40)
        print("\n1. Show Current Time")
        print("2. Timer (Countdown)")
        print("3. Stopwatch")
        print("4. Exit")
        print("\n" + "=" * 40)
        
        choice = input("\nEnter your choice (1-4): ")
        
        if choice == '1':
            show_current_time()
        elif choice == '2':
            timer()
        elif choice == '3':
            stopwatch()
        elif choice == '4':
            print("\nThank you for using Clock App! Goodbye!\n")
            break
        else:
            print("\nInvalid choice! Please enter 1, 2, 3, or 4")
            input("Press Enter to continue...")

if __name__ == "__main__":
    main()
