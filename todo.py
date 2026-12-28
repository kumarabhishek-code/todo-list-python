# To-Do List (Python) - Project with Abhi
# A simple command-line to-do list: add tasks, view tasks,
# mark tasks as done, and delete tasks.

tasks = []

def add_task(task):
    tasks.append({"task": task, "done": False})
    print(f"Added: {task}")

def view_tasks():
    if not tasks:
        print("No tasks yet.")
        return
    for i, item in enumerate(tasks, start=1):
        status = "Done" if item["done"] else "Pending"
        print(f"{i}. [{status}] {item['task']}")

def mark_done(number):
    if 1 <= number <= len(tasks):
        tasks[number - 1]["done"] = True
        print(f"Marked done: {tasks[number - 1]['task']}")
    else:
        print("Invalid task number.")

def delete_task(number):
    if 1 <= number <= len(tasks):
        removed = tasks.pop(number - 1)
        print(f"Deleted: {removed['task']}")
    else:
        print("Invalid task number.")

def main():
    print("=== To-Do List ===")
    while True:
        print("\n1. Add task  2. View tasks  3. Mark done  4. Delete task  5. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            add_task(input("Enter task: ").strip())
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            view_tasks()
            mark_done(int(input("Task number to mark done: ")))
        elif choice == "4":
            view_tasks()
            delete_task(int(input("Task number to delete: ")))
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Please choose 1 to 5.")

if __name__ == "__main__":
    main()
