# CSV Marks Analyser

import csv

def csv_open(file_name):
    try:
        with open(file_name, encoding = "utf-8") as f:
            return f.read().strip().splitlines()
    except FileNotFoundError:
        return None

# Accepting a filename from user input
file = str(input("Enter the file name: "))

# Extracting the file contents
file_content = csv_open(file)
if file_content is None:
    print("Error: File not found.")
else:
    # Creating a CSV reader object
    csv_reader = csv.DictReader(file_content)

    # Extracting the name and marks of each student
    student_data = {}
    for row in csv_reader:
        try:
            student_data[row["name"]] = float(row["marks"])
        except (KeyError, TypeError, ValueError):
            print("Skipping invalid row:", row)

    if not student_data:
        print("No valid data found.")
    else:
        average = sum(student_data.values()) / len(student_data)
        highest = max(student_data, key=student_data.get)
        lowest = min(student_data, key=student_data.get)

        # Printing the values
        print(f"Average: {average:.2f}")
        print(f"Highest: {highest} ({student_data[highest]})")
        print(f"Lowest: {lowest} ({student_data[lowest]})")