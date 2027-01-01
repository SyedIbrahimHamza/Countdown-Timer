while True:
    print("Countdown Timer")
    print("1. Start Timer")
    print("2. Set Timer")
    print("3. Exit")
    choice = input("Enter your choice (1/2/3): ")
    while choice not in ['1', '2', '3']:
        print("Invalid choice. Please try again.")
        choice = input("Enter your choice again (1/2/3): ")
        if choice == "1":
            print("Starting Countdown Timer...")

