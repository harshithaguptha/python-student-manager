import json
import os

FILE_NAME = "students.json"

def load_data():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        return json.load(file)

def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

def add_student():
    name = input("Enter student name: ")
    score = float(input("Enter student score: "))

    data = load_data()
    data.append({"name": name, "score": score})
    save_data(data)

    print("Student added successfully!")

def view_students():
    data = load_data()
    if not data:
        print("No student data available.")
        return

    print("\n--- Student Records ---")
    for student in data:
        print(f"Name: {student['name']}, Score: {student['score']}")

def calculate_average():
    data = load_data()
    if not data:
        print("No student data to calculate.")
        return

    avg = sum(student['score'] for student in data) / len(data)
    print(f"\nAverage Score: {avg:.2f}")

def main():
    while True:
        print("\n=== Student Score Management ===")
        print("1. Add Student")
        print("2. View Students")
        print("3. Calculate Average Score")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            calculate_average()
        elif choice == "4":
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
