task_list = []

while True:
    print("\nTodo List Menu:")
    print("1. View Task")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Enter your choice (1/2/3/4): ").strip()

    if choice == "1":
        if not task_list:
            print("Task list is empty.")
        else:
            print("\nCurrent Tasks:")
            for i, task in enumerate(task_list, 1):
                print(f"{i}. {task}")

    elif choice == "2":
        new_task = input("Enter new task: ").strip()
        task_list.append(new_task)
        print(f"Task added: {new_task}")

    elif choice == "3":
        if not task_list:
            print("Task list is empty.")
        else:
            print("\nCurrent Tasks:")
            for i, task in enumerate(task_list, 1):
                print(f"{i}. {task}")

            remove_name = input(
                "Enter the task to remove: ").strip()

            if remove_name in task_list:
                task_list.remove(remove_name)
                print("Task removed.")
            else:
                print("Task not found.")

    elif choice == "4":
        print("Exiting program...")
        break

    else:
        print("Invalid input! Choose 1, 2, 3 or 4.")
