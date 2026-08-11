#----- Functions -----

tasks = []
exit = False

def interface():
    print("What would you like to do? (1-5)")
    print()
    print("1. View to do list")
    print("2. Add task")
    print("3. Complete task")
    print("4. Remove task")
    print("5. Exit")
    print()

def user_choice():
    choice = input()
    print()
    while choice.lower() not in ["1", "2", "3", "4", "5"]:
        print("Invalid choice. please input a digit 1-5:")
        choice = input()
        print()
    return choice

def add_task():
    choice = input("What task would you like to add: ")
    choice = choice.capitalize()
    tasks.append(choice)
    print(choice, "added to your to do list.")
    print()

def complete_task():
    choice = input("What task would you like to complete from your to do list: ")
    print()
    choice = choice.capitalize()
    if choice not in tasks:
        print(choice, "does not appear in your to do list and so cannot be completed.")
        print()
        return
    tasks.remove(choice)
    print(choice, "completed!")
    print()

def remove_task():
    choice = input("What task would you like to remove from your to do list: ")
    print()
    choice = choice.capitalize()
    if choice not in tasks:
        print(choice, "does not appear in your to do list and so cannot be removed.")
        print()
        return
    tasks.remove(choice)
    print(choice, "successfully removed.")
    print()

#----- Main Code -----

print()
print("Welcome to to do list.")
print()
while exit == False:
    interface()
    choice = user_choice()
    if choice == "1":
        print(tasks)
        print()
    elif choice == "2":
        add_task()
    elif choice == "3":
        complete_task()
    elif choice == "4":
        remove_task()
    else:
        exit = True
print("Thank you for using to do list.")
print()