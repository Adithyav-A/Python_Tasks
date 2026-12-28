tasks=[]
while True:
    print("---To Do List----")
    print("1.Add Task")
    print("2.View task")
    print("3.Delete Task")
    print("4.Exit")
    choice=input("Enter your choice:")
    if choice == "1":
        task=input("Enter your task:")
        tasks.append(task)
        print("Task added successfully")
    elif choice == "2":
        print("\n Your Tasks are:")
        for task in tasks:
            print(task)
    elif choice == "3":
        task=input("Enter the task to delete:")
        if task in tasks:
            tasks.remove(task)
            print("Task Deleted")
        else:
            print("Task not found")
    elif choice == "4":
        print("Exiting from the program!")
        break
    else:
        print("Invalid choice!") 
