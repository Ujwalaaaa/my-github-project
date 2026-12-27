tasks = []

def view_tasks():
    if not tasks:
        print("No tasks.")
    for i, t in enumerate(tasks, 1):
        print(f"{i}. {t}")

def main():
    print("To-Do List Manager")

if __name__ == "__main__":
    main()
