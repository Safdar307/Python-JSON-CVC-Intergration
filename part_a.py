#  Part A – JSON
# > Create a Python dictionary containing student details (name, age, marks).
# > Write this data to a JSON file named students.json.
# > Read the data back and print only students with marks > 70.
# > Convert the JSON file content to a JSON string and print it.



import json

students = [
    {"name": "Safdar Ali", "age": 20, "marks": 85},
    {"name": "Ahmed", "age": 19, "marks": 65},
    {"name": "Atif", "age": 21, "marks": 92},
    {"name": "Sehar", "age": 22, "marks": 70}
]

try:
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)
    print("Data written to students.json successfully!")

    with open("students.json", "r") as file:
        data = json.load(file)

    print("\nStudents with marks > 70:")
    for student in data:
        if student["marks"] > 70:
            print(f"Name: {student['name']}, Marks: {student['marks']}")

    json_string = json.dumps(data, indent=4)
    print("\nJSON String Representation:")
    print(json_string)

except FileNotFoundError:
    print("Error: students.json file not found.")
except json.JSONDecodeError:
    print("Error: Failed to decode JSON data.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
