tasks = []

<<<<<<< HEAD
def delete_task(index):
    if 0 <= index < len(tasks):
        removed = tasks.pop(index)
        print(f"Deleted: {removed}")
=======
def add_task(task):
    tasks.append(task)
    print(f"Added: {task}")
>>>>>>> 2af8905be76a7fa7f1fb7b9605a57b0397519aec

def main():
    print("To-Do List Manager")

if __name__ == "__main__":
    main()
