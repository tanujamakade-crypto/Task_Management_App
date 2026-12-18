def task():
    task =[] #empty list
    print("------WELCOME TO THE TASK MANAGEMENT APP-----")

    total_tasks=int(input("Enter how many tasks you want to add=")) #5
    for i in range(1,total_tasks+1):
        task_name=input(f"Enter the task{i}")#enter task 3=
        task.append(task_name)

    print(f"Todays tasks are\n{task}")
    while True:
        operation=int(input("Enter 1-Add\n2-Update\n3-Delete\n4-View\n5-Exit/Stop/"))
        if operation==1:
            add=input("Enter the task you want to add=")
            task.append(add)
            print(f"task {add} has been added  successfully....")

        elif operation==2:
            Updated_val=input("Enter the task you want to update=")
            if Updated_val in task:
                up=input("Enter the new task=")
                ind=task.index(Updated_val)#2
                task[ind]=up
                print(f"Update task{up}")
            else:
                print("Task is not found !")

        elif operation==3:
            Delete_val=input("Enter which task you want to delete=")
            if Delete_val in task:
                ind=task.index(Delete_val)
                del task[ind]
                print(f"task {Delete_val} has been deleted successfully....")
            else:
                print("Task is not found !")
                
        elif operation==4:
            print(f"Total task={task}")

        elif operation==5:
            print("Clossing the programm....")
            break

        else:
            print("Invalid Input")

task()
