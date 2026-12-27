tasks = []

def delete_task(index):
    if 0 <= index < len(tasks):
        removed = tasks.pop(index)
        print(f"Deleted: {removed}")

def main():
    print("To-Do List Manager")

if __name__ == "__main__":
    main()
