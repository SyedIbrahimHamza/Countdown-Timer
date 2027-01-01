while True:
    print("Countdown Timer")
    print("1. Start Timer")
    print("2. Set Timer")
    print("3. stop Timer")
    print("4. Exit")
    choice = input("Enter your choice (1/2/3/4): ")
    while choice not in ['1', '2', '3', '4']:
        print("Invalid choice. Please try again.")
        choice = input("Enter your choice again (1/2/3/4): ")
    if choice == "1":
        print("Starting Countdown Timer...")
    elif choice == "2":
        print("Set Timer selected.")
        minutes = int(input("Enter minutes: "))
        seconds = int(input("Enter seconds: "))
        print(f"Timer set: {minutes}:{seconds:02d}")
    elif choice == "3":
        print("Stopping Countdown Timer...")
    elif choice == "4":
        print("Exiting...")
        break
