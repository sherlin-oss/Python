def add_task(filename):
    task = input("Enter new task: ")

    with open(filename, 'a') as file:
        file.write(f"{task}\n")

    print("Task added successfully")


def view_tasks(filename):
    with open(filename, 'r') as file:
        tasks = file.readlines()

    if tasks:
        print("\nTasks:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task.strip()}")
    else:
        print("No task available")


def remove_task(filename):
    view_tasks(filename)

    task_no = int(input("Enter task number to remove: "))

    with open(filename, 'r') as file:
        tasks = file.readlines()

    with open(filename, 'w') as file:
        for i, task in enumerate(tasks, start=1):
            if i != task_no:
                file.write(task)

    print("Task removed successfully")


filename = "to_do_list.txt"

while True:
    choice = input(
        "\n1. Add task"
        "\n2. View task"
        "\n3. Remove task"
        "\n4. Exit"
        "\nEnter the option: "
    )

    if choice == "1":
        add_task(filename)

    elif choice == "2":
        view_tasks(filename)

    elif choice == "3":
        remove_task(filename)

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid option")