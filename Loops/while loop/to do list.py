tasks = []
while True:
    print("\n1.Add Task")
    print("2. view Tasks")
    print("3. Exit")
    choice = input("Enter choice:")
    if choice == "1":
        task = input("Enter tasks:")
        tasks.append(task)
    elif choice == "2":
        print("Your Tasks:")
        for t in tasks:
            print("-", t)
    elif choice == "3":
        break
    else:
        print("Invalid choice")